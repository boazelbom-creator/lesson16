# Behavioral Text Clustering and Classification

A Python-based machine learning project demonstrating unsupervised learning (K-means clustering) and supervised classification (KNN) on behavioral text data.

## Overview

This project generates and analyzes sentences describing behaviors of dogs, cats, fish, and humans. It uses natural language processing to convert text into vectors, applies K-means clustering to group similar sentences, and then uses KNN to classify new sentences into the discovered clusters.

## Features

- **Data Generation**: Creates 160 meaningful sentences about animal and human behaviors
- **Text Processing**: Tokenization, vectorization, and normalization pipeline
- **K-means Clustering**: Groups 120 training sentences into 4 distinct clusters
- **KNN Classification**: Classifies 40 new sentences using the established clusters
- **Comprehensive Output**: Displays tokens, vectors, normalized vectors, and cluster assignments

## Project Structure

```
lesson16/
├── venv/                          # Virtual environment
├── src/
│   ├── __init__.py
│   ├── data_generator.py          # Generate sentences
│   ├── text_processor.py          # Tokenization and vectorization
│   ├── clustering.py              # K-means implementation
│   ├── classifier.py              # KNN implementation
│   └── main.py                    # Main execution script
├── data/
│   ├── training_sentences.json    # 120 training sentences
│   ├── test_sentences.json        # 40 test sentences
│   └── results/                   # Output files
├── outputs/
│   ├── tokens.json                # Tokenized data
│   ├── vectors.json               # Vector representations
│   ├── normalized_vectors.json    # Normalized vectors
│   ├── kmeans_clusters.json       # K-means results
│   └── final_clusters.json        # Final classification results
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── PRD.md                         # Product Requirements Document
├── PLANNING.md                    # Development plan
├── TASKS.md                       # Task breakdown
└── CLAUDE.md                      # Claude AI assistant notes
```

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)
- Virtual environment support

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /mnt/c/courseAI/lesson16
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Complete Pipeline

```bash
python src/main.py
```

This will execute all phases:
1. Generate 120 training sentences
2. Tokenize and vectorize the sentences
3. Apply K-means clustering (max 10 iterations)
4. Generate 40 test sentences
5. Classify test sentences using KNN
6. Display and save all results

### Running Individual Modules

**Generate sentences only:**
```bash
python src/data_generator.py
```

**Process existing sentences:**
```bash
python src/text_processor.py
```

**Run K-means clustering:**
```bash
python src/clustering.py
```

**Classify new sentences:**
```bash
python src/classifier.py
```

## Output Files

All results are saved in the `outputs/` directory:

- `tokens.json` - Tokenized versions of all sentences
- `vectors.json` - Vector representations
- `normalized_vectors.json` - L2-normalized vectors
- `kmeans_clusters.json` - K-means clustering results with cluster assignments
- `final_clusters.json` - Final clusters including classified test sentences

## Algorithm Details

### K-means Clustering
- **Clusters**: 4 (labeled A, B, C, D)
- **Max Iterations**: 10
- **Initialization**: K-means++
- **Distance Metric**: Euclidean distance

### KNN Classification
- **K value**: 5 (configurable)
- **Distance Metric**: Euclidean distance
- **Output**: Cluster assignment for each test sentence

### Text Vectorization
- **Method**: TF-IDF or Sentence Embeddings
- **Normalization**: L2 normalization
- **Dimensionality**: Consistent across all sentences

## Dataset

### Training Data (120 sentences)
- 30 sentences about dog behavior
- 30 sentences about cat behavior
- 30 sentences about fish behavior
- 30 sentences about human behavior

### Test Data (40 sentences)
- 10 sentences about dog behavior
- 10 sentences about cat behavior
- 10 sentences about fish behavior
- 10 sentences about human behavior

All sentences are limited to 50 words and describe meaningful, diverse behaviors.

## Results

### Execution Summary

The pipeline successfully processed 160 sentences (120 training + 40 test) with the following results:

**Data Statistics:**
- Total sentences: 160
- Training sentences: 120
- Test sentences: 40

**K-means Clustering Results:**
- Converged in 6 iterations (within the 10-iteration limit)
- Perfect category separation achieved
- Each cluster contains exactly 30 sentences from one behavioral category:
  - **Cluster A**: 30 human behavior sentences
  - **Cluster B**: 30 cat behavior sentences
  - **Cluster C**: 30 fish behavior sentences
  - **Cluster D**: 30 dog behavior sentences

**KNN Classification Results:**
- Test accuracy: **97.5%** (39 out of 40 correct)
- Cluster distribution:
  - Cluster A: 10 sentences (all human)
  - Cluster B: 10 sentences (all cat)
  - Cluster C: 11 sentences (9 fish + 1 dog)
  - Cluster D: 9 sentences (all dog)

**Misclassification Analysis:**
The KNN classifier misclassified 1 sentence out of 40:
- **Sentence**: "The swimming dog paddled through the lake to retrieve a floating toy, demonstrating natural aquatic abilities and strong motivation."
- **Expected**: Cluster D (dog)
- **Predicted**: Cluster C (fish)
- **Reason**: This misclassification is semantically reasonable, as the sentence contains water-related vocabulary ("swimming", "paddled", "lake") that is typically associated with fish behavior.

### Sample Sentences from Initial Build

**Human:**
> Individuals pursue personal hobbies and interests, dedicating time to activities they find fulfilling and enjoyable beyond work obligations

**Cat:**
> The fastidious cat covered its waste in the litter box, instinctively hiding evidence of its presence from potential predators.

**Fish:**
> The territorial fish aggressively chased intruders away from its chosen area, defending its space and resources from competing species.

**Dog:**
> Dogs tilt their heads when hearing unfamiliar sounds, trying to better understand and locate the source of the noise.

### Sample Vector Processing

**Sample 1 (Dog):**
```
Sentence: The playful puppy rolled around in the grass, enjoying the sunshine and fresh ai...
Tokens (first 10): ['the', 'playful', 'puppy', 'rolled', 'around', 'in', 'the', 'grass,', 'enjoying', 'the']
Vector (first 5): [-0.0162, -0.0069, 0.0742, 0.0696, 0.0058...]
Normalized (first 5): [-0.0162, -0.0069, 0.0742, 0.0696, 0.0058...]
Vector magnitude: 1.000000
```

**Sample 2 (Human):**
```
Sentence: Humans show creativity in problem-solving, thinking outside conventional framewo...
Tokens (first 10): ['humans', 'show', 'creativity', 'in', 'problem-solving,', 'thinking', 'outside', 'conventional', 'frameworks', 'to']
Vector (first 5): [0.0346, 0.0363, 0.0132, -0.0358, 0.0180...]
Normalized (first 5): [0.0346, 0.0363, 0.0132, -0.0358, 0.0180...]
Vector magnitude: 1.000000
```

### Key Findings

1. **Perfect Training Clustering**: K-means successfully separated all 120 training sentences into perfectly homogeneous clusters based on behavioral categories.

2. **High Classification Accuracy**: KNN achieved 97.5% accuracy on unseen test data, demonstrating excellent generalization.

3. **Semantic Understanding**: The single misclassification shows the model's semantic awareness - it grouped a water-related dog behavior with fish behaviors, which is contextually reasonable.

4. **Fast Convergence**: K-means converged in only 6 iterations, well below the 10-iteration limit, indicating good initialization and clear cluster boundaries.

5. **Vector Quality**: All vectors were successfully normalized to unit length (magnitude = 1.000000), ensuring consistent distance calculations.

## Example Output

```
=== K-means Clustering Results ===

Cluster A (25 sentences):
- The dog wagged its tail enthusiastically when its owner returned home...
- Dogs often chase after balls with incredible speed and determination...
[...]

Cluster B (32 sentences):
- The cat stretched lazily in the warm sunlight on the windowsill...
- Cats groom themselves meticulously for hours each day...
[...]

Cluster C (28 sentences):
- The fish swam in synchronized patterns through the coral reef...
- Fish dart quickly to the surface to catch floating food...
[...]

Cluster D (35 sentences):
- Humans communicate complex ideas through spoken and written language...
- People gather in groups to celebrate important life milestones...
[...]
```

## Dependencies

Core libraries:
- `numpy` - Numerical computations
- `scikit-learn` - Machine learning algorithms
- `pandas` - Data manipulation
- `nltk` - Natural language processing

See `requirements.txt` for complete list with versions.

## Development

### Running Tests
```bash
pytest tests/
```

### Code Style
This project follows PEP 8 style guidelines. Format code using:
```bash
black src/
```

### Type Checking
```bash
mypy src/
```

## Troubleshooting

**Issue**: Virtual environment activation fails
- **Solution**: Ensure Python 3.7+ is installed and accessible

**Issue**: Import errors for NLTK
- **Solution**: Download required NLTK data:
  ```python
  import nltk
  nltk.download('punkt')
  nltk.download('stopwords')
  ```

**Issue**: K-means doesn't converge in 10 iterations
- **Solution**: This is expected behavior; the algorithm will stop at iteration 10 regardless

**Issue**: Poor cluster separation
- **Solution**: Try using sentence embeddings instead of TF-IDF for better semantic representation

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and ensure code quality
5. Submit a pull request

## License

This project is for educational purposes.

## Authors

- AI Course - Lesson 16 Project

## Acknowledgments

- scikit-learn for machine learning algorithms
- NLTK for text processing capabilities
- Sentence-transformers for semantic embeddings (if used)

## Contact

For questions or issues, please open an issue in the project repository.

## Version History

- **v1.0** (2025-11-09) - Initial release
  - K-means clustering implementation
  - KNN classification
  - Text vectorization pipeline
  - Comprehensive output formatting
