# Project Planning Document

## Behavioral Text Clustering and Classification

**Project Start Date**: 2025-11-09
**Estimated Completion**: 2025-11-09
**Status**: Planning Phase

---

## Executive Summary

This project implements a complete machine learning pipeline for text clustering and classification. We will generate 160 behavioral description sentences, apply K-means clustering to group similar sentences, and use KNN to classify new sentences into established clusters.

---

## Project Phases

### Phase 0: Setup and Prerequisites ✓
**Status**: Complete
**Duration**: 15 minutes

**Activities**:
- [x] Create PRD document
- [x] Create README document
- [x] Create CLAUDE notes document
- [x] Create PLANNING document
- [x] Create TASKS document
- [ ] Set up virtual environment
- [ ] Install dependencies
- [ ] Create project directory structure

**Deliverables**:
- Virtual environment configured
- All dependencies installed
- Project structure in place

---

### Phase 1: Data Generation
**Duration**: 30-45 minutes
**Priority**: High

**Objectives**:
- Generate 120 training sentences (30 each: dogs, cats, fish, humans)
- Generate 40 test sentences (10 each: dogs, cats, fish, humans)
- Ensure sentence quality, diversity, and adherence to 50-word limit

**Implementation Steps**:

1. **Create data_generator.py module**
   - Define sentence generation functions
   - Implement category-specific generators
   - Add validation for word count and quality

2. **Generate training data (120 sentences)**
   - Dog behaviors: 30 sentences
   - Cat behaviors: 30 sentences
   - Fish behaviors: 30 sentences
   - Human behaviors: 30 sentences

3. **Generate test data (40 sentences)**
   - Dog behaviors: 10 sentences
   - Cat behaviors: 10 sentences
   - Fish behaviors: 10 sentences
   - Human behaviors: 10 sentences

4. **Save and validate**
   - Save to JSON files
   - Manual review for quality
   - Verify counts and word limits

**Success Criteria**:
- 160 total sentences generated
- All sentences under 50 words
- Diverse and meaningful content
- Properly categorized and saved

**Risk Mitigation**:
- Create sentence templates for consistency
- Mix automatic generation with manual curation
- Review sample from each category

---

### Phase 2: Text Processing Pipeline
**Duration**: 45-60 minutes
**Priority**: High

**Objectives**:
- Tokenize all sentences
- Convert to numerical vectors
- Normalize vectors
- Display and save all transformations

**Implementation Steps**:

1. **Create text_processor.py module**
   - Implement tokenization function
   - Implement vectorization function (SBERT or TF-IDF)
   - Implement normalization function

2. **Process training sentences (120)**
   - Tokenize each sentence
   - Generate vectors
   - Apply L2 normalization
   - Maintain sentence-to-vector mapping

3. **Process test sentences (40)**
   - Apply same pipeline
   - Ensure dimensionality consistency

4. **Output presentation**
   - Display sentences with tokens
   - Display vectors (truncated for readability)
   - Display normalized vectors
   - Save to JSON files

**Success Criteria**:
- All 160 sentences tokenized
- Consistent vector dimensions across all sentences
- Vectors properly normalized (unit length)
- All transformations saved and displayable

**Technical Decisions**:
- Vectorization method: Sentence-BERT (primary) or TF-IDF (fallback)
- Normalization: L2 normalization
- Token preservation: Store for traceability

---

### Phase 3: K-means Clustering
**Duration**: 30-45 minutes
**Priority**: High

**Objectives**:
- Implement K-means algorithm
- Cluster 120 training sentences into 4 groups
- Limit to 10 iterations maximum
- Label clusters A, B, C, D

**Implementation Steps**:

1. **Create clustering.py module**
   - Import and configure sklearn KMeans
   - Set parameters: n_clusters=4, max_iter=10, init='k-means++'
   - Set random seed for reproducibility

2. **Run K-means on training data**
   - Fit on 120 normalized vectors
   - Extract cluster assignments
   - Get final centroids
   - Record iteration count

3. **Analyze clusters**
   - Count sentences per cluster
   - Calculate cluster distribution by category
   - Compute cluster quality metrics (optional)

4. **Output presentation**
   - Display each cluster with assigned sentences
   - Show cluster statistics
   - Save cluster assignments to JSON
   - Include metadata (iterations, convergence status)

**Success Criteria**:
- All 120 sentences assigned to clusters A, B, C, or D
- Algorithm stops at or before iteration 10
- Clusters contain reasonable distributions
- Results saved and displayable

**Parameters**:
```python
n_clusters = 4
max_iter = 10
init = 'k-means++'
random_state = 42  # for reproducibility
```

**Risk Mitigation**:
- Use K-means++ to improve initialization
- Accept non-convergence as valid outcome
- Document iteration count and centroid stability

---

### Phase 4: KNN Classification
**Duration**: 30-45 minutes
**Priority**: High

**Objectives**:
- Implement KNN algorithm
- Classify 40 test sentences
- Assign to existing clusters (A, B, C, D)
- Use K-means results as ground truth

**Implementation Steps**:

1. **Create classifier.py module**
   - Import and configure sklearn KNeighborsClassifier
   - Set parameters: n_neighbors=5, metric='euclidean'

2. **Prepare training data for KNN**
   - Use 120 normalized vectors as features
   - Use cluster assignments from K-means as labels

3. **Train KNN classifier**
   - Fit on training data
   - Validate configuration

4. **Classify test sentences**
   - Predict cluster for each of 40 test sentences
   - Extract confidence scores (optional)
   - Map predictions to cluster labels (A, B, C, D)

5. **Output presentation**
   - Display test sentences with predictions
   - Show distribution across clusters
   - Highlight interesting cases

**Success Criteria**:
- All 40 test sentences classified
- Predictions map to clusters A, B, C, or D
- Results are reproducible
- Output is clear and interpretable

**Parameters**:
```python
n_neighbors = 5
metric = 'euclidean'
weights = 'uniform'
```

---

### Phase 5: Integration and Presentation
**Duration**: 30-45 minutes
**Priority**: High

**Objectives**:
- Create main.py orchestration script
- Run complete pipeline
- Generate comprehensive outputs
- Format for readability

**Implementation Steps**:

1. **Create main.py**
   - Import all modules
   - Orchestrate full pipeline
   - Add progress indicators
   - Handle errors gracefully

2. **Phase 1 output: Sentences and vectors**
   ```
   === TRAINING DATA (120 sentences) ===

   Sentence 1 (dog):
   Text: The dog wagged its tail...
   Tokens: ['the', 'dog', 'wagged', ...]
   Vector: [0.123, -0.456, ...]
   Normalized: [0.089, -0.331, ...]
   ```

3. **Phase 2 output: K-means clusters**
   ```
   === K-MEANS CLUSTERING RESULTS ===
   Converged in 7 iterations

   Cluster A (28 sentences):
   - [dog] The dog wagged its tail...
   - [dog] Dogs bark loudly when...
   [...]
   ```

4. **Phase 3 output: Final classification**
   ```
   === FINAL CLUSTERS WITH TEST DATA ===

   Cluster A (33 sentences total):
   [Training - 28 sentences]:
   - [dog] The dog wagged...

   [Test - 5 sentences]:
   - [dog] The puppy jumped...
   ```

5. **Save all outputs**
   - outputs/tokens.json
   - outputs/vectors.json
   - outputs/normalized_vectors.json
   - outputs/kmeans_clusters.json
   - outputs/final_clusters.json

**Success Criteria**:
- Complete pipeline runs without errors
- All outputs generated and saved
- Results are well-formatted and readable
- Summary statistics provided

---

## Development Timeline

```
Day 1 (2025-11-09):
├── 00:00-00:15  Setup and prerequisites
├── 00:15-01:00  Data generation (Phase 1)
├── 01:00-02:00  Text processing (Phase 2)
├── 02:00-02:45  K-means clustering (Phase 3)
├── 02:45-03:30  KNN classification (Phase 4)
└── 03:30-04:15  Integration and presentation (Phase 5)

Total: ~4 hours
```

---

## Resource Allocation

### Development Resources
- **Developer Time**: 4 hours
- **Testing Time**: 30 minutes
- **Documentation Time**: 30 minutes (concurrent)

### Computational Resources
- **CPU**: Minimal (vectorization may take 1-2 minutes)
- **Memory**: ~1GB (SBERT model loading)
- **Storage**: <10MB for all outputs

### Dependencies
- Python 3.7+
- numpy, pandas, scikit-learn
- NLTK or sentence-transformers
- Standard library modules

---

## Quality Assurance Plan

### Code Quality
- [ ] PEP 8 compliance (use black formatter)
- [ ] Type hints for all functions
- [ ] Docstrings (Google style)
- [ ] Error handling with meaningful messages

### Testing Strategy

**Unit Tests**:
- Test data generation (valid sentences, word count)
- Test tokenization (proper splitting)
- Test vectorization (correct dimensions)
- Test normalization (unit vectors)
- Test clustering (4 clusters, valid assignments)
- Test classification (predictions in valid range)

**Integration Tests**:
- Run pipeline with small dataset (12 sentences)
- Verify output file creation
- Validate JSON structure

**Manual Validation**:
- Review generated sentences for quality
- Inspect cluster assignments for sensibility
- Check test classification accuracy

### Acceptance Criteria
- All 160 sentences processed successfully
- K-means completes within 10 iterations
- All test sentences classified
- Outputs are formatted and saved correctly
- No runtime errors or warnings

---

## Risk Management

### High-Priority Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Poor sentence quality | Medium | High | Manual review, templates |
| K-means non-convergence | Medium | Low | Accept as valid, use K-means++ |
| Dependency conflicts | Low | Medium | Use virtual environment |
| Vector dimension mismatch | Low | High | Validate dimensions early |
| Poor cluster separation | Medium | Medium | Use quality vectorization (SBERT) |

### Contingency Plans

**If SBERT fails to install**:
- Fall back to TF-IDF vectorization
- Document the change in outputs

**If K-means produces poor clusters**:
- Try different random seeds
- Increase max iterations (if allowed)
- Use PCA visualization to understand data

**If KNN accuracy is very low**:
- Adjust K parameter
- Verify vector normalization
- Check for data quality issues

---

## Communication Plan

### Progress Updates
- Console output with progress indicators
- Log files for debugging (optional)
- Final summary report

### Documentation
- Inline code comments
- Module docstrings
- README with usage instructions
- This PLANNING document

### Deliverables Checklist
- [ ] Source code (src/*.py)
- [ ] Data files (data/*.json)
- [ ] Output files (outputs/*.json)
- [ ] Documentation (*.md files)
- [ ] Requirements file (requirements.txt)

---

## Success Metrics

### Quantitative Metrics
- ✅ 120 training sentences generated
- ✅ 40 test sentences generated
- ✅ All sentences ≤ 50 words
- ✅ 4 clusters created
- ✅ ≤ 10 K-means iterations
- ✅ All test sentences classified
- ✅ All outputs saved

### Qualitative Metrics
- Sentence diversity and realism
- Cluster interpretability
- Code readability and maintainability
- Documentation completeness

---

## Post-Implementation Review

### Questions to Answer
1. What did the clusters represent? (animal types, behavior types, etc.)
2. How accurate was KNN classification?
3. Did K-means converge within 10 iterations?
4. Were there any surprising patterns?

### Lessons Learned
- What worked well?
- What would you do differently?
- What was more/less difficult than expected?

### Future Improvements
- Visualization of clusters
- Hyperparameter tuning
- Alternative algorithms
- Larger datasets

---

## Appendix

### File Structure Reference
```
lesson16/
├── venv/                          # Virtual environment (not in git)
├── src/
│   ├── __init__.py               # Package initialization
│   ├── data_generator.py         # Phase 1
│   ├── text_processor.py         # Phase 2
│   ├── clustering.py             # Phase 3
│   ├── classifier.py             # Phase 4
│   └── main.py                   # Phase 5
├── data/
│   ├── training_sentences.json   # 120 sentences
│   └── test_sentences.json       # 40 sentences
├── outputs/
│   ├── tokens.json
│   ├── vectors.json
│   ├── normalized_vectors.json
│   ├── kmeans_clusters.json
│   └── final_clusters.json
├── tests/                        # Unit tests (optional)
├── requirements.txt
├── README.md
├── PRD.md
├── CLAUDE.md
├── PLANNING.md                   # This document
└── TASKS.md
```

### Command Reference

**Setup**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Run**:
```bash
python src/main.py
```

**Deactivate**:
```bash
deactivate
```

---

**Document Status**: Planning Phase
**Next Steps**: Begin Phase 0 (Setup)
**Last Updated**: 2025-11-09
