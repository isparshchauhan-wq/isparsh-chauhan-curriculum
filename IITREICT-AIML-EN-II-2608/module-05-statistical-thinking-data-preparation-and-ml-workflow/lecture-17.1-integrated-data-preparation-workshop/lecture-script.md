# <font color='#1d4ed8'>Lecture Script: Integrated Data Preparation Workshop</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Inspect the raw orders | Run a full preparation workflow on a raw dataset: clean, engineer, scale, split | 30 |
| 2 | Clean and engineer features | Make and defend preparation decisions on real, messy data | 30 |
| 3 | Split and prepare model inputs | Produce a model-ready dataset with a documented preparation log | 30 |
| 4 | Review and document choices | Review a peer's preparation choices and give structured feedback | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Give learners time to defend cleaning and split decisions; keep the closing concise.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping app wants to predict whether an order will be late using information available when it is placed. A mentor receives a messy order table and must prepare it for a future model.

> <font color="red">**🎯 Instructor Note**</font> The data is invented for teaching; it does not describe the company. Run from the lecture folder with `data/orders.csv` present.

## <font color='blue'>Problem Statement</font>

A duplicate order and empty fields distort an analyst's table. A model built from it may give misleading results.

> <font color='purple'>**How can we make a defensible model-ready table and show another analyst what we did?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should the test set help choose the median used to fill missing values?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas | Inspect rows and missing values |
| 2 | pandas | Clean labels and make a feature |
| 3 | scikit-learn | Split and fit transformations on training data |
| 4 | Preparation log | Review evidence and decisions |

## <font color='blue'>How: Walking Through the orders</font>

```mermaid
flowchart LR
 A["Topic 1: Inspect"] --> B["Topic 2: Clean and engineer"]
 B --> C["Topic 3: Split and prepare"]
 C --> D["Topic 4: Review and document"]
 D --> E["Closing: Defensible handoff"]
```

## <font color='blue'>Topic 1: Inspect the raw orders</font> `30 min`

> <font color='purple'>**What problems are present in the order table?**</font>

### <font color='green'>Example: Inspect the raw file</font>

The CSV has one row repeated exactly. Missing values are unknown, not zeros. The ID identifies an order; it is not a predictor.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction, then compare it with the output.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
raw = pd.read_csv('data/orders.csv')
print('rows, duplicate IDs, missing basket:', len(raw), raw.order_id.duplicated().sum(), raw.basket.isna().sum())
```

**Output**

```
rows, duplicate IDs, missing basket: 121 1 3
```

#### <font color='#c2410c'>Code Explanation</font>

- The code loads the CSV and counts duplicate IDs and missing baskets.

> <font color='green'>**Result**</font> The raw file has quality issues to investigate.

<p align="center"><img src="images/01_missing.png" alt="Raw missing-value counts" width="900"></p>

### <font color='green'>Extending it: Discuss a decision</font>

If an ID repeats with different values, do not silently keep one: investigate the source and define a rule before removing it.

#### <font color='#c2410c'>Logic Explanation</font>

The decision depends on the data's meaning and the intended prediction setting.

### <font color='purple'>Quiz 1</font>

**Question:** Which rows can safely be removed by the shown exact-duplicate rule?

**Options:**
- A) Identical complete rows
- B) All rows with missing values
- C) Every large order
- D) All repeated cities

**Correct Answer:** A

**Explanation:**
- **A)** Correct: exact copies carry the same values.
- **B)** Missingness alone is not duplication.
- **C)** Large orders may be valid.
- **D)** Cities can occur in many orders.

## <font color='blue'>Topic 2: Clean and engineer features</font> `30 min`

> <font color='purple'>**How can we make the inspected rows consistent without concealing unusual values?**</font>

### <font color='green'>Example: Clean the orders</font>

Remove exact duplicates, normalize city labels and divide basket value by item count. The large basket is retained as a plausible but unverified outlier; ask the data owner before excluding it. All item counts are positive in this file.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction, then compare it with the output.

```python
clean = raw.drop_duplicates().copy()
clean['city'] = clean['city'].str.strip().str.lower().replace('', float('nan'))
clean['per_item'] = clean['basket'] / clean['items']
print('rows, missing city, max basket:', len(clean), clean.city.isna().sum(), int(clean.basket.max()))
```

**Output**

```
rows, missing city, max basket: 120 1 9000
```

#### <font color='#c2410c'>Code Explanation</font>

- The code removes exact copies, normalizes city and creates a per-item feature.

> <font color='green'>**Result**</font> The cleaned rows have consistent city labels and an engineered feature.

<p align="center"><img src="images/02_basket.png" alt="Distribution of basket values" width="900"></p>

### <font color='green'>Extending it: Discuss a decision</font>

A missing basket also makes `per_item` missing; both are imputed using their own training medians. This choice can weaken the exact arithmetic relationship, so document it and compare alternatives during validation.

#### <font color='#c2410c'>Logic Explanation</font>

The decision depends on the data's meaning and the intended prediction setting.

### <font color='purple'>Quiz 2</font>

**Question:** Why keep the large basket for now?

**Options:**
- A) All outliers are errors
- B) It may be valid and needs investigation
- C) The test set demands it
- D) Scaling removes the row

**Correct Answer:** B

**Explanation:**
- **A)** Outliers are not automatically errors.
- **B)** Correct: evidence is needed before deletion.
- **C)** The test set does not require retention.
- **D)** Scaling changes values, not row count.

## <font color='blue'>Topic 3: Split and prepare model inputs</font> `30 min`

> <font color='purple'>**How can the cleaned features be transformed without allowing the holdout to influence them?**</font>

### <font color='green'>Example: Fit on training data only</font>

Split before learning any statistic. The median and scaling parameters come only from training rows; the test set is transformed with those same parameters. Unknown cities are encoded as all zeros. The target and ID are excluded from the features. The random split assumes independent orders; use a time or customer split if deployment requires it.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction, then compare it with the output.

```python
train, test = train_test_split(clean, test_size=0.25, random_state=17, stratify=clean['late'])
num = Pipeline([('fill', SimpleImputer(strategy='median')), ('scale', StandardScaler())])
cat = Pipeline([('fill', SimpleImputer(strategy='most_frequent')), ('encode', OneHotEncoder(handle_unknown='ignore'))])
prep = ColumnTransformer([('num', num, ['basket', 'items', 'per_item']), ('city', cat, ['city'])])
X_train = prep.fit_transform(train)
X_test = prep.transform(test)
print('train, test, features:', X_train.shape[0], X_test.shape[0], X_train.shape[1])
print('train median basket:', float(prep.named_transformers_['num'].named_steps['fill'].statistics_[0]))
```

**Output**

```
train, test, features: 90 30 7
train median basket: 699.0
```

#### <font color='#c2410c'>Code Explanation</font>

- The code splits the rows, fits the transformer on training features and transforms both sets.

> <font color='green'>**Result**</font> Both matrices share the same fitted feature definitions.

<p align="center"><img src="images/03_city.png" alt="Counts of normalized city labels" width="900"></p>

### <font color='green'>Extending it: Discuss a decision</font>

Standard scaling uses $z=(x-\mu_{train})/\sigma_{train}$. A large outlier can affect mean and spread; compare a robust alternative using training and validation data, never the test set.

#### <font color='#c2410c'>Logic Explanation</font>

The decision depends on the data's meaning and the intended prediction setting.

### <font color='purple'>Quiz 3</font>

**Question:** Where should the imputer learn its median?

**Options:**
- A) All rows
- B) Test rows
- C) Training rows only
- D) The target column

**Correct Answer:** C

**Explanation:**
- **A)** All rows leak holdout information.
- **B)** Test rows are held out.
- **C)** Correct: learn from training rows.
- **D)** The target is not the feature median.

## <font color='blue'>Topic 4: Review and document choices</font> `20 min`

> <font color='purple'>**What evidence lets a peer review the prepared data?**</font>

### <font color='green'>Example: Check the handoff</font>

The feature matrix and target are separate: use `train['late']` and `test['late']` as labels. Keep the fitted transformer alongside the model so future inputs receive identical treatment.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction, then compare it with the output.

```python
print('train and test IDs overlap:', len(set(train.order_id) & set(test.order_id)))
print('train and test target counts:', train.late.value_counts().sort_index().tolist(), test.late.value_counts().sort_index().tolist())
print('feature names:', list(prep.get_feature_names_out()))
```

**Output**

```
train and test IDs overlap: 0
train and test target counts: [50, 40] [16, 14]
feature names: ['num__basket', 'num__items', 'num__per_item', 'city__city_delhi', 'city__city_goa', 'city__city_mumbai', 'city__city_pune']
```

#### <font color='#c2410c'>Code Explanation</font>

- The code checks ID overlap, target counts and the resulting feature names.

> <font color='green'>**Result**</font> The split has no shared order IDs and the feature names are available for review.

<p align="center"><img src="images/04_split.png" alt="Training and test row counts" width="900"></p>

### <font color='green'>Extending it: Discuss a decision</font>

Peer exercise: exchange the log and check duplicate handling, feature availability at prediction time, split choice, train-only fitting and unknown categories. Give one strength, one specific concern with evidence, and one actionable improvement. The author responds with a decision and reason.

#### <font color='#c2410c'>Logic Explanation</font>

The decision depends on the data's meaning and the intended prediction setting.

### <font color='purple'>Quiz 4</font>

**Question:** Which feedback best supports a peer?

**Options:**
- A) Looks fine
- B) Delete every unusual value
- C) Use test data to select the best cleaning rule
- D) State evidence, concern, and a specific improvement

**Correct Answer:** D

**Explanation:**
- **A)** This gives no evidence.
- **B)** Unusual values can be valid.
- **C)** This leaks test information into decisions.
- **D)** Correct: it gives evidence and an actionable suggestion.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The raw data was inspected, exact duplicates removed, city labels normalized and a per-item feature created. A stratified holdout was separated before fitting imputation and scaling. A peer can use the log below to challenge those choices.

### <font color='green'>Outcome</font>

| Decision | Recorded choice | Limitation |
|:--|:--|:--|
| Duplicate | Remove exact copies | Conflicting IDs need investigation |
| Missing values | Training median or most frequent city | Imputation introduces assumptions |
| Feature | Basket per item | Available only if inputs are available at prediction time |
| Split | 75% training, 25% test, stratified, seed 17 | Random split assumes independent orders |
| Scaling and encoding | Fit on training only; ignore unseen cities | Retained outlier can affect scaling |
| Handoff | Matrices, labels, fitted transformer and this log | Peer review and validation still needed |

> <font color='green'>**Therefore,**</font> A defensible handoff preserves a holdout, documents assumptions and gives a peer enough evidence to challenge them.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the test set must not determine the imputation median.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Full workflow | Inspect, clean, engineer, split and scale with training-only fitting. |
| Defend decisions | Investigate rather than automatically discard unusual values. |
| Model-ready data and log | Keep features, labels, fitted transformer and preparation decisions together. |
| Peer review | Give evidence, a concern and an actionable improvement. |
| **Practical value** | Another analyst can reproduce and challenge the preparation. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
