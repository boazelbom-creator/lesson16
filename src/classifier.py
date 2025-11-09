"""
Classifier Module

Implements KNN classification for assigning new sentences to existing clusters.
"""

import json
import numpy as np
from typing import Dict, List
from sklearn.neighbors import KNeighborsClassifier
from collections import Counter


def train_knn(
    X_train: np.ndarray,
    y_train: np.ndarray,
    k: int = 5
) -> KNeighborsClassifier:
    """
    Train a KNN classifier.

    Args:
        X_train: Training vectors
        y_train: Training labels
        k: Number of neighbors

    Returns:
        Trained KNN classifier
    """
    print(f"\nTraining KNN classifier...")
    print(f"  K (neighbors): {k}")
    print(f"  Training samples: {len(X_train)}")

    knn = KNeighborsClassifier(
        n_neighbors=k,
        metric='euclidean',
        weights='uniform'
    )

    knn.fit(X_train, y_train)
    print("✓ KNN classifier trained")

    return knn


def classify_sentences(
    classifier: KNeighborsClassifier,
    X_test: np.ndarray
) -> np.ndarray:
    """
    Classify test sentences using trained KNN.

    Args:
        classifier: Trained KNN classifier
        X_test: Test vectors

    Returns:
        Array of predicted labels
    """
    print(f"\nClassifying {len(X_test)} test sentences...")
    predictions = classifier.predict(X_test)
    print("✓ Classification complete")

    return predictions


def save_classification_results(
    train_sentences: List[str],
    train_categories: List[str],
    train_labels: List[str],
    test_sentences: List[str],
    test_categories: List[str],
    test_predictions: List[str],
    output_path: str = 'outputs/final_clusters.json'
) -> None:
    """
    Save final clustering results including test data.

    Args:
        train_sentences: Training sentences
        train_categories: Training categories
        train_labels: Training cluster labels
        test_sentences: Test sentences
        test_categories: Test categories
        test_predictions: Predicted cluster labels for test data
        output_path: Path to save results
    """
    # Organize by cluster
    clusters = {'A': {'training': [], 'test': []},
                'B': {'training': [], 'test': []},
                'C': {'training': [], 'test': []},
                'D': {'training': [], 'test': []}}

    # Add training data
    for sent, cat, label in zip(train_sentences, train_categories, train_labels):
        clusters[label]['training'].append({
            'text': sent,
            'category': cat
        })

    # Add test data
    for sent, cat, label in zip(test_sentences, test_categories, test_predictions):
        clusters[label]['test'].append({
            'text': sent,
            'category': cat
        })

    # Calculate statistics
    stats = {}
    for cluster in ['A', 'B', 'C', 'D']:
        train_count = len(clusters[cluster]['training'])
        test_count = len(clusters[cluster]['test'])
        total_count = train_count + test_count

        train_cats = [item['category'] for item in clusters[cluster]['training']]
        test_cats = [item['category'] for item in clusters[cluster]['test']]

        stats[cluster] = {
            'total_sentences': total_count,
            'training_sentences': train_count,
            'test_sentences': test_count,
            'training_category_distribution': dict(Counter(train_cats)),
            'test_category_distribution': dict(Counter(test_cats))
        }

    results = {
        'statistics': stats,
        'clusters': clusters
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"✓ Final results saved to {output_path}")


def display_classification_results(
    test_sentences: List[str],
    test_categories: List[str],
    test_predictions: List[str],
    max_display: int = 10
) -> None:
    """
    Display test sentence classifications.

    Args:
        test_sentences: Test sentences
        test_categories: Test categories
        test_predictions: Predicted labels
        max_display: Maximum number to display
    """
    print("\n" + "=" * 80)
    print("KNN CLASSIFICATION RESULTS (Test Sentences)")
    print("=" * 80)

    # Group by predicted cluster
    predictions_by_cluster = {'A': [], 'B': [], 'C': [], 'D': []}
    for sent, cat, pred in zip(test_sentences, test_categories, test_predictions):
        predictions_by_cluster[pred].append((sent, cat))

    for cluster in ['A', 'B', 'C', 'D']:
        cluster_items = predictions_by_cluster[cluster]
        print(f"\n{'-' * 80}")
        print(f"Predicted as CLUSTER {cluster} ({len(cluster_items)} sentences)")
        print(f"{'-' * 80}")

        for i, (sent, cat) in enumerate(cluster_items[:max_display]):
            print(f"{i + 1}. [{cat}] {sent[:100]}...")

        if len(cluster_items) > max_display:
            print(f"   ... and {len(cluster_items) - max_display} more")

    print("\n" + "=" * 80)


def display_final_clusters(
    train_sentences: List[str],
    train_categories: List[str],
    train_labels: List[str],
    test_sentences: List[str],
    test_categories: List[str],
    test_predictions: List[str],
    max_display_per_section: int = 3
) -> None:
    """
    Display final clusters with both training and test data.

    Args:
        train_sentences: Training sentences
        train_categories: Training categories
        train_labels: Training cluster labels
        test_sentences: Test sentences
        test_categories: Test categories
        test_predictions: Predicted cluster labels
        max_display_per_section: Max sentences to display per section
    """
    print("\n" + "=" * 80)
    print("FINAL CLUSTERS (Training + Test Data)")
    print("=" * 80)

    for cluster in ['A', 'B', 'C', 'D']:
        # Get training sentences for this cluster
        train_items = [
            (sent, cat) for sent, cat, label in zip(train_sentences, train_categories, train_labels)
            if label == cluster
        ]

        # Get test sentences for this cluster
        test_items = [
            (sent, cat) for sent, cat, pred in zip(test_sentences, test_categories, test_predictions)
            if pred == cluster
        ]

        total = len(train_items) + len(test_items)

        print(f"\n{'=' * 80}")
        print(f"CLUSTER {cluster} (Total: {total} sentences)")
        print(f"  Training: {len(train_items)} | Test: {len(test_items)}")
        print(f"{'=' * 80}")

        # Display training sentences
        print(f"\n[TRAINING DATA - {len(train_items)} sentences]")
        for i, (sent, cat) in enumerate(train_items[:max_display_per_section]):
            print(f"  {i + 1}. [{cat}] {sent[:90]}...")
        if len(train_items) > max_display_per_section:
            print(f"  ... and {len(train_items) - max_display_per_section} more")

        # Display test sentences
        print(f"\n[TEST DATA - {len(test_items)} sentences]")
        for i, (sent, cat) in enumerate(test_items[:max_display_per_section]):
            print(f"  {i + 1}. [{cat}] {sent[:90]}...")
        if len(test_items) > max_display_per_section:
            print(f"  ... and {len(test_items) - max_display_per_section} more")

    print("\n" + "=" * 80)


def main():
    """Test the classifier module."""
    from data_generator import load_sentences
    from text_processor import TextProcessor
    from clustering import run_kmeans, map_clusters_to_labels

    # Load training data
    print("Loading training data...")
    training_data = load_sentences('data/training_sentences.json')
    train_sentences = [item['text'] for item in training_data]
    train_categories = [item['category'] for item in training_data]

    # Load test data
    print("Loading test data...")
    test_data = load_sentences('data/test_sentences.json')
    test_sentences = [item['text'] for item in test_data]
    test_categories = [item['category'] for item in test_data]

    # Process training data
    processor = TextProcessor()
    train_results = processor.process_sentences(train_sentences)

    # Run K-means on training data
    clustering_results = run_kmeans(train_results['normalized_vectors'])
    train_labels = map_clusters_to_labels(clustering_results['labels'])

    # Process test data
    print("\nProcessing test sentences...")
    test_results = processor.process_sentences(test_sentences)

    # Train KNN and classify test data
    knn = train_knn(train_results['normalized_vectors'], clustering_results['labels'])
    test_predictions_numeric = classify_sentences(knn, test_results['normalized_vectors'])
    test_predictions = map_clusters_to_labels(test_predictions_numeric)

    # Display results
    display_classification_results(test_sentences, test_categories, test_predictions)
    display_final_clusters(
        train_sentences, train_categories, train_labels,
        test_sentences, test_categories, test_predictions
    )

    # Save results
    save_classification_results(
        train_sentences, train_categories, train_labels,
        test_sentences, test_categories, test_predictions
    )


if __name__ == "__main__":
    main()
