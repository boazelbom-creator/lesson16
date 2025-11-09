"""
Main Script

Orchestrates the complete pipeline for behavioral text clustering and classification.
"""

import os
import sys
from typing import Dict

# Add src directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_generator import (
    generate_training_data,
    generate_test_data,
    save_sentences,
    load_sentences
)
from text_processor import TextProcessor, save_processing_results, display_processing_results
from clustering import (
    run_kmeans,
    map_clusters_to_labels,
    analyze_clusters,
    save_clustering_results,
    display_clustering_results
)
from classifier import (
    train_knn,
    classify_sentences,
    save_classification_results,
    display_classification_results,
    display_final_clusters
)


def print_header(title: str) -> None:
    """Print a formatted header."""
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80 + "\n")


def print_section(title: str) -> None:
    """Print a section separator."""
    print("\n" + "-" * 80)
    print(f" {title}")
    print("-" * 80)


def phase_1_generate_data() -> tuple:
    """
    Phase 1: Generate training and test data.

    Returns:
        Tuple of (training_data, test_data)
    """
    print_header("PHASE 1: DATA GENERATION")

    print("Generating 120 training sentences (30 per category)...")
    training_data = generate_training_data(30)
    save_sentences(training_data, 'data/training_sentences.json')
    print(f"✓ Generated and saved {len(training_data)} training sentences")

    print("\nGenerating 40 test sentences (10 per category)...")
    test_data = generate_test_data(10)
    save_sentences(test_data, 'data/test_sentences.json')
    print(f"✓ Generated and saved {len(test_data)} test sentences")

    # Display sample sentences
    print_section("Sample Training Sentences")
    for i in range(3):
        item = training_data[i]
        print(f"{i + 1}. [{item['category']}] {item['text'][:100]}...")

    print_section("Sample Test Sentences")
    for i in range(3):
        item = test_data[i]
        print(f"{i + 1}. [{item['category']}] {item['text'][:100]}...")

    return training_data, test_data


def phase_2_process_text(processor: TextProcessor, training_data: list, test_data: list) -> tuple:
    """
    Phase 2: Process text - tokenize, vectorize, normalize.

    Args:
        processor: TextProcessor instance
        training_data: Training sentences
        test_data: Test sentences

    Returns:
        Tuple of (train_results, test_results)
    """
    print_header("PHASE 2: TEXT PROCESSING")

    # Process training data
    print_section("Processing Training Data")
    train_sentences = [item['text'] for item in training_data]
    train_results = processor.process_sentences(train_sentences)

    # Process test data
    print_section("Processing Test Data")
    test_sentences = [item['text'] for item in test_data]
    test_results = processor.process_sentences(test_sentences)

    # Display sample results
    print_section("Sample Processing Results (Training Data)")
    for i in range(2):
        print(f"\nSample {i + 1}:")
        print(f"Sentence: {train_results['sentences'][i][:80]}...")
        print(f"Tokens (first 10): {train_results['tokens'][i][:10]}")
        print(f"Vector (first 5): [{', '.join([f'{x:.4f}' for x in train_results['vectors'][i][:5]])}...]")
        print(f"Normalized (first 5): [{', '.join([f'{x:.4f}' for x in train_results['normalized_vectors'][i][:5]])}...]")
        print(f"Vector magnitude: {sum(train_results['normalized_vectors'][i]**2)**0.5:.6f}")

    # Save processing results
    save_processing_results(train_results, 'outputs')

    return train_results, test_results


def phase_3_clustering(train_results: Dict, training_data: list) -> tuple:
    """
    Phase 3: K-means clustering.

    Args:
        train_results: Processed training data
        training_data: Original training data with categories

    Returns:
        Tuple of (clustering_results, train_labels, analysis)
    """
    print_header("PHASE 3: K-MEANS CLUSTERING")

    # Run K-means
    clustering_results = run_kmeans(
        train_results['normalized_vectors'],
        n_clusters=4,
        max_iter=10,
        random_state=42
    )

    # Map to letter labels
    train_labels = map_clusters_to_labels(clustering_results['labels'])

    # Analyze clusters
    train_sentences = [item['text'] for item in training_data]
    train_categories = [item['category'] for item in training_data]
    analysis = analyze_clusters(train_sentences, train_labels, train_categories)

    # Display results
    display_clustering_results(
        train_sentences,
        train_categories,
        train_labels,
        analysis,
        clustering_results['n_iter'],
        max_display_per_cluster=3
    )

    # Save results
    save_clustering_results(
        train_sentences,
        train_categories,
        train_labels,
        analysis,
        clustering_results['n_iter']
    )

    return clustering_results, train_labels, analysis


def phase_4_classification(
    train_results: Dict,
    test_results: Dict,
    clustering_results: Dict,
    train_labels: list,
    training_data: list,
    test_data: list
) -> list:
    """
    Phase 4: KNN classification of test data.

    Args:
        train_results: Processed training data
        test_results: Processed test data
        clustering_results: K-means results
        train_labels: Training cluster labels
        training_data: Original training data
        test_data: Original test data

    Returns:
        List of test predictions
    """
    print_header("PHASE 4: KNN CLASSIFICATION")

    # Train KNN classifier
    knn = train_knn(
        train_results['normalized_vectors'],
        clustering_results['labels'],
        k=5
    )

    # Classify test sentences
    test_predictions_numeric = classify_sentences(
        knn,
        test_results['normalized_vectors']
    )

    # Map to letter labels
    test_predictions = map_clusters_to_labels(test_predictions_numeric)

    # Extract data
    train_sentences = [item['text'] for item in training_data]
    train_categories = [item['category'] for item in training_data]
    test_sentences = [item['text'] for item in test_data]
    test_categories = [item['category'] for item in test_data]

    # Display classification results
    display_classification_results(
        test_sentences,
        test_categories,
        test_predictions,
        max_display=40  # Show all test sentences
    )

    return test_predictions


def phase_5_final_results(
    training_data: list,
    test_data: list,
    train_labels: list,
    test_predictions: list
) -> None:
    """
    Phase 5: Display and save final results.

    Args:
        training_data: Original training data
        test_data: Original test data
        train_labels: Training cluster labels
        test_predictions: Test predictions
    """
    print_header("PHASE 5: FINAL RESULTS")

    # Extract data
    train_sentences = [item['text'] for item in training_data]
    train_categories = [item['category'] for item in training_data]
    test_sentences = [item['text'] for item in test_data]
    test_categories = [item['category'] for item in test_data]

    # Display final clusters
    display_final_clusters(
        train_sentences,
        train_categories,
        train_labels,
        test_sentences,
        test_categories,
        test_predictions,
        max_display_per_section=5
    )

    # Save final results
    save_classification_results(
        train_sentences,
        train_categories,
        train_labels,
        test_sentences,
        test_categories,
        test_predictions
    )


def print_summary(
    training_data: list,
    test_data: list,
    analysis: Dict,
    test_predictions: list
) -> None:
    """Print final summary statistics."""
    print_header("SUMMARY")

    print("Data Statistics:")
    print(f"  Total sentences: {len(training_data) + len(test_data)}")
    print(f"  Training sentences: {len(training_data)}")
    print(f"  Test sentences: {len(test_data)}")

    print("\nCluster Statistics (Training):")
    for cluster in ['A', 'B', 'C', 'D']:
        count = analysis['cluster_sizes'].get(cluster, 0)
        print(f"  Cluster {cluster}: {count} sentences")

    print("\nCluster Statistics (Test):")
    test_cluster_counts = {}
    for pred in test_predictions:
        test_cluster_counts[pred] = test_cluster_counts.get(pred, 0) + 1
    for cluster in ['A', 'B', 'C', 'D']:
        count = test_cluster_counts.get(cluster, 0)
        print(f"  Cluster {cluster}: {count} sentences")

    print("\nOutput Files Generated:")
    print("  ✓ data/training_sentences.json")
    print("  ✓ data/test_sentences.json")
    print("  ✓ outputs/tokens.json")
    print("  ✓ outputs/vectors.json")
    print("  ✓ outputs/normalized_vectors.json")
    print("  ✓ outputs/kmeans_clusters.json")
    print("  ✓ outputs/final_clusters.json")

    print("\n" + "=" * 80)
    print(" PIPELINE COMPLETE!")
    print("=" * 80 + "\n")


def main():
    """Run the complete pipeline."""
    try:
        # Initialize text processor
        processor = TextProcessor()

        # Phase 1: Generate data
        training_data, test_data = phase_1_generate_data()

        # Phase 2: Process text
        train_results, test_results = phase_2_process_text(
            processor,
            training_data,
            test_data
        )

        # Phase 3: Clustering
        clustering_results, train_labels, analysis = phase_3_clustering(
            train_results,
            training_data
        )

        # Phase 4: Classification
        test_predictions = phase_4_classification(
            train_results,
            test_results,
            clustering_results,
            train_labels,
            training_data,
            test_data
        )

        # Phase 5: Final results
        phase_5_final_results(
            training_data,
            test_data,
            train_labels,
            test_predictions
        )

        # Print summary
        print_summary(training_data, test_data, analysis, test_predictions)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
