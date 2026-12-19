# Retrieval Experiments

## Experiment 1: Baseline Evaluation

### Objective

Evaluate the initial keyword-based retrieval system
using the 10-question test set.

### Configuration

* Retrieval method: Keyword-based search
* Chunking: One PDF page per chunk
* Top K: 4
* Clause number matching: Enabled
* Date-based ranking: Enabled

### Result

|Metric|Result|
|-|-:|
|Total questions|10|
|Passed|10|
|Failed|0|
|Accuracy|100%|

### Observation

All 10 questions passed the current evaluation.
The evaluator checked expected keywords, source
documents, and the don't-know flag.

### Note

This is the baseline result on the current test set.
Further retrieval experiments will be compared
against this baseline.



## Experiment 2: Top K Comparison

### Objective

Compare retrieval performance with different Top K values.

### Configurations Tested

|Configuration|Passed|Accuracy|
|-|-:|-:|
|Top K = 4 (Baseline)|10/10|100%|
|Top K = 2|10/10|100%|

### Observation

Both configurations achieved the same accuracy
on the current 10-question evaluation set.

Top K = 2 retrieves fewer chunks, which may reduce
unnecessary context sent to the language model.

However, the current test set is small, so more
testing is needed before choosing a final setting.

### Final Configuration

Top K = 4 (restored as the original setting).





## Experiment 3: Topic-Based Retrieval Improvement



### Objective

Improve retrieval relevance by reducing weak keyword matches and prioritizing documents related to the question topic.



### Changes Implemented

- Added topic-specific rules for attendance, examinations, and fee/refund documents.

- Introduced topic-aware relevance scoring.

- Filtered weak keyword matches before applying topic bonuses.

- Preserved exact clause-number matching.

- Retained date-based document ranking.



### Results



| Metric | Before | After |

|---|---:|---:|

| Official evaluation score | 50/50 | 50/50 |

| Overall accuracy | 100% | 100% |

| Automated unit tests | 13/13 | 14/14 |



### Manual Verification

A re-evaluation question was tested after the change.



The system returned the relevant examination circular and academic regulations, including the application procedure, deadline, and fee.



### Observation

The official evaluation score remained unchanged after the retrieval improvement.



The additional retrieval test passed, and the manual re-evaluation query returned relevant source documents.



### Conclusion

Topic-based retrieval improved the retrieval logic while maintaining the existing official evaluation performance.



Further testing with additional questions is recommended to evaluate retrieval quality across different topics.



