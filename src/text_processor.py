"""
Text Processor Module

Handles tokenization, vectorization, and normalization of text data.
"""

import json
import numpy as np
from typing import List, Dict, Tuple
from sklearn.preprocessing import normalize
from sentence_transformers import SentenceTransformer


class TextProcessor:
    """Process text data through tokenization, vectorization, and normalization."""

    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        """
        Initialize the text processor.

        Args:
            model_name: Name of the sentence-transformers model to use
        """
        print(f"Loading sentence transformer model: {model_name}...")
        self.model = SentenceTransformer(model_name)
        print("✓ Model loaded successfully")

    def tokenize_sentence(self, sentence: str) -> List[str]:
        """
        Tokenize a sentence into words.

        Args:
            sentence: Input sentence

        Returns:
            List of tokens
        """
        # Simple tokenization by splitting on whitespace and removing punctuation
        tokens = sentence.lower().split()
        return tokens

    def tokenize_sentences(self, sentences: List[str]) -> List[List[str]]:
        """
        Tokenize multiple sentences.

        Args:
            sentences: List of sentences

        Returns:
            List of token lists
        """
        return [self.tokenize_sentence(s) for s in sentences]

    def vectorize_sentences(self, sentences: List[str]) -> np.ndarray:
        """
        Convert sentences to vector embeddings.

        Args:
            sentences: List of sentences

        Returns:
            Numpy array of shape (n_sentences, embedding_dim)
        """
        print(f"Vectorizing {len(sentences)} sentences...")
        vectors = self.model.encode(sentences, show_progress_bar=True)
        print(f"✓ Vectors shape: {vectors.shape}")
        return vectors

    def normalize_vectors(self, vectors: np.ndarray) -> np.ndarray:
        """
        Apply L2 normalization to vectors.

        Args:
            vectors: Input vectors

        Returns:
            Normalized vectors (unit length)
        """
        print("Normalizing vectors...")
        normalized = normalize(vectors, norm='l2')
        print("✓ Vectors normalized")
        return normalized

    def process_sentences(self, sentences: List[str]) -> Dict:
        """
        Complete processing pipeline: tokenize, vectorize, and normalize.

        Args:
            sentences: List of sentences

        Returns:
            Dictionary containing all transformations
        """
        # Tokenize
        tokens = self.tokenize_sentences(sentences)

        # Vectorize
        vectors = self.vectorize_sentences(sentences)

        # Normalize
        normalized_vectors = self.normalize_vectors(vectors)

        return {
            'sentences': sentences,
            'tokens': tokens,
            'vectors': vectors,
            'normalized_vectors': normalized_vectors
        }


def save_processing_results(results: Dict, output_dir: str = 'outputs') -> None:
    """
    Save processing results to JSON files.

    Args:
        results: Dictionary containing processing results
        output_dir: Directory to save output files
    """
    # Save tokens
    tokens_data = [
        {"sentence": sent, "tokens": toks}
        for sent, toks in zip(results['sentences'], results['tokens'])
    ]
    with open(f'{output_dir}/tokens.json', 'w', encoding='utf-8') as f:
        json.dump(tokens_data, f, indent=2, ensure_ascii=False)

    # Save vectors
    vectors_data = [
        {"sentence": sent, "vector": vec.tolist()}
        for sent, vec in zip(results['sentences'], results['vectors'])
    ]
    with open(f'{output_dir}/vectors.json', 'w', encoding='utf-8') as f:
        json.dump(vectors_data, f, indent=2, ensure_ascii=False)

    # Save normalized vectors
    normalized_data = [
        {"sentence": sent, "normalized_vector": vec.tolist()}
        for sent, vec in zip(results['sentences'], results['normalized_vectors'])
    ]
    with open(f'{output_dir}/normalized_vectors.json', 'w', encoding='utf-8') as f:
        json.dump(normalized_data, f, indent=2, ensure_ascii=False)

    print("✓ Processing results saved to outputs/")


def display_processing_results(results: Dict, sample_size: int = 3) -> None:
    """
    Display sample processing results.

    Args:
        results: Dictionary containing processing results
        sample_size: Number of samples to display
    """
    print("\n" + "=" * 80)
    print("SAMPLE PROCESSING RESULTS")
    print("=" * 80)

    for i in range(min(sample_size, len(results['sentences']))):
        print(f"\nSample {i + 1}:")
        print(f"Sentence: {results['sentences'][i][:100]}...")
        print(f"Tokens: {results['tokens'][i][:15]}...")
        print(f"Vector (first 10): {results['vectors'][i][:10]}")
        print(f"Normalized (first 10): {results['normalized_vectors'][i][:10]}")
        print(f"Vector magnitude: {np.linalg.norm(results['normalized_vectors'][i]):.6f}")

    print("\n" + "=" * 80)


def main():
    """Test the text processor."""
    from data_generator import load_sentences

    # Load training data
    print("Loading training data...")
    training_data = load_sentences('data/training_sentences.json')
    training_sentences = [item['text'] for item in training_data]

    # Process
    processor = TextProcessor()
    results = processor.process_sentences(training_sentences)

    # Display sample results
    display_processing_results(results, sample_size=3)

    # Save results
    save_processing_results(results)


if __name__ == "__main__":
    main()
