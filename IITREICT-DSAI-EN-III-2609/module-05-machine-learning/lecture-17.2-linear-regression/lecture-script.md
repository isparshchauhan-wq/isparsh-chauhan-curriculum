# <font color='#1d4ed8'>Lecture Script: Linear Regression</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Model a relationship | Explain how a line models the relationship between features and a target | 22 |
| 2 | Fit models | Fit simple and multiple linear regression with scikit-learn | 30 |
| 3 | Interpret coefficients | Interpret coefficients and intercepts in business terms | 25 |
| 4 | Predict and inspect errors | Predict on new data and inspect the errors | 33 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend more time fitting and checking predictions; keep the line intuition concise.

## <font color='blue'>Scenario</font>

A MakeMyTrip-style travel service wants to show a cab fare estimate before a ride. A planner has distance, expected traffic delay, and past fares.

> <font color="red">**🎯 Instructor Note**</font> All values are invented for teaching; this is not a claim about the company. The file is `data/rides.csv`.

## <font color='blue'>Problem Statement</font>

A planner quotes the same fare for every trip. A longer journey costs more than expected, leaving a customer surprised.

> <font color='purple'>**How can the planner estimate a fare and understand how far an estimate may be from an actual fare?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does a prediction guarantee the actual fare?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Features, target | Describe a line through observations |
| 2 | scikit-learn | Fit a line with one or two features |
| 3 | Coefficients | Explain units and intercept |
| 4 | Predict and error | Estimate and compare with actual fares |

## <font color='blue'>How: Walking Through fare estimates</font>

```mermaid
flowchart LR
 A["Topic 1: relationship"] --> B["Topic 2: fitting"]
 B --> C["Topic 3: coefficients"]
 C --> D["Topic 4: predictions and errors"]
 D --> E["Closing: decision"]
```

## <font color='blue'>Topic 1: Linear Regression</font> `22 min`

> <font color='purple'>**How could distance help estimate the fare?**</font>

### <font color='green'>Example: A line for fares</font>

A feature is an input such as distance; the target is the fare we want to estimate. A line gives a predicted fare for each distance:

$$\boxed{\hat y = b_0 + b_1 x}$$

Here $x$ is distance in kilometres, $\hat y$ is predicted fare in rupees, $b_0$ is the intercept, and $b_1$ is the change in predicted fare per kilometre. Actual rides may lie above or below the line.

> <font color="red">**🎯 Instructor Note**</font> Expect 96 training and 24 held-out rides. Split before fitting so the held-out rides are not used to choose coefficients.

**Predict before running: What will happen?**

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
df = pd.read_csv('data/rides.csv')
train, test = train_test_split(df, test_size=0.2, random_state=42)
print(len(train), len(test))
```

**Output**

```text
96 24
```

#### <font color='#c2410c'>Code Explanation</font>

- Imports load the tools; the CSV is split reproducibly into training and held-out rides.
- The final line reports the two counts.

### <font color='green'>Extending it: Same distance, different fares</font>

A line assigns the same prediction to the same distance. Traffic and other unmeasured factors can make actual fares differ. Squared errors make large misses influential; an outlier can pull the fitted line.

#### <font color='#c2410c'>Logic Explanation</font>

The model summarizes a pattern, not a guarantee or proof that distance causes every fare change.

### <font color='purple'>Quiz 1</font>

**Question:** What is the target?

**Options:**
- A) Fare in rupees
- B) Distance in kilometres
- C) Traffic delay
- D) The fitted slope

**Correct Answer:** A

**Explanation:**
- **A)** Fare is the quantity predicted.
- **B)** Distance is an input.
- **C)** Traffic is an input.
- **D)** The slope is a model parameter.

## <font color='blue'>Topic 2: Fit simple and multiple regression</font> `30 min`

> <font color='purple'>**How can we choose a line from the training rides?**</font>

### <font color='green'>Example: Fit the distance line</font>

Ordinary least squares chooses coefficients that minimize the sum of squared training errors. The fitted line is shown with the training data.

**Predict before running: What will happen?**

```python
simple = LinearRegression().fit(train[['distance_km']], train['fare_rs'])
print(f'intercept={simple.intercept_:.2f}, slope={simple.coef_[0]:.2f}')
```

**Output**

```text
intercept=41.39, slope=12.34
```

#### <font color='#c2410c'>Code Explanation</font>

- `fit` learns the intercept and slope using training rides only.
- The print line rounds the learned values to two decimals.
<p align="center"><img src="images/01_line.png" alt="Training fares against distance with fitted line" width="900"></p>

> <font color='green'>**Result**</font> The learned line summarizes the training relationship; it does not pass through every ride.

### <font color='green'>Extending it: Add traffic</font>

Use both distance and traffic as columns in the feature table. The model still predicts a numeric fare, but its surface depends on two inputs.

**Predict before running: What will happen?**

```python
multiple = LinearRegression().fit(train[['distance_km', 'traffic_min']], train['fare_rs'])
print(f'intercept={multiple.intercept_:.2f}')
print(f'distance={multiple.coef_[0]:.2f}, traffic={multiple.coef_[1]:.2f}')
```

**Output**

```text
intercept=28.34
distance=12.10, traffic=3.12
```

#### <font color='#c2410c'>Code Explanation</font>

- The model fits the two named feature columns against fare.
- The print lines report the intercept and coefficients in column order.
<p align="center"><img src="images/02_predictions.png" alt="Held-out actual fares and multiple model predictions by distance" width="900"></p>

> <font color='green'>**Result**</font> The second model estimates a contribution for each feature while holding the other fixed.

### <font color='green'>Extending it: Avoid leakage</font>

Do not fit on the held-out rides and then call their errors independent evidence. Use the same feature names and units when predicting.

#### <font color='#c2410c'>Logic Explanation</font>

A separate held-out set gives a more honest illustration of performance on unseen rides.

### <font color='purple'>Quiz 2</font>

**Question:** Which data determines the fitted coefficients?

**Options:**
- A) The held-out targets only
- B) The training features and targets
- C) All rides including the held-out set
- D) The new ride target

**Correct Answer:** B

**Explanation:**
- **A)** Held-out targets are not used to fit.
- **B)** Fit uses training inputs and targets.
- **C)** That leaks held-out data.
- **D)** The new target is unknown.

## <font color='blue'>Topic 3: Coefficients</font> `25 min`

> <font color='purple'>**What do the fitted values mean for a planner?**</font>

### <font color='green'>Example: Read a coefficient</font>

In the multiple model, the distance coefficient is the estimated rupee change for one extra kilometre at the same traffic delay. The traffic coefficient is the estimated rupee change for one extra minute at the same distance. Both describe associations in the fitted model, not causal effects.

<p align="center"><img src="images/03_coefficients.png" alt="Fitted distance and traffic coefficients with units" width="900"></p>

### <font color='green'>Extending it: The intercept</font>

The intercept is the predicted fare when both distance and traffic are zero. That combination might be outside the useful operating range, so it need not be a realistic fare. The displayed coefficients are rounded; use the fitted model for calculations.

#### <font color='#c2410c'>Logic Explanation</font>

Holding the other input fixed makes a coefficient a comparison between two model predictions, rather than a promise about a real intervention.

### <font color='purple'>Quiz 3</font>

**Question:** What does the traffic coefficient describe?

**Options:**
- A) The actual fare for every ride
- B) The fare at zero distance only
- C) The predicted fare change per additional traffic minute at fixed distance
- D) Proof traffic causes the change

**Correct Answer:** C

**Explanation:**
- **A)** Rides can differ from predictions.
- **B)** That is not the traffic coefficient.
- **C)** It is a conditional change in the model.
- **D)** Association does not establish causation.

## <font color='blue'>Topic 4: Prediction and errors</font> `33 min`

> <font color='purple'>**How can the fitted model help quote a new ride?**</font>

### <font color='green'>Example: Predict a new fare</font>

The new ride has $10$ km and $5$ minutes of traffic. These values are within the observed feature ranges; predictions outside the training range are less reliable.

**Predict before running: What will happen?**

```python
new = pd.DataFrame({'distance_km': [10], 'traffic_min': [5]})
print(f'Predicted fare: ₹{multiple.predict(new)[0]:.2f}')
```

**Output**

```text
Predicted fare: ₹164.93
```

#### <font color='#c2410c'>Code Explanation</font>

- A one-row table supplies features in the same units and names.
- `predict` returns the model estimate, displayed to two decimals.

> <font color='green'>**Result**</font> This is an estimate, not the fare guaranteed to occur.

### <font color='green'>Extending it: Inspect a held-out error</font>

Define error as actual minus predicted. A positive error means the model underestimated the actual fare. Check errors on rides that were not used for fitting.

**Predict before running: What will happen?**

```python
errors = test['fare_rs'].to_numpy() - multiple.predict(test[['distance_km', 'traffic_min']])
print(f'First actual={test.iloc[0]["fare_rs"]:.2f}, predicted={test.iloc[0]["fare_rs"]-errors[0]:.2f}, error={errors[0]:.2f}')
```

**Output**

```text
First actual=87.28, predicted=65.03, error=22.25
```

#### <font color='#c2410c'>Code Explanation</font>

- Compute each held-out actual fare minus its prediction.
- Show the first actual, prediction, and signed error to two decimals.
<p align="center"><img src="images/04_errors.png" alt="Actual minus predicted fares for held-out rides" width="900"></p>

> <font color='green'>**Result**</font> Errors vary across rides, so one estimate should not be presented as a guarantee.

### <font color='green'>Extending it: Large misses</font>

A large absolute error deserves inspection: check whether an unusual ride, incorrect input, or a missing relevant feature could explain it. Do not infer its cause from the error alone.

#### <font color='#c2410c'>Logic Explanation</font>

A signed error gives direction; its magnitude shows how far the estimate missed.

### <font color='purple'>Quiz 4</font>

**Question:** An actual fare is ₹160 and the prediction is ₹150. What is actual minus predicted?

**Options:**
- A) −₹10
- B) ₹150
- C) ₹310
- D) ₹10

**Correct Answer:** D

**Explanation:**
- **A)** The sign is reversed.
- **B)** This is the prediction.
- **C)** This adds the amounts.
- **D)** ₹160 − ₹150 = ₹10, an underestimate.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The planner uses a fitted line to estimate a fare from inputs, interprets coefficients in rupees per unit, and compares predictions with held-out actual fares. Traffic adds a second input; neither model guarantees a fare.

### <font color='green'>Outcome</font>

| | Same fare for every ride | Fitted estimate |
|:--|:--|:--|
| Inputs used | None | Distance and traffic |
| Individual error | Possible | Still possible |

> <font color='green'>**Therefore,**</font> Use an estimate based on available features and communicate that actual fares can differ; investigate large misses before relying on the model.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, a prediction does not guarantee the actual fare.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Model a relationship | A line maps inputs to a numeric estimate. |
| Fit models | Fit one or multiple features on training data. |
| Interpret coefficients | Explain each change in target units while holding other inputs fixed. |
| Predict and inspect errors | Compare held-out actuals with predictions and inspect signed errors. |
| **Practical value** | Set expectations using an estimate and its limitations. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
