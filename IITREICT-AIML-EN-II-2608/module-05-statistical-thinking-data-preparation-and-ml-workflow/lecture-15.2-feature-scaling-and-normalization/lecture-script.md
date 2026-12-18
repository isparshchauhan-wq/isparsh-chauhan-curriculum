# <font color='#1d4ed8'>Lecture Script: Feature Scaling and Normalization</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Feature Scaling | Explain why differing feature scales distort many ML algorithms | 25 |
| 2 | Standardization | Apply standardization and min-max normalization with scikit-learn | 30 |
| 3 | Normalization | Decide when scaling is required and when it is unnecessary | 30 |
| 4 | Data Leakage | Avoid data leakage by fitting scalers on training data only | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend most time on applying both transforms and choosing when they help.

## <font color='blue'>Scenario</font>

In a BigBasket-style shopping app, a mentor compares orders by distance and basket value. The team wants similar orders to be close when both fields matter.

> <font color="red">**🎯 Instructor Note**</font> The data is invented for teaching; it does not describe the company. The CSV is in `data/orders.csv`.

## <font color='blue'>Problem Statement</font>

A comparison gives most attention to basket value simply because its numbers are larger. A customer may be grouped with an order that is far away.

> <font color='purple'>**How can we compare the features fairly without letting information from evaluation orders influence preparation?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should the evaluation orders decide the scale?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Euclidean distance | Compare differences in two units |
| 2 | StandardScaler | Center and scale each column |
| 3 | MinMaxScaler | Map training extrema to zero and one |
| 4 | Train/test split | Learn transforms only from training orders |

## <font color='blue'>How: Walking Through the orders</font>

```mermaid
flowchart LR
 A["Topic 1: Feature Scaling"] --> B["Topic 2: Standardization"]
 B --> C["Topic 3: Normalization"]
 C --> D["Topic 4: Data Leakage"]
 D --> E["Closing: Decision"]
```

## <font color='blue'>Topic 1: Feature Scaling</font> `25 min`

> <font color='purple'>**Why might one unit dominate an order comparison?**</font>

### <font color='green'>Example: Comparing two differences</font>

For one pair, suppose distance differs by $2$ km and basket value by $100$ rupees. Euclidean distance is $\sqrt{2^2+100^2}=\sqrt{10004}$. The squared basket difference contributes $10000$ of $10004$ units in the calculation. These units have different meanings; numerical magnitude alone is not importance.

#### <font color='#c2410c'>Logic Explanation</font>

Distance-based methods such as nearest neighbours and clustering can be sensitive to feature units. Gradient-based optimization and regularization can also be affected by scale. Scaling is a modelling choice; it does not establish business importance.

> <font color='green'>**Result**</font> A larger numeric range can dominate the distance.

<p align="center"><img src="images/01_raw.png" alt="Squared raw differences for distance and basket value" width="900"></p>


### <font color='green'>Extending it: Change the units</font>

Expressing $2$ km as $2000$ metres changes its numerical contribution to $2000^2$, without changing the physical distance. Ask learners what this implies for a distance-based model. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 1</font>

**Question:** Why can raw Euclidean distance be misleading here?

**Options:**
- A) A large numeric range can dominate the distance.
- B) All features must have the same physical units.
- C) Distance always ignores basket value.
- D) A larger unit proves greater business importance.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: squared differences depend on scale.
- **B)** Different units are possible, but must be considered.
- **C)** Both columns contribute.
- **D)** Units do not establish importance.

## <font color='blue'>Topic 2: Standardization</font> `30 min`

> <font color='purple'>**How can we express each feature relative to its training distribution?**</font>

### <font color='green'>Example: Standardize training orders</font>

For a training feature with mean $\mu$ and population standard deviation $\sigma$, the transform is $\boxed{z=(x-\mu)/\sigma}$. `StandardScaler` uses training statistics; a constant training column is left with a scale factor of one. Standardization is sensitive to outliers and does not force values into $[0,1]$.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The transformed training means should be approximately zero and population standard deviations approximately one for nonconstant columns.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler
orders = pd.read_csv("data/orders.csv")
train, test = train_test_split(orders, test_size=0.2, random_state=42)
standard = StandardScaler().fit(train)
z_train = standard.transform(train)
print(z_train.mean(axis=0).round(3))
print(z_train.std(axis=0).round(3))
```

**Output**

```
[-0. -0.]
[1. 1.]
```

#### <font color='#c2410c'>Code Explanation</font>

- Imports load the data and scaling tools.
- The split separates evaluation rows before fitting.
- The scaler learns training statistics, transforms training rows and prints column summaries.

> <font color='green'>**Result**</font> The transformation uses one mean and scale per feature.

<p align="center"><img src="images/02_standard.png" alt="Distribution of the standardized training features" width="900"></p>


### <font color='green'>Extending it: Interpret a score</font>

A score of $z=2$ means a value is two training standard deviations above the training mean; it is not a probability. A score of $-1$ is one standard deviation below it.

### <font color='purple'>Quiz 2</font>

**Question:** What does a standardized value of $-1$ mean?

**Options:**
- A) The original value is always negative.
- B) It is one training standard deviation below the training mean.
- C) It is a probability of minus one.
- D) It is the smallest possible value.

**Correct Answer:** B

**Explanation:**
- **A)** The original value may be positive.
- **B)** Correct, when the training feature is nonconstant.
- **C)** A standardized score is not a probability.
- **D)** Standardized values are not bounded at minus one.

## <font color='blue'>Topic 3: Normalization</font> `30 min`

> <font color='purple'>**What if a fixed training range is easier to interpret?**</font>

### <font color='green'>Example: Min-max scaling</font>

For a nonconstant training feature, $\boxed{x'=(x-x_{\min})/(x_{\max}-x_{\min})}$. The training minimum maps to $0$ and maximum to $1$. New values beyond those extrema may fall outside $[0,1]$; the default does not clip them. Outliers can compress the remaining observations.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Both nonconstant training columns should span zero to one.

```python
minmax = MinMaxScaler().fit(train)
m_train = minmax.transform(train)
print(m_train.min(axis=0).round(3))
print(m_train.max(axis=0).round(3))
```

**Output**

```
[0. 0.]
[1. 1.]
```

#### <font color='#c2410c'>Code Explanation</font>

- Fit the scaler on training data, transform it, and print its extrema.



<p align="center"><img src="images/03_minmax.png" alt="Distribution of min-max scaled training features" width="900"></p>

### <font color='green'>Extending it: Choose a method</font>

Nearest neighbours and regularized linear models often benefit from scaling. An ordinary decision tree generally does not require it: a positive affine transformation preserves the ordering used for split thresholds. Use domain knowledge and validation to choose a transform; scaling does not automatically improve every model. Do not confuse per-feature min-max scaling with per-row unit-norm normalization.

### <font color='purple'>Quiz 3</font>

**Question:** Which statement about min-max scaling is correct?

**Options:**
- A) Every future value must lie within $[0,1]$.
- B) It removes all outliers.
- C) Training extrema map to zero and one for a nonconstant feature.
- D) It is always needed for decision trees.

**Correct Answer:** C

**Explanation:**
- **A)** New values can exceed training extrema.
- **B)** Outliers still influence the range.
- **C)** Correct, for the default range.
- **D)** Trees generally do not need it.

## <font color='blue'>Topic 4: Data Leakage</font> `25 min`

> <font color='purple'>**Which orders are allowed to determine the scaling parameters?**</font>

### <font color='green'>Example: Transform held-out orders</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The scaler retains its training means; held-out values need not have mean zero.

```python
z_test = standard.transform(test)
print(standard.mean_.round(2))
print(z_test.mean(axis=0).round(2))
```

**Output**

```
[   9.49 1094.78]
[ 0.41 -0.1 ]
```

#### <font color='#c2410c'>Code Explanation</font>

- Transform the held-out rows using the already fitted scaler.
- Print learned training means and held-out transformed means.

> <font color='green'>**Result**</font> Evaluation rows do not contribute to the fitted parameters.

<p align="center"><img src="images/04_means.png" alt="Training and held-out mean basket values" width="900"></p>


### <font color='green'>Extending it: Cross-validation</font>

Fit preprocessing anew on each training fold, then transform its validation fold. A scikit-learn pipeline can keep the scaler and estimator together so each fold learns its own parameters. After model selection, fit on the available training data and evaluate once on held-out test data.

### <font color='purple'>Quiz 4</font>

**Question:** How should the scaler be used for held-out data?

**Options:**
- A) Fit separately on the held-out data.
- B) Fit on all rows before splitting.
- C) Fit on held-out rows and transform training rows.
- D) Fit on training rows and transform both sets with that fit.

**Correct Answer:** D

**Explanation:**
- **A)** This uses evaluation information to set its scale.
- **B)** This leaks held-out information into preparation.
- **C)** This reverses the intended boundary.
- **D)** Correct: the held-out set stays outside fitting.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Compare distances in meaningful units, choose an appropriate scaler when the model needs it, and learn scaling parameters from training data alone.

### <font color='green'>Outcome</font>

| Choice | Training data | Held-out data |
|:--|:--|:--|
| Fit scaler | Yes | No |
| Transform | Yes | Yes, with training fit |

> <font color='green'>**Therefore,**</font> Scaling can make distance comparisons less dominated by units, while a training-only fit protects the evaluation; its usefulness depends on the model and problem.

> <font color="red">**🎯 Instructor Note**</font> Reveal the opening poll: evaluation orders should not determine the scale.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Differing feature scales | Large numerical differences can dominate distances. |
| Standardization and min-max normalization | Fit the appropriate scaler and transform. |
| When scaling is needed | Distance and regularization are sensitive; trees generally are not. |
| Avoid leakage | Fit on training data only, including within each fold. |
| **Practical value** | Compare orders without allowing units or held-out information to decide the result accidentally. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
