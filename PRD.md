# Product Requirements Document (PRD)
## Text Clustering and Classification System

### 1. Project Overview

**Project Name:** Behavioral Text Clustering and Classification

**Version:** 1.0

**Date:** 2025-11-09

**Purpose:** Build a Python-based system that demonstrates unsupervised learning (K-means clustering) and supervised classification (KNN) on behavioral text data describing dogs, cats, fish, and humans.

---

### 2. Objectives

- Generate meaningful sentences describing animal and human behaviors
- Implement text vectorization and normalization
- Apply K-means clustering algorithm to group similar sentences
- Use KNN algorithm to classify new sentences into existing clusters
- Demonstrate the complete ML pipeline from data generation to classification

---

### 3. Technical Requirements

#### 3.1 Environment Setup
- **Language:** Python 3.x
- **Environment:** Virtual environment (venv)
- **Dependencies:**
  - Natural Language Processing library (e.g., NLTK, spaCy, or transformers)
  - Vector computation (NumPy)
  - Machine Learning algorithms (scikit-learn)
  - Data manipulation (Pandas)
  - Visualization (optional: Matplotlib, Seaborn)

#### 3.2 Data Generation Requirements

**Training Dataset (120 sentences):**
- 30 sentences describing dog behavior
- 30 sentences describing cat behavior
- 30 sentences describing fish behavior
- 30 sentences describing human behavior

**Constraints:**
- Maximum 50 words per sentence
- Sentences must be meaningful and contextually relevant
- Diverse behavioral descriptions within each category

**Test Dataset (40 sentences):**
- 10 sentences about dog behavior
- 10 sentences about cat behavior
- 10 sentences about fish behavior
- 10 sentences about human behavior

#### 3.3 Text Processing Pipeline

**Step 1: Tokenization**
- Convert sentences into tokens
- Use appropriate tokenization method (word-level)

**Step 2: Vectorization**
- Convert tokens into numerical vectors
- Options: TF-IDF, Word2Vec, or sentence embeddings
- Ensure consistent vector dimensions across all sentences

**Step 3: Normalization**
- Apply vector normalization (L2 normalization recommended)
- Ensure all vectors have unit length for distance calculations

#### 3.4 K-means Clustering Requirements

**Algorithm Parameters:**
- Number of clusters: 4 (labeled A, B, C, D)
- Maximum iterations: 10
- Initialization method: Random or K-means++
- Distance metric: Euclidean distance

**Output Requirements:**
- Cluster assignments for all 120 sentences
- Final cluster centroids
- Iteration count until convergence

#### 3.5 KNN Classification Requirements

**Algorithm Parameters:**
- Use clusters from K-means as ground truth
- K value: To be determined (recommend k=3 or k=5)
- Distance metric: Euclidean distance (consistent with K-means)

**Output Requirements:**
- Classification of all 40 new sentences
- Assignment to clusters A, B, C, or D
- Confidence scores (optional)

---

### 4. Deliverables

#### 4.1 Code Structure
```
lesson16/
├── venv/                          # Virtual environment
├── src/
│   ├── __init__.py
│   ├── data_generator.py          # Generate 120 + 40 sentences
│   ├── text_processor.py          # Tokenization and vectorization
│   ├── clustering.py              # K-means implementation
│   ├── classifier.py              # KNN implementation
│   └── main.py                    # Main execution script
├── data/
│   ├── training_sentences.json    # 120 sentences
│   ├── test_sentences.json        # 40 sentences
│   └── results/                   # Output files
├── outputs/
│   ├── tokens.json                # Tokenized data
│   ├── vectors.json               # Vector representations
│   ├── normalized_vectors.json    # Normalized vectors
│   ├── kmeans_clusters.json       # K-means results
│   └── final_clusters.json        # Final classification results
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
└── PRD.md                         # This document
```

#### 4.2 Output Presentations

**Phase 1 Output:**
- Display all 120 sentences with their:
  - Original text
  - Tokens
  - Vector representation
  - Normalized vector

**Phase 2 Output:**
- K-means clustering results showing:
  - Cluster A with assigned sentences
  - Cluster B with assigned sentences
  - Cluster C with assigned sentences
  - Cluster D with assigned sentences
  - Number of iterations executed

**Phase 3 Output:**
- Final clusters showing:
  - All 120 original sentences with their cluster assignments
  - All 40 new sentences with their KNN-predicted cluster assignments
  - Combined view of each cluster (A, B, C, D) with both original and new sentences

---

### 5. Functional Requirements

#### FR-1: Data Generation
- System shall generate 120 meaningful training sentences
- System shall generate 40 meaningful test sentences
- Sentences shall adhere to word count limits
- Sentences shall be diverse and contextually appropriate

#### FR-2: Text Processing
- System shall tokenize all sentences
- System shall convert tokens to numerical vectors
- System shall normalize all vectors
- System shall maintain sentence-to-vector mapping

#### FR-3: K-means Clustering
- System shall implement K-means algorithm
- System shall limit iterations to maximum 10
- System shall assign each training sentence to one of 4 clusters
- System shall label clusters as A, B, C, D

#### FR-4: KNN Classification
- System shall implement KNN algorithm
- System shall classify 40 test sentences
- System shall assign test sentences to existing clusters
- System shall use training cluster assignments as ground truth

#### FR-5: Presentation
- System shall display all intermediate results
- System shall format output in readable structure
- System shall save results to JSON files
- System shall provide summary statistics

---

### 6. Non-Functional Requirements

#### NFR-1: Performance
- Data generation should complete within 5 minutes
- K-means clustering should complete within 10 iterations
- KNN classification should complete within 1 minute

#### NFR-2: Maintainability
- Code shall follow PEP 8 style guidelines
- Functions shall have docstrings
- Code shall be modular and reusable

#### NFR-3: Reproducibility
- Results shall be reproducible with random seed control
- Virtual environment shall ensure dependency consistency

#### NFR-4: Usability
- Clear console output during execution
- Progress indicators for long-running operations
- Error handling with meaningful messages

---

### 7. Success Criteria

- All 120 training sentences generated and processed successfully
- K-means algorithm converges within 10 iterations
- All 40 test sentences classified into one of the 4 clusters
- Output files contain complete and accurate data
- Code runs without errors in virtual environment
- Results are interpretable and well-formatted

---

### 8. Assumptions and Constraints

**Assumptions:**
- Python 3.7+ is available
- Sufficient memory for vector operations
- Text descriptions accurately represent behaviors

**Constraints:**
- Maximum 10 K-means iterations (hard limit)
- Maximum 50 words per sentence
- Exactly 4 clusters required
- Must use virtual environment

---

### 9. Future Enhancements (Out of Scope for v1.0)

- Visualization of clusters (2D/3D projections)
- Comparative analysis of different vectorization methods
- Hyperparameter tuning for K and cluster count
- Cross-validation of classification accuracy
- Web interface for interactive exploration
- Support for additional behavioral categories

---

### 10. Timeline

**Estimated Development Time:**
- Environment setup: 15 minutes
- Data generation module: 30 minutes
- Text processing pipeline: 45 minutes
- K-means implementation: 30 minutes
- KNN implementation: 30 minutes
- Output formatting and presentation: 30 minutes
- Testing and debugging: 30 minutes

**Total Estimated Time:** 3-4 hours

---

### 11. Dependencies

**Core Libraries:**
```
numpy>=1.24.0
scikit-learn>=1.3.0
pandas>=2.0.0
nltk>=3.8.0
```

**Optional Libraries:**
```
matplotlib>=3.7.0
seaborn>=0.12.0
sentence-transformers>=2.2.0
```

---

### 12. Risk Assessment

| Risk | Impact | Mitigation |
|------|--------|------------|
| K-means doesn't converge in 10 iterations | Medium | Use K-means++ initialization |
| Poor cluster separation | Medium | Use advanced vectorization (embeddings) |
| KNN misclassification | Low | Tune K parameter, use cross-validation |
| Sentence generation quality | Medium | Manual review and refinement |
| Dependency conflicts | Low | Use virtual environment |

---

**Document Status:** Draft
**Approved By:** Pending
**Last Updated:** 2025-11-09
