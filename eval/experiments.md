
# Retrieval Experiments

## Experiment 1: Baseline Evaluation

### Objective
Evaluate the initial keyword-based retrieval system
using the 10-question test set.

### Configuration
- Retrieval method: Keyword-based search
- Chunking: One PDF page per chunk
- Top K: 4
- Clause number matching: Enabled
- Date-based ranking: Enabled

### Result

| Metric | Result |
|---|---:|
| Total questions | 10 |
| Passed | 10 |
| Failed | 0 |
| Accuracy | 100% |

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

| Configuration | Passed | Accuracy |
|---|---:|---:|
| Top K = 4 (Baseline) | 10/10 | 100% |
| Top K = 2 | 10/10 | 100% |

### Observation
Both configurations achieved the same accuracy
on the current 10-question evaluation set.

Top K = 2 retrieves fewer chunks, which may reduce
unnecessary context sent to the language model.

However, the current test set is small, so more
testing is needed before choosing a final setting.

### Final Configuration
Top K = 4 (restored as the original setting).
