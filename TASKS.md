# Task Breakdown

## Behavioral Text Clustering and Classification

**Last Updated**: 2025-11-09
**Status**: Not Started

---

## Task Overview

This document breaks down the project into discrete, actionable tasks with estimates and dependencies.

---

## Phase 0: Setup and Prerequisites

### Task 0.1: Create Project Documentation ✓
**Status**: COMPLETED
**Estimated Time**: 30 minutes
**Actual Time**: 30 minutes
**Priority**: High
**Dependencies**: None

**Subtasks**:
- [x] Create PRD.md
- [x] Create README.md
- [x] Create CLAUDE.md
- [x] Create PLANNING.md
- [x] Create TASKS.md

---

### Task 0.2: Set Up Virtual Environment
**Status**: Not Started
**Estimated Time**: 5 minutes
**Priority**: High
**Dependencies**: None

**Steps**:
1. Run `python3 -m venv venv`
2. Activate: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
3. Verify activation: `which python`

**Acceptance Criteria**:
- Virtual environment created
- Virtual environment activated
- Python points to venv directory

---

### Task 0.3: Install Dependencies
**Status**: Not Started
**Estimated Time**: 5-10 minutes
**Priority**: High
**Dependencies**: Task 0.2

**Steps**:
1. Create requirements.txt with needed libraries
2. Run `pip install -r requirements.txt`
3. Verify installations: `pip list`

**Required Libraries**:
```
numpy>=1.24.0
scikit-learn>=1.3.0
pandas>=2.0.0
sentence-transformers>=2.2.0
nltk>=3.8.0
```

**Acceptance Criteria**:
- All libraries installed successfully
- No version conflicts
- requirements.txt created

---

### Task 0.4: Create Directory Structure
**Status**: Not Started
**Estimated Time**: 2 minutes
**Priority**: High
**Dependencies**: None

**Steps**:
1. Create `src/` directory
2. Create `data/` directory
3. Create `outputs/` directory
4. Create `src/__init__.py`

**Acceptance Criteria**:
- All directories exist
- Structure matches planning document

---

## Phase 1: Data Generation

### Task 1.1: Create data_generator.py Module
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: High
**Dependencies**: Task 0.2, 0.3, 0.4

**Steps**:
1. Create `src/data_generator.py`
2. Add module docstring
3. Import required libraries (json, random)
4. Define helper functions

**Functions to Implement**:
- `validate_sentence(sentence: str) -> bool` - Check word count
- `save_sentences(sentences: list, filepath: str) -> None`
- `load_sentences(filepath: str) -> list`

**Acceptance Criteria**:
- Module created
- Helper functions implemented
- Functions have docstrings and type hints

---

### Task 1.2: Generate Dog Behavior Sentences
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: High
**Dependencies**: Task 1.1

**Steps**:
1. Create `generate_dog_sentences(count: int) -> list` function
2. Generate 30 diverse sentences about dog behaviors
3. Validate word count (max 50 words)
4. Ensure variety: physical, emotional, social, instinctual behaviors

**Example Behaviors**:
- Tail wagging, barking, fetching
- Pack behavior, loyalty
- Digging, sniffing, chasing
- Playing, sleeping, eating

**Acceptance Criteria**:
- 30 unique sentences generated
- All sentences ≤ 50 words
- Diverse behavior types covered
- Sentences are grammatically correct

---

### Task 1.3: Generate Cat Behavior Sentences
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: High
**Dependencies**: Task 1.1

**Steps**:
1. Create `generate_cat_sentences(count: int) -> list` function
2. Generate 30 diverse sentences about cat behaviors
3. Validate word count (max 50 words)
4. Ensure variety

**Example Behaviors**:
- Grooming, purring, meowing
- Hunting, stalking, pouncing
- Sleeping, stretching
- Independent behavior, curiosity
- Scratching, climbing

**Acceptance Criteria**:
- 30 unique sentences generated
- All sentences ≤ 50 words
- Diverse behavior types covered
- Sentences are grammatically correct

---

### Task 1.4: Generate Fish Behavior Sentences
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: High
**Dependencies**: Task 1.1

**Steps**:
1. Create `generate_fish_sentences(count: int) -> list` function
2. Generate 30 diverse sentences about fish behaviors
3. Validate word count (max 50 words)
4. Ensure variety

**Example Behaviors**:
- Swimming patterns, schooling
- Feeding, surface breathing
- Hiding, camouflage
- Territorial behavior
- Migration, spawning

**Acceptance Criteria**:
- 30 unique sentences generated
- All sentences ≤ 50 words
- Diverse behavior types covered
- Sentences are grammatically correct

---

### Task 1.5: Generate Human Behavior Sentences
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: High
**Dependencies**: Task 1.1

**Steps**:
1. Create `generate_human_sentences(count: int) -> list` function
2. Generate 30 diverse sentences about human behaviors
3. Validate word count (max 50 words)
4. Ensure variety

**Example Behaviors**:
- Communication, language use
- Social interactions, emotions
- Tool use, problem-solving
- Cultural activities, creativity
- Learning, teaching

**Acceptance Criteria**:
- 30 unique sentences generated
- All sentences ≤ 50 words
- Diverse behavior types covered
- Sentences are grammatically correct

---

### Task 1.6: Generate Test Sentences
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: High
**Dependencies**: Tasks 1.2, 1.3, 1.4, 1.5

**Steps**:
1. Generate 10 test sentences for each category (40 total)
2. Ensure different from training sentences
3. Validate word count

**Acceptance Criteria**:
- 40 unique test sentences generated
- All sentences ≤ 50 words
- No overlap with training sentences
- Saved to `data/test_sentences.json`

---

### Task 1.7: Create Main Generation Script
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: Medium
**Dependencies**: Tasks 1.2-1.6

**Steps**:
1. Add `main()` function to data_generator.py
2. Call all generation functions
3. Save training data (120 sentences) to `data/training_sentences.json`
4. Save test data (40 sentences) to `data/test_sentences.json`
5. Print summary statistics

**Acceptance Criteria**:
- Script runs without errors
- JSON files created and valid
- Console output shows counts

---

## Phase 2: Text Processing Pipeline

### Task 2.1: Create text_processor.py Module
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: High
**Dependencies**: Task 0.2, 0.3, 0.4

**Steps**:
1. Create `src/text_processor.py`
2. Import libraries (nltk, sentence_transformers, sklearn, numpy)
3. Add module docstring

**Acceptance Criteria**:
- Module created
- Imports successful
- Docstring added

---

### Task 2.2: Implement Tokenization
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: High
**Dependencies**: Task 2.1

**Steps**:
1. Create `tokenize_sentence(sentence: str) -> list` function
2. Implement using NLTK word_tokenize
3. Handle edge cases (punctuation, case)
4. Test with sample sentences

**Acceptance Criteria**:
- Function tokenizes sentences correctly
- Handles punctuation appropriately
- Returns list of tokens

---

### Task 2.3: Implement Vectorization
**Status**: Not Started
**Estimated Time**: 30 minutes
**Priority**: High
**Dependencies**: Task 2.1

**Steps**:
1. Create `vectorize_sentences(sentences: list) -> np.ndarray` function
2. Load sentence-transformers model ('all-MiniLM-L6-v2')
3. Generate embeddings for all sentences
4. Return numpy array of vectors

**Alternative (if SBERT fails)**:
- Implement TF-IDF vectorization as fallback
- Use sklearn.feature_extraction.text.TfidfVectorizer

**Acceptance Criteria**:
- Function generates consistent-dimension vectors
- All sentences vectorized successfully
- Returns numpy array of shape (n_sentences, embedding_dim)

---

### Task 2.4: Implement Normalization
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: High
**Dependencies**: Task 2.3

**Steps**:
1. Create `normalize_vectors(vectors: np.ndarray) -> np.ndarray` function
2. Apply L2 normalization using sklearn.preprocessing.normalize
3. Verify unit length (optional validation)

**Acceptance Criteria**:
- Function normalizes vectors correctly
- Output vectors have unit length (magnitude = 1)
- Returns numpy array of same shape

---

### Task 2.5: Create Processing Pipeline Function
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: High
**Dependencies**: Tasks 2.2, 2.3, 2.4

**Steps**:
1. Create `process_sentences(sentences: list) -> dict` function
2. Call tokenize, vectorize, and normalize in sequence
3. Return dictionary with all transformations
4. Add progress indicators

**Return Structure**:
```python
{
    'sentences': [...],
    'tokens': [...],
    'vectors': np.ndarray,
    'normalized_vectors': np.ndarray
}
```

**Acceptance Criteria**:
- Pipeline processes all sentences
- Returns complete data structure
- Handles errors gracefully

---

### Task 2.6: Implement Output Functions
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: Medium
**Dependencies**: Task 2.5

**Steps**:
1. Create `save_processing_results(results: dict, output_dir: str) -> None`
2. Save tokens to `outputs/tokens.json`
3. Save vectors to `outputs/vectors.json` (convert numpy to list)
4. Save normalized vectors to `outputs/normalized_vectors.json`
5. Create `display_processing_results(results: dict, sample_size: int) -> None`

**Acceptance Criteria**:
- JSON files created successfully
- Vectors properly serialized
- Display function shows sample results

---

## Phase 3: K-means Clustering

### Task 3.1: Create clustering.py Module
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: High
**Dependencies**: Task 0.2, 0.3, 0.4

**Steps**:
1. Create `src/clustering.py`
2. Import libraries (sklearn.cluster, numpy, json)
3. Add module docstring

**Acceptance Criteria**:
- Module created
- Imports successful

---

### Task 3.2: Implement K-means Clustering
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: High
**Dependencies**: Task 3.1

**Steps**:
1. Create `run_kmeans(vectors: np.ndarray, n_clusters: int, max_iter: int) -> dict` function
2. Initialize sklearn.cluster.KMeans with:
   - n_clusters=4
   - max_iter=10
   - init='k-means++'
   - random_state=42
3. Fit on normalized vectors
4. Extract labels and centroids
5. Return results dictionary

**Return Structure**:
```python
{
    'labels': np.ndarray,      # Cluster assignment for each sentence
    'centroids': np.ndarray,   # Cluster centroids
    'n_iter': int,             # Number of iterations
    'inertia': float           # Sum of squared distances
}
```

**Acceptance Criteria**:
- K-means runs successfully
- All sentences assigned to cluster (0-3)
- Iteration count ≤ 10
- Results reproducible (same random_state)

---

### Task 3.3: Implement Cluster Labeling
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: Medium
**Dependencies**: Task 3.2

**Steps**:
1. Create `map_clusters_to_labels(labels: np.ndarray) -> np.ndarray` function
2. Map numeric labels (0, 1, 2, 3) to ('A', 'B', 'C', 'D')
3. Return array of string labels

**Acceptance Criteria**:
- All numeric labels converted
- Mapping is consistent
- Returns array of same length

---

### Task 3.4: Implement Cluster Analysis
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: Low
**Dependencies**: Task 3.2

**Steps**:
1. Create `analyze_clusters(sentences: list, labels: list, categories: list) -> dict`
2. Count sentences per cluster
3. Calculate category distribution per cluster
4. Compute cluster statistics

**Output**:
```python
{
    'cluster_sizes': {'A': 28, 'B': 32, ...},
    'category_distribution': {
        'A': {'dog': 12, 'cat': 8, ...},
        ...
    }
}
```

**Acceptance Criteria**:
- Accurate counts
- Distribution calculated correctly
- Returns structured data

---

### Task 3.5: Create Clustering Output Functions
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: Medium
**Dependencies**: Tasks 3.2, 3.3

**Steps**:
1. Create `save_clustering_results(results: dict, output_path: str) -> None`
2. Save to `outputs/kmeans_clusters.json`
3. Create `display_clustering_results(sentences: list, labels: list) -> None`
4. Format output by cluster

**Display Format**:
```
=== K-MEANS CLUSTERING RESULTS ===
Converged in X iterations

Cluster A (28 sentences):
1. [dog] The dog wagged its tail...
2. [dog] Dogs bark loudly when...
...

Cluster B (32 sentences):
...
```

**Acceptance Criteria**:
- JSON file saved correctly
- Display output is readable
- All sentences included

---

## Phase 4: KNN Classification

### Task 4.1: Create classifier.py Module
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: High
**Dependencies**: Task 0.2, 0.3, 0.4

**Steps**:
1. Create `src/classifier.py`
2. Import libraries (sklearn.neighbors, numpy, json)
3. Add module docstring

**Acceptance Criteria**:
- Module created
- Imports successful

---

### Task 4.2: Implement KNN Classifier Training
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: High
**Dependencies**: Task 4.1

**Steps**:
1. Create `train_knn(X_train: np.ndarray, y_train: np.ndarray, k: int) -> KNeighborsClassifier`
2. Initialize sklearn.neighbors.KNeighborsClassifier with:
   - n_neighbors=5
   - metric='euclidean'
   - weights='uniform'
3. Fit on training data
4. Return trained classifier

**Acceptance Criteria**:
- Classifier trains successfully
- Returns fitted model
- No errors during training

---

### Task 4.3: Implement KNN Prediction
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: High
**Dependencies**: Task 4.2

**Steps**:
1. Create `classify_sentences(classifier, X_test: np.ndarray) -> np.ndarray`
2. Predict cluster assignments
3. Map numeric predictions to cluster labels (A, B, C, D)
4. Return predicted labels

**Acceptance Criteria**:
- Predictions generated for all test sentences
- Labels are valid (A, B, C, or D)
- Returns array of predictions

---

### Task 4.4: Implement Classification Output Functions
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: Medium
**Dependencies**: Task 4.3

**Steps**:
1. Create `save_classification_results(results: dict, output_path: str) -> None`
2. Save to `outputs/final_clusters.json`
3. Create `display_classification_results(test_sentences: list, predictions: list) -> None`

**Acceptance Criteria**:
- JSON file saved
- Display shows test sentences with predictions
- Format is clear and readable

---

## Phase 5: Integration and Main Script

### Task 5.1: Create main.py Module
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: High
**Dependencies**: All previous tasks

**Steps**:
1. Create `src/main.py`
2. Import all modules
3. Add main() function
4. Add command-line argument parsing (optional)

**Acceptance Criteria**:
- Module created
- All imports successful
- main() function defined

---

### Task 5.2: Implement Pipeline Orchestration
**Status**: Not Started
**Estimated Time**: 30 minutes
**Priority**: High
**Dependencies**: Task 5.1

**Steps**:
1. In main(), orchestrate full pipeline:
   - Load or generate training sentences (120)
   - Process training sentences (tokenize, vectorize, normalize)
   - Run K-means clustering
   - Load or generate test sentences (40)
   - Process test sentences
   - Train KNN classifier
   - Classify test sentences
   - Combine results
2. Add progress indicators (print statements)
3. Add error handling

**Acceptance Criteria**:
- Complete pipeline runs successfully
- Progress updates shown to user
- Errors handled gracefully

---

### Task 5.3: Implement Output Presentation
**Status**: Not Started
**Estimated Time**: 30 minutes
**Priority**: High
**Dependencies**: Task 5.2

**Steps**:
1. Display Phase 1 output (sentences, tokens, vectors)
2. Display Phase 2 output (K-means clusters)
3. Display Phase 3 output (final clusters with test data)
4. Save all outputs to files
5. Print summary statistics

**Output Sections**:
```
=== PHASE 1: DATA PROCESSING ===
[Show sample sentences with transformations]

=== PHASE 2: K-MEANS CLUSTERING ===
[Show clusters with training sentences]

=== PHASE 3: KNN CLASSIFICATION ===
[Show test sentence classifications]

=== FINAL RESULTS ===
[Show all clusters with both training and test sentences]

=== SUMMARY ===
- Total sentences: 160
- Training: 120
- Test: 40
- Clusters: 4
- K-means iterations: X
- Files saved: [list of output files]
```

**Acceptance Criteria**:
- All output sections displayed
- Results are well-formatted
- Summary is accurate

---

### Task 5.4: Add Configuration Options
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: Low
**Dependencies**: Task 5.2

**Steps**:
1. Create config dictionary or config.py
2. Make parameters configurable:
   - n_clusters
   - max_iter
   - knn_k
   - random_seed
   - vectorization method
3. Document configuration options

**Acceptance Criteria**:
- Configuration centralized
- Parameters easily adjustable
- Documentation added

---

## Phase 6: Testing and Validation

### Task 6.1: Create Test Data
**Status**: Not Started
**Estimated Time**: 10 minutes
**Priority**: Medium
**Dependencies**: None

**Steps**:
1. Create `tests/` directory
2. Create small test dataset (12 sentences)
3. Create expected outputs

**Acceptance Criteria**:
- Test directory created
- Test data prepared

---

### Task 6.2: Write Unit Tests
**Status**: Not Started
**Estimated Time**: 45 minutes
**Priority**: Medium
**Dependencies**: All module tasks

**Tests to Write**:
- test_data_generator.py
  - Test sentence generation
  - Test word count validation
- test_text_processor.py
  - Test tokenization
  - Test vectorization dimensions
  - Test normalization
- test_clustering.py
  - Test K-means execution
  - Test cluster assignment
- test_classifier.py
  - Test KNN training
  - Test prediction

**Acceptance Criteria**:
- All tests written
- All tests pass
- Code coverage > 80%

---

### Task 6.3: Integration Testing
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: High
**Dependencies**: Task 5.3

**Steps**:
1. Run complete pipeline with test dataset
2. Verify all outputs generated
3. Validate JSON structure
4. Check for errors or warnings

**Acceptance Criteria**:
- Pipeline runs end-to-end
- All outputs valid
- No errors

---

### Task 6.4: Manual Validation
**Status**: Not Started
**Estimated Time**: 30 minutes
**Priority**: High
**Dependencies**: Task 5.3

**Steps**:
1. Review generated sentences for quality
2. Inspect cluster assignments
3. Analyze category distribution in clusters
4. Evaluate test classification accuracy
5. Check output formatting

**Acceptance Criteria**:
- Sentences are meaningful
- Clusters make sense
- Outputs are readable

---

## Phase 7: Documentation and Cleanup

### Task 7.1: Add Code Documentation
**Status**: Not Started
**Estimated Time**: 30 minutes
**Priority**: Medium
**Dependencies**: All coding tasks

**Steps**:
1. Add/review docstrings for all functions
2. Add type hints
3. Add inline comments for complex logic
4. Update module docstrings

**Acceptance Criteria**:
- All public functions documented
- Type hints added
- Documentation is clear

---

### Task 7.2: Update README
**Status**: Not Started
**Estimated Time**: 15 minutes
**Priority**: Medium
**Dependencies**: Task 5.3

**Steps**:
1. Add installation instructions
2. Add usage examples
3. Add output examples
4. Update dependencies

**Acceptance Criteria**:
- README is complete and accurate
- Instructions are clear
- Examples are helpful

---

### Task 7.3: Finalize requirements.txt
**Status**: Not Started
**Estimated Time**: 5 minutes
**Priority**: High
**Dependencies**: Task 0.3

**Steps**:
1. Run `pip freeze > requirements.txt`
2. Review and remove unnecessary packages
3. Pin versions for reproducibility

**Acceptance Criteria**:
- All required packages listed
- Versions pinned
- No extraneous packages

---

### Task 7.4: Code Cleanup
**Status**: Not Started
**Estimated Time**: 20 minutes
**Priority**: Low
**Dependencies**: All coding tasks

**Steps**:
1. Remove debug print statements
2. Remove commented-out code
3. Format code with black
4. Run linter (pylint or flake8)
5. Fix any warnings

**Acceptance Criteria**:
- Code is clean and formatted
- No linter warnings
- No debug code

---

## Summary

### Total Tasks: 46
- **Completed**: 1
- **In Progress**: 0
- **Not Started**: 45

### Estimated Total Time: ~9.5 hours
- Phase 0: 0.5 hours
- Phase 1: 2 hours
- Phase 2: 1.5 hours
- Phase 3: 1.5 hours
- Phase 4: 1 hour
- Phase 5: 1.5 hours
- Phase 6: 1.5 hours
- Phase 7: 1 hour

### Critical Path
1. Setup (Tasks 0.2, 0.3, 0.4)
2. Data Generation (Tasks 1.1-1.7)
3. Text Processing (Tasks 2.1-2.6)
4. Clustering (Tasks 3.1-3.5)
5. Classification (Tasks 4.1-4.4)
6. Integration (Tasks 5.1-5.3)
7. Validation (Task 6.3, 6.4)

---

**Next Task**: Task 0.2 - Set Up Virtual Environment

**Document Status**: Initial draft
**Last Updated**: 2025-11-09
