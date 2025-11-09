"""
Clustering Module

Implements K-means clustering algorithm for grouping sentences.
"""

import json
import numpy as np
from typing import Dict, List, Tuple
from sklearn.cluster import KMeans
from collections import Counter


def run_kmeans(
    vectors: np.ndarray,
    n_clusters: int = 4,
    max_iter: int = 10,
    random_state: int = 42
) -> Dict:
    """
    Run K-means clustering on vectors.

    Args:
        vectors: Input vectors to cluster
        n_clusters: Number of clusters
        max_iter: Maximum number of iterations
        random_state: Random seed for reproducibility

    Returns:
        Dictionary containing clustering results
    """
    print(f"\nRunning K-means clustering...")
    print(f"  Clusters: {n_clusters}")
    print(f"  Max iterations: {max_iter}")
    print(f"  Vectors shape: {vectors.shape}")

    # Initialize and fit K-means
    kmeans = KMeans(
        n_clusters=n_clusters,
        max_iter=max_iter,
        init='k-means++',
        random_state=random_state,
        n_init=10
    )

    labels = kmeans.fit_predict(vectors)

    print(f"✓ K-means completed in {kmeans.n_iter_} iterations")
    print(f"  Inertia: {kmeans.inertia_:.2f}")

    return {
        'labels': labels,
        'centroids': kmeans.cluster_centers_,
        'n_iter': kmeans.n_iter_,
        'inertia': kmeans.inertia_
    }


def map_clusters_to_labels(numeric_labels: np.ndarray) -> List[str]:
    """
    Map numeric cluster labels (0, 1, 2, 3) to letters (A, B, C, D).

    Args:
        numeric_labels: Array of numeric labels

    Returns:
        List of letter labels
    """
    label_map = {0: 'A', 1: 'B', 2: 'C', 3: 'D'}
    return [label_map[label] for label in numeric_labels]


def analyze_clusters(
    sentences: List[str],
    labels: List[str],
    categories: List[str]
) -> Dict:
    """
    Analyze cluster composition and statistics.

    Args:
        sentences: List of sentences
        labels: List of cluster labels
        categories: List of category labels

    Returns:
        Dictionary with cluster analysis
    """
    # Count sentences per cluster
    cluster_sizes = Counter(labels)

    # Category distribution per cluster
    category_distribution = {}
    for cluster in ['A', 'B', 'C', 'D']:
        cluster_indices = [i for i, label in enumerate(labels) if label == cluster]
        cluster_categories = [categories[i] for i in cluster_indices]
        category_distribution[cluster] = dict(Counter(cluster_categories))

    return {
        'cluster_sizes': dict(cluster_sizes),
        'category_distribution': category_distribution
    }


def save_clustering_results(
    sentences: List[str],
    categories: List[str],
    labels: List[str],
    analysis: Dict,
    n_iter: int,
    output_path: str = 'outputs/kmeans_clusters.json'
) -> None:
    """
    Save clustering results to JSON file.

    Args:
        sentences: List of sentences
        categories: List of category labels
        labels: List of cluster labels
        analysis: Cluster analysis dictionary
        n_iter: Number of iterations
        output_path: Path to save results
    """
    # Organize sentences by cluster
    clusters = {'A': [], 'B': [], 'C': [], 'D': []}
    for sent, cat, label in zip(sentences, categories, labels):
        clusters[label].append({
            'text': sent,
            'category': cat
        })

    results = {
        'n_iterations': n_iter,
        'cluster_sizes': analysis['cluster_sizes'],
        'category_distribution': analysis['category_distribution'],
        'clusters': clusters
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"✓ Clustering results saved to {output_path}")


def display_clustering_results(
    sentences: List[str],
    categories: List[str],
    labels: List[str],
    analysis: Dict,
    n_iter: int,
    max_display_per_cluster: int = 5
) -> None:
    """
    Display clustering results in a formatted way.

    Args:
        sentences: List of sentences
        categories: List of category labels
        labels: List of cluster labels
        analysis: Cluster analysis dictionary
        n_iter: Number of iterations
        max_display_per_cluster: Maximum sentences to display per cluster
    """
    print("\n" + "=" * 80)
    print("K-MEANS CLUSTERING RESULTS")
    print("=" * 80)
    print(f"\nConverged in {n_iter} iterations")
    print(f"\nCluster sizes: {analysis['cluster_sizes']}")

    for cluster in ['A', 'B', 'C', 'D']:
        print(f"\n{'-' * 80}")
        print(f"CLUSTER {cluster} ({analysis['cluster_sizes'][cluster]} sentences)")
        print(f"Category distribution: {analysis['category_distribution'][cluster]}")
        print(f"{'-' * 80}")

        # Get sentences for this cluster
        cluster_sentences = [
            (sent, cat) for sent, cat, label in zip(sentences, categories, labels)
            if label == cluster
        ]

        # Display sample sentences
        for i, (sent, cat) in enumerate(cluster_sentences[:max_display_per_cluster]):
            print(f"{i + 1}. [{cat}] {sent[:100]}...")

        if len(cluster_sentences) > max_display_per_cluster:
            print(f"   ... and {len(cluster_sentences) - max_display_per_cluster} more")

    print("\n" + "=" * 80)


def main():
    """Test the clustering module."""
    from data_generator import load_sentences
    from text_processor import TextProcessor

    # Load and process training data
    print("Loading training data...")
    training_data = load_sentences('data/training_sentences.json')
    sentences = [item['text'] for item in training_data]
    categories = [item['category'] for item in training_data]

    # Process sentences
    processor = TextProcessor()
    results = processor.process_sentences(sentences)

    # Run K-means
    clustering_results = run_kmeans(results['normalized_vectors'])

    # Map to letter labels
    letter_labels = map_clusters_to_labels(clustering_results['labels'])

    # Analyze clusters
    analysis = analyze_clusters(sentences, letter_labels, categories)

    # Display results
    display_clustering_results(
        sentences,
        categories,
        letter_labels,
        analysis,
        clustering_results['n_iter']
    )

    # Save results
    save_clustering_results(
        sentences,
        categories,
        letter_labels,
        analysis,
        clustering_results['n_iter']
    )


if __name__ == "__main__":
    main()
