# <font color='#1d4ed8'>Lecture Script: Machine Learning with Scikit-Learn and Visualization</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Identify features and split | Machine Learning with Scikit-Learn: Estimator API workflow, train/test splitting, preprocessing (StandardScaler, OneHotEncoder), building pipelines, and training models (Linear/Logistic Regression) | 18 |
| 2 | Preprocess without leakage | Continued: estimator workflow | 22 |
| 3 | Fit and evaluate two models | Continued: estimator workflow | 23 |
| 4 | Interpret plots | Data Visualization using Matplotlib (Figure/Axes model) and Seaborn | 20 |
| — | Closing: Outcome & Summary | | 7 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on fitting preprocessing only on training data and interpreting held-out scores.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping team wants to estimate delivery time and flag long deliveries. A mistaken promise leaves a customer waiting.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; all data is invented for teaching. Run from this document's directory; the CSV and charts are local.

## <font color='blue'>Problem Statement</font>

A team promises every order the same delivery time even though distance and delivery mode differ.

> <font color='purple'>**How can we estimate time and identify long deliveries while checking results fairly?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: should the test rows influence preprocessing? Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas, train_test_split | Separate features and targets before evaluation |
| 2 | StandardScaler, OneHotEncoder, ColumnTransformer, Pipeline | Learn transformations from training rows |
| 3 | LinearRegression, LogisticRegression, metrics | Predict time and long-delivery class |
| 4 | Matplotlib Figure/Axes, Seaborn | Inspect data and held-out results |

## <font color='blue'>How: Walking Through delivery estimates</font>

```mermaid
flowchart LR
 A[Features and split] --> B[Training-only preprocessing]
 B --> C[Fit and test models]
 C --> D[Visual interpretation]
 D --> E[Decision]
```

## <font color='blue'>Topic 1: Features, targets and split</font> `18 min`

> <font color='purple'>**Which information can we use to predict a delivery?**</font>

### <font color='green'>Example: Create the teaching data</font>

Distance and mode are known at prediction time; minutes and long are outcomes. A feature is an input; a target is the value to predict. The file is generated with a fixed seed and saved locally.


**Predict before running: What will happen?**

```python
import numpy as np, pandas as pd
rng = np.random.default_rng(26)
n = 120
distance = rng.integers(1, 21, n)
mode = rng.choice(['standard', 'express'], n)
minutes = np.maximum(10, 10 + 2*distance + 5*(mode == 'standard') + rng.normal(0, 3, n)).round(1)
df = pd.DataFrame({'distance': distance, 'mode': mode, 'minutes': minutes})
df['long'] = (df['minutes'] > 35).astype(int)
df.to_csv('data/deliveries.csv', index=False)
print(df.shape, df['long'].value_counts().sort_index().to_dict())
```

**Output**

```text
(120, 4) {0: 54, 1: 66}
```

#### <font color='#c2410c'>Code Explanation</font>

- Create 120 reproducible rows; the floor is 10 minutes and distances repeat.
- Define long delivery as more than 35 minutes and save the data.

> <font color='green'>**Result**</font> The data contains 120 orders, including 66 long deliveries.

### <font color='green'>Extending it: Hold out rows</font>

The same indices must be used for both targets. The estimator API uses `fit` to learn from training data and `predict` to produce estimates for new rows.

**Predict before running: What will happen?**

```python
from sklearn.model_selection import train_test_split
X = df[['distance', 'mode']]
train, test = train_test_split(df.index, test_size=0.25, random_state=26, stratify=df['long'])
X_train, X_test = X.loc[train], X.loc[test]
print(len(train), len(test), set(train).isdisjoint(test))
```

**Output**

```text
90 30 True
```

#### <font color='#c2410c'>Code Explanation</font>

- Select two features, then split row indices with a fixed seed and class stratification.
- The test rows remain separate from fitting.

> <font color='green'>**Result**</font> The 90 training and 30 test rows do not overlap.

### <font color='purple'>Quiz 1</font>

**Question:** What belongs in the feature table before delivery?

**Options:**
- A) Distance and mode
- B) Actual delivery minutes
- C) The long-delivery label
- D) The test score

**Correct Answer:** A

**Explanation:**
- **A)** Both are available before delivery.
- **B)** This is the regression target.
- **C)** This is the classification target.
- **D)** A score is computed after predictions.

## <font color='blue'>Topic 2: Training-only preprocessing</font> `22 min`

> <font color='purple'>**How can we prepare numbers and categories without learning from test rows?**</font>

### <font color='green'>Example: Define transformations</font>

StandardScaler learns the training mean and standard deviation; OneHotEncoder creates category indicators. Unknown categories are ignored at prediction time. ColumnTransformer assigns each operation to its columns. An unfitted transformer has not learned statistics.

**Predict before running: What will happen?**

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression, LogisticRegression
def preprocessing():
    return ColumnTransformer([('num', StandardScaler(), ['distance']),
                              ('cat', OneHotEncoder(handle_unknown='ignore'), ['mode'])])
reg = Pipeline([('prep', preprocessing()), ('model', LinearRegression())])
clf = Pipeline([('prep', preprocessing()), ('model', LogisticRegression(max_iter=1000))])
print(list(reg.named_steps))
```

**Output**

```text
['prep', 'model']
```

#### <font color='#c2410c'>Code Explanation</font>

- Build separate transformers for numeric and categorical columns.
- Each pipeline fits its own preprocessing and model together.

> <font color='green'>**Result**</font> Each pipeline contains preprocessing followed by a model.

### <font color='green'>Extending it: Think about unseen categories</font>

#### <font color='#c2410c'>Logic Explanation</font>

An unseen mode receives zeros for the known mode indicators. This prevents an error but does not establish that the model predicts that new mode well. Fit each pipeline on training rows only; never fit preprocessing on the whole dataset before splitting.

> <font color='green'>**Result**</font> Test data cannot affect learned scaling or category vocabulary.

### <font color='purple'>Quiz 2</font>

**Question:** When does the scaler learn its mean?

**Options:**
- A) When the pipeline is constructed
- B) When the pipeline is fitted on training data
- C) When test labels are inspected
- D) When the chart is saved

**Correct Answer:** B

**Explanation:**
- **A)** Construction only configures it.
- **B)** Fit learns from the training rows.
- **C)** Test labels must not determine preprocessing.
- **D)** A chart does not fit the scaler.

## <font color='blue'>Topic 3: Fit models and evaluate</font> `23 min`

> <font color='purple'>**What can separate estimators tell us about time and the long-delivery flag?**</font>

### <font color='green'>Example: Predict minutes</font>

LinearRegression predicts a continuous value. Mean absolute error (MAE) is the average absolute difference between actual and predicted minutes; smaller is better on the same held-out data.

**Predict before running: What will happen?**

```python
from sklearn.metrics import mean_absolute_error, accuracy_score
reg.fit(X_train, df.loc[train, 'minutes'])
time_pred = reg.predict(X_test)
mae = mean_absolute_error(df.loc[test, 'minutes'], time_pred)
print(f'Held-out MAE: {mae:.2f} minutes')
```

**Output**

```text
Held-out MAE: 2.94 minutes
```

#### <font color='#c2410c'>Code Explanation</font>

- Fit the entire pipeline using training rows.
- Predict test rows and calculate error against their actual times.

> <font color='green'>**Result**</font> The held-out predictions differ from observed times by 2.94 minutes on average.

### <font color='green'>Extending it: Predict a class</font>

LogisticRegression estimates class probabilities; `predict` chooses the most probable class. Accuracy is the fraction of held-out labels predicted correctly. The two scores use different units and cannot directly rank the two tasks.

**Predict before running: What will happen?**

```python
clf.fit(X_train, df.loc[train, 'long'])
class_pred = clf.predict(X_test)
accuracy = accuracy_score(df.loc[test, 'long'], class_pred)
print(f'Held-out accuracy: {accuracy:.2f}')
```

**Output**

```text
Held-out accuracy: 0.93
```

#### <font color='#c2410c'>Code Explanation</font>

- Fit classification on the same training features and the binary target.
- Compare predicted and actual test labels.

> <font color='green'>**Result**</font> The classifier correctly labels 93% of the held-out rows when rounded to two decimals.

### <font color='purple'>Quiz 3</font>

**Question:** Which metric is in minutes?

**Options:**
- A) Classification accuracy
- B) Class label
- C) Mean absolute error of time
- D) One-hot category

**Correct Answer:** C

**Explanation:**
- **A)** Accuracy is a fraction.
- **B)** Labels are categories.
- **C)** Absolute time errors retain minutes.
- **D)** Indicators are unitless.

## <font color='blue'>Topic 4: Visualize data and predictions</font> `20 min`

> <font color='purple'>**Where do our estimates differ from observed delivery times?**</font>

### <font color='green'>Example: Matplotlib Figure and Axes</font>

A Figure is the whole canvas; an Axes is a plotting area within it. Each point shows a held-out actual time and prediction. A perfect prediction would lie on the diagonal.

**Predict before running: What will happen?**

```python
import matplotlib.pyplot as plt
import seaborn as sns
actual = df.loc[test, 'minutes']
fig, ax = plt.subplots()
ax.scatter(actual, time_pred, alpha=0.7)
ax.plot([10, 60], [10, 60], color='red')
ax.set(xlabel='Actual minutes', ylabel='Predicted minutes', title='Held-out time predictions')
fig.tight_layout(); fig.savefig('images/01_actual_predicted.png', dpi=200); plt.close(fig)
print('Saved images/01_actual_predicted.png')
```

**Output**

```text
Saved images/01_actual_predicted.png
```

#### <font color='#c2410c'>Code Explanation</font>

- Create a Figure and Axes, add points and a reference line.
- Label and save the figure at 200 dpi.

> <font color='green'>**Result**</font> The saved scatter plot compares held-out predictions with actual times.

<p align="center"><img src="images/01_actual_predicted.png" alt="Actual versus predicted held-out minutes with diagonal reference" width="900"></p>

### <font color='green'>Extending it: Inspect distributions and errors</font>

Seaborn draws onto an Axes too. The following views show the feature distribution, time by mode and held-out residuals. A residual here is actual minus prediction; patterns suggest where the model may be missing structure.

**Predict before running: What will happen?**

```python
fig, ax = plt.subplots()
sns.histplot(data=df, x='distance', bins=10, ax=ax)
ax.set(title='Distance distribution', xlabel='Distance', ylabel='Orders')
fig.tight_layout(); fig.savefig('images/02_distance.png', dpi=200); plt.close(fig)
print('Saved images/02_distance.png')
```

**Output**

```text
Saved images/02_distance.png
```

#### <font color='#c2410c'>Code Explanation</font>

- Plot the invented distance distribution and save the Figure.

> <font color='green'>**Result**</font> The histogram shows how the invented distances are distributed.

<p align="center"><img src="images/02_distance.png" alt="Distribution of invented order distances" width="900"></p>

**Predict before running: What will happen?**

```python
fig, ax = plt.subplots()
sns.boxplot(data=df, x='mode', y='minutes', ax=ax)
ax.set(title='Delivery time by mode', xlabel='Mode', ylabel='Minutes')
fig.tight_layout(); fig.savefig('images/03_mode.png', dpi=200); plt.close(fig)
print('Saved images/03_mode.png')
```

**Output**

```text
Saved images/03_mode.png
```

#### <font color='#c2410c'>Code Explanation</font>

- Compare distributions by mode; boxes summarize spread and points may show outliers.

> <font color='green'>**Result**</font> The box plot compares delivery-time distributions across the two modes.

<p align="center"><img src="images/03_mode.png" alt="Delivery time distributions by mode" width="900"></p>

**Predict before running: What will happen?**

```python
fig, ax = plt.subplots()
sns.scatterplot(x=time_pred, y=actual-time_pred, ax=ax)
ax.axhline(0, color='red'); ax.set(xlabel='Predicted minutes', ylabel='Actual minus predicted', title='Held-out residuals')
fig.tight_layout(); fig.savefig('images/04_residuals.png', dpi=200); plt.close(fig)
print('Saved images/04_residuals.png')
```

**Output**

```text
Saved images/04_residuals.png
```

#### <font color='#c2410c'>Code Explanation</font>

- Plot test residuals against predictions; the red line marks zero error.

> <font color='green'>**Result**</font> The residual plot shows the errors against predicted time.

<p align="center"><img src="images/04_residuals.png" alt="Held-out residuals versus predicted minutes" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which object is the plotting area?

**Options:**
- A) Estimator
- B) DataFrame
- C) Figure
- D) Axes

**Correct Answer:** D

**Explanation:**
- **A)** An estimator learns a model.
- **B)** A DataFrame stores tabular data.
- **C)** The Figure is the full canvas.
- **D)** The Axes holds the plotted elements.

## <font color='blue'>Closing: Outcome & Summary</font> `7 min`

The split keeps rows separate; the pipeline learns preprocessing from training only. Regression estimates minutes and classification identifies long deliveries. Use the plots to inspect variation and errors before trusting predictions.

### <font color='green'>Outcome</font>

| | Time estimate | Long-delivery flag |
|:--|:--|:--|
| Target | Continuous minutes | Binary label |
| Held-out measure | MAE in minutes | Accuracy fraction |

> <font color='green'>**Therefore,**</font> Use two models for the two decisions and evaluate each on untouched rows; these invented data do not establish real-world performance.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: test rows must not influence fitted preprocessing. A small split can give an unstable score; investigate errors and collect representative data before deployment.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Scikit-learn workflow | Split, fit preprocessing and estimator on training data, then evaluate held-out predictions. |
| Visualization | Figure and Axes organize Matplotlib plots; Seaborn adds statistical views. |
| **Practical value** | Check delivery estimates and their errors before making promises. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.

