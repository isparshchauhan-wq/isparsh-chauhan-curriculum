# <font color='#1d4ed8'>Lecture Script: The Machine Learning Workflow</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Frame and evaluate a prediction | Describe the ML workflow from problem framing to evaluation | 25 |
| 2 | Choose a learning approach | Distinguish supervised from unsupervised learning with examples | 25 |
| 3 | Assemble a pipeline | Assemble preprocessing and modelling steps into a scikit-learn pipeline | 35 |
| 4 | Protect evaluation and repeat work | Explain why a pipeline prevents leakage and makes work reproducible | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend most time on the pipeline and its training boundary.

## <font color='blue'>Scenario</font>

A Swiggy-style delivery service wants to warn a customer before an order is likely to arrive late. The data is invented for teaching; each row represents an order with distance, item count and a recorded late flag.

> <font color="red">**🎯 Instructor Note**</font> This is a teaching scenario, not a claim about the company. The fixture is `data/orders.csv`.

## <font color='blue'>Problem Statement</font>

A team promises every customer a fast arrival. Some orders arrive late, and customers receive no warning. How can the team check whether a warning model might help?

> <font color='purple'>**How can we build and assess a useful warning without letting the answer leak into training?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should the model learn its scaling values from all orders before evaluation?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Problem framing, holdout evaluation | Define an outcome and test on unseen examples. |
| 2 | Labels and groups | Decide whether known answers are available. |
| 3 | scikit-learn pipeline | Chain a scaler and a classifier. |
| 4 | Train-only fitting | Keep evaluation data outside learned preprocessing. |

## <font color='blue'>How: Walking Through the warning</font>

```mermaid
flowchart LR
 A["Topic 1: Frame and evaluate"] --> B["Topic 2: Choose learning approach"]
 B --> C["Topic 3: Assemble pipeline"]
 C --> D["Topic 4: Protect evaluation"]
 D --> E["Closing: Decide"]
```

## <font color='blue'>Topic 1: ML Workflow</font> `25 min`

> <font color='purple'>**What must we decide before fitting a model?**</font>

### <font color='green'>Example: Define the warning</font>

Predict whether an order will be late using distance and item count available before dispatch. Define the target as the observed late flag, select a meaningful metric, collect representative examples, split them, fit on the training set and evaluate on the held-out set. Compare the result with a simple baseline before deciding whether to use the warning.

#### <font color='#c2410c'>Logic Explanation</font>

A test set estimates performance on similar unseen orders; it does not guarantee performance under changed conditions. A false negative misses a late order, while a false positive causes an unnecessary warning. Accuracy alone can hide either problem.

> <font color='green'>**Result**</font> A measurable question and a held-out test make the decision assessable.

The data contains 120 invented orders. The chart counts their recorded outcomes; a larger group can make accuracy misleading if a model always predicts that group.

<p align="center"><img src="images/01_outcomes.png" alt="Bar chart of recorded on-time and late orders" width="900"></p>

### <font color='green'>Extending it: Consider timing</font>

Would actual arrival time be a valid input for a pre-dispatch warning? No: it becomes known after the decision, so it leaks the answer. Use only information available at prediction time.

### <font color='purple'>Quiz 1</font>

**Question:** What is the first useful action?

**Options:**
- A) Define the prediction and decision time.
- B) Evaluate on the training set alone.
- C) Include actual arrival time as a feature.
- D) Deploy without defining the target.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the decision determines the target and valid features.
- **B)** Training performance does not measure held-out performance.
- **C)** Arrival time is unavailable when the warning is made.
- **D)** The target must be defined before modelling.

## <font color='blue'>Topic 2: Supervised vs Unsupervised</font> `25 min`

> <font color='purple'>**What learning approach fits our recorded late flags?**</font>

### <font color='green'>Example: Learn from known outcomes</font>

With late flags as labels, predicting a late flag is supervised classification. The model learns a mapping from features to known outcomes in the training examples.

#### <font color='#c2410c'>Logic Explanation</font>

A label is the outcome used during training. Distance and item count are inputs; the late flag is the target, not an input.

> <font color='green'>**Result**</font> The warning question is supervised because examples have outcomes.

The feature plot colours points by the recorded outcome for illustration. An unsupervised grouping would use the feature positions without these colours as training labels.

<p align="center"><img src="images/02_features.png" alt="Distance and item count for orders, coloured by late flag" width="900"></p>

### <font color='green'>Extending it: Find groups</font>

Without late flags, grouping orders by similar distance and item count is an unsupervised task. A cluster is not automatically a late-order label; it needs interpretation and does not establish a cause.

### <font color='purple'>Quiz 2</font>

**Question:** Which task is unsupervised?

**Options:**
- A) Predict a known late flag from past labelled orders.
- B) Group orders by similar features without outcome labels.
- C) Score a classifier against known outcomes.
- D) Train a classifier on known labels.

**Correct Answer:** B

**Explanation:**
- **A)** This learns from labelled outcomes.
- **B)** Correct: the grouping uses no target labels.
- **C)** This compares predictions with labels.
- **D)** This is supervised learning.

## <font color='blue'>Topic 3: scikit-learn workflow</font> `35 min`

> <font color='purple'>**How do we combine preparation and supervised modelling?**</font>

### <font color='green'>Example: Scale and classify</font>

The following cumulative Python example uses the sibling CSV. Run from the lecture directory. It splits before fitting, then places a `StandardScaler` and `LogisticRegression` in one pipeline. The split is illustrative; a real deployment may need a time-based split.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The pipeline learns scaling and model parameters only from training rows; the printed score is held-out accuracy.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
df = pd.read_csv('data/orders.csv')
X_train, X_test, y_train, y_test = train_test_split(df[['distance_km','items']], df['late'], test_size=0.25, random_state=16, stratify=df['late'])
pipe = make_pipeline(StandardScaler(), LogisticRegression(random_state=16))
pipe.fit(X_train, y_train)
print('test accuracy:', round(pipe.score(X_test, y_test), 3))
```

**Output**

```
test accuracy: 0.967
```

#### <font color='#c2410c'>Code Explanation</font>

- Imports load the table and the split, pipeline, scaling and classification tools.
- The CSV supplies features and a target; the split reserves a quarter of rows and retains class proportions.
- The pipeline fits both components on training data, then scores predictions on the held-out rows.

> <font color='green'>**Result**</font> The pipeline expresses a single trainable prediction procedure; its held-out accuracy is 0.967 on this invented sample.

The split contains 90 training and 30 test orders. This chart shows their distances; it does not establish that a random split represents future orders.

<p align="center"><img src="images/03_split.png" alt="Distance distributions for training and test orders" width="900"></p>

### <font color='green'>Extending it: Change the question</font>

If missing inputs can occur, add an imputer inside the pipeline before scaling and fit the entire pipeline only on training data. The supplied fixture has no missing values; the alternative requires its own execution before use.

### <font color='purple'>Quiz 3</font>

**Question:** What does `pipe.fit(X_train, y_train)` fit?

**Options:**
- A) Only the test set.
- B) Only the scaler, never the classifier.
- C) The scaler and classifier, using training rows.
- D) The target as a predictor.

**Correct Answer:** C

**Explanation:**
- **A)** Test rows are not passed to fit.
- **B)** The final estimator is fitted too.
- **C)** Correct: the pipeline fits its components in sequence.
- **D)** The target is passed as labels, not as an input feature.

## <font color='blue'>Topic 4: Leakage and reproducibility</font> `25 min`

> <font color='purple'>**Why does the training boundary matter for the score?**</font>

### <font color='green'>Example: Fit only on training orders</font>

The scaler learns a mean and scale from training inputs; it applies those same learned values to test inputs. Fitting it on all rows before splitting lets test-set information influence the transformation and can make evaluation misleading. A pipeline fitted separately inside each cross-validation fold similarly confines learned transformations to that fold's training portion.

#### <font color='#c2410c'>Logic Explanation</font>

A pipeline helps prevent this preprocessing leakage when the entire pipeline is fitted only on training data. It cannot prevent leakage already present in a feature, a poor split, or repeated tuning on the test set.

> <font color='green'>**Result**</font> Encapsulated preprocessing makes the training boundary explicit, but does not guarantee a valid study.

For the held-out orders, rows are actual classes and columns are predictions: 19 on-time orders are predicted on time, one is warned unnecessarily, and all 10 late orders are identified. This small sample cannot establish future performance.

<p align="center"><img src="images/04_confusion.png" alt="Confusion matrix: 19 true on-time, 1 false late warning, 0 missed late, 10 correctly predicted late" width="900"></p>

### <font color='green'>Extending it: Repeat the experiment</font>

Record the input data, split seed, preprocessing, model settings and library versions. A pipeline packages the transformation order and parameters; identical data and environment are still needed for a reliable rerun, and fixed seeds do not guarantee identical results across every system.

### <font color='purple'>Quiz 4</font>

**Question:** Which practice best protects held-out evaluation?

**Options:**
- A) Fit the scaler on all orders before the split.
- B) Use actual arrival time at dispatch.
- C) Tune repeatedly against the final test set.
- D) Fit the complete pipeline on training rows and evaluate on untouched test rows.

**Correct Answer:** D

**Explanation:**
- **A)** Test data influences learned scaling.
- **B)** The feature is unavailable at prediction time.
- **C)** Repeated tuning can overfit the test set.
- **D)** Correct: the learned preprocessing and model stay within the training boundary.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The team can frame a late-order warning, use labels for supervised classification, combine scaling and modelling in a pipeline, and assess it on held-out data. Investigate missed late orders and unnecessary warnings before any deployment decision.

### <font color='green'>Outcome</font>

| | Fit before split | Fit pipeline on training data |
|:--|:--|:--|
| Scaling sees test inputs | Yes | No |
| Held-out evaluation | Potentially contaminated | Protected from this preprocessing leak |

> <font color='green'>**Therefore,**</font> Fit on training orders and assess on untouched orders, while checking whether the split and features reflect the real decision.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, scaling should not learn from all orders before evaluation.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Workflow | Frame, collect, split, fit and evaluate against a baseline. |
| Supervised and unsupervised | Labelled prediction and unlabelled grouping answer different questions. |
| Pipeline | Chain preprocessing and modelling in one estimator. |
| Leakage and reproducibility | Fit on training data and record the complete experiment. |
| **Practical value** | Assess a warning before deciding whether it is useful. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
