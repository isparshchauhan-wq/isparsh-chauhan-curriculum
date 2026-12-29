# <font color='#1d4ed8'>Lecture Script: Simple Linear Regression</font>

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Linear Regression | Explain how a line models the relationship between one feature and a target | 25 |
| 2 | Slope | Fit a simple linear regression with scikit-learn | 30 |
| 3 | Intercept | Interpret slope and intercept in business terms | 25 |
| 4 | Prediction | Predict on new data and inspect the errors | 25 |
| — | Closing: Outcome & Summary | | 15 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend more time fitting and examining errors; leave time for learners to explain the units.

## <font color='blue'>Scenario</font>

A Rapido-style ride app needs a fare estimate before booking. Its analyst has distances and fares for past rides and must explain the estimate to a customer.

> <font color="red">**🎯 Instructor Note**</font> Rapido is only the setting; the 120 rides in `data/trips.csv` are invented for teaching. Do not attribute these numbers to the company.

## <font color='blue'>Problem Statement</font>

A customer sees a guessed fare and later pays a different amount. The analyst wants a clearer estimate for a 12 km ride.

> <font color='purple'>**How can past ride distances and fares help us estimate a fare and explain its uncertainty?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Will every ride at the same distance have the same actual fare?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas, scatter plot | inspect distance and fare |
| 2 | scikit-learn | fit a line |
| 3 | slope and intercept | explain the line |
| 4 | prediction and error | estimate and compare |

## <font color='blue'>How: Walking Through the Fare Estimate</font>

```mermaid
flowchart LR
 A["Topic 1: Linear Regression"] --> B["Topic 2: Slope"]
 B --> C["Topic 3: Intercept"]
 C --> D["Topic 4: Prediction"]
 D --> E["Closing: Fare estimate"]
```

## <font color='blue'>Topic 1: Linear Regression</font> `25 min`

> <font color='purple'>**How can one distance relate to a fare?**</font>

### <font color='green'>Example: Inspect the rides</font>

The line is $\boxed{\hat y=b_0+b_1x}$, where $x$ is distance, $\hat y$ is predicted fare, $b_0$ is intercept, and $b_1$ is slope.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to predict the result before showing the output.

```python
import pandas as pd
df = pd.read_csv('data/trips.csv')
print(len(df), df['distance_km'].min(), df['distance_km'].max())
```

**Output**

```
120 1 20
```

#### <font color='#c2410c'>Code Explanation</font>

- The code loads the CSV and reports row count and observed distance range.

Distance is the feature, fare the target. A line gives a predicted fare for each distance, not a guarantee for an individual ride. The scatter shows repeated distances with different fares.

> <font color='green'>**Result**</font> The data contains a range of rides.

<p align="center"><img src="images/01.png" alt="Scatter of distances and fares" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

> <font color='purple'>**Could a fare floor or surge make the line miss an observation?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

A straight line may miss a fare floor or a surge; inspect points rather than treating the line as a guarantee.

### <font color='green'>Extending it: Read a point and a line</font>

> <font color='purple'>**If two 10 km rides have different fares, what does one line predict for them?**</font>

Give learners 30 seconds to respond in chat. Ask them to identify the feature and target first, then compare the two points with the line.

#### <font color='#c2410c'>Logic Explanation</font>

Both rides have the same input, so this model gives both the same prediction. The actual fares can differ, so the vertical distances from the points to the line can differ. The line summarises a pattern; it does not reproduce every ride.

> <font color='green'>**Result**</font> A single feature cannot explain every fare difference.

### <font color='purple'>Quiz 1</font>

**Question:** What is the feature in this example?

**Options:**
- A) Distance
- B) Fare
- C) Error
- D) Intercept

**Correct Answer:** A

**Explanation:**
- **A)** Distance: correct.
- **B)** Fare is the target being predicted.
- **C)** Error compares actual fare with a prediction.
- **D)** Intercept is a fitted coefficient.

## <font color='blue'>Topic 2: Slope</font> `30 min`

> <font color='purple'>**How can we choose a line for these observations?**</font>

### <font color='green'>Example: Fit the line</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to predict the result before showing the output.

```python
from sklearn.linear_model import LinearRegression
X, y = df[['distance_km']], df['fare_inr']
model = LinearRegression().fit(X, y)
print('slope:', round(model.coef_[0], 2))
print('intercept:', round(model.intercept_, 2))
```

**Output**

```
slope: 11.52
intercept: 46.6
```

#### <font color='#c2410c'>Code Explanation</font>

- The code fits the model and prints its coefficients.

The fit chooses slope and intercept to minimise the sum of squared training residuals. X is a two-dimensional table and y is the target. A large unusual fare can pull the fit.

> <font color='green'>**Result**</font> The fitted coefficients define one line.

<p align="center"><img src="images/02.png" alt="Fitted line with ride observations" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

> <font color='purple'>**Would a different training sample necessarily give the same slope?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

A different training sample can produce a different slope; the fit is descriptive, not proof that distance causes the fare.

### <font color='green'>Extending it: Compare candidate lines</font>

> <font color='purple'>**For actual fares of ₹100 and ₹140, which candidate predictions fit better: ₹90 and ₹150, or ₹80 and ₹160?**</font>

Give learners 30 seconds to respond in chat. First subtract each prediction from its actual fare; then square and add the two errors.

#### <font color='#c2410c'>Logic Explanation</font>

The first line has errors $10$ and $-10$ rupees, giving $10^2+(-10)^2=200$ squared rupees. The second has errors $20$ and $-20$, giving $20^2+(-20)^2=800$ squared rupees. The first fits these two observations better by this criterion. These invented numbers illustrate the fitting rule; they do not replace the 120-ride fit.

> <font color='green'>**Result**</font> Squaring prevents positive and negative errors from cancelling and gives larger misses more weight.

### <font color='green'>Extending it: Trace the fit inputs</font>

> <font color='purple'>**Why use double brackets for distance, and what does fit return?**</font>

Give learners 30 seconds to respond in chat. Ask learners to trace the 120 rows from the CSV into the feature table and target before reading the answer.

#### <font color='#c2410c'>Logic Explanation</font>

`df[['distance_km']]` keeps a table with 120 rows and one feature column; `df['fare_inr']` supplies 120 corresponding target values. Each row must describe the same ride in both. `fit` estimates both coefficients from these paired observations and returns the fitted estimator stored as `model`. A one-dimensional feature series does not have the two-dimensional shape expected by `fit`.

> <font color='green'>**Result**</font> Each observed fare is paired with its distance before the two coefficients are fitted together.

### <font color='purple'>Quiz 2</font>

**Question:** What does ordinary least squares minimise?

**Options:**
- A) Absolute distances
- B) Sum of squared training errors
- C) Number of rides
- D) Intercept alone

**Correct Answer:** B

**Explanation:**
- **A)** Absolute input distances are not the objective.
- **B)** Sum of squared training errors: correct.
- **C)** Number of rides is the sample size, not the objective.
- **D)** Slope and intercept are chosen together to reduce squared errors.

## <font color='blue'>Topic 3: Intercept</font> `25 min`

> <font color='purple'>**What do the fitted numbers mean to the business?**</font>

### <font color='green'>Example: Read the coefficients</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to predict the result before showing the output.

```python
print('change for 2 km:', round(2 * model.coef_[0], 2))
```

**Output**

```
change for 2 km: 23.05
```

#### <font color='#c2410c'>Code Explanation</font>

- The code multiplies the fitted slope by two.

The slope is the estimated change in rupees for one extra kilometre. The intercept is the predicted fare at zero kilometres, not necessarily a real charge; zero is outside the observed range.

> <font color='green'>**Result**</font> Coefficients describe a change and a zero-distance prediction.

<p align="center"><img src="images/03.png" alt="Fitted line showing intercept and slope" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

> <font color='purple'>**What happens to the prediction when distance rises by two kilometres?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

For two extra kilometres, multiply the fitted slope by two. Interpret this change only where the straight-line approximation is plausible.

### <font color='green'>Extending it: Separate intercept from a charge</font>

> <font color='purple'>**Can the fitted ₹46.60 intercept be advertised as the actual base fare?**</font>

Give learners 30 seconds to respond in chat. Ask learners to locate zero on the distance axis and compare it with the observed range.

#### <font color='#c2410c'>Logic Explanation</font>

No. The intercept is the line's predicted value at $x=0$, while the observed distances start at $1$ km. The fitted line alone cannot establish a real base charge. At $10$ and $12$ km, the fitted predictions differ by approximately ₹23.05; use the full coefficient for calculations, then round the answer.

> <font color='green'>**Result**</font> The intercept is a model value, and the slope gives a change between predictions.

### <font color='purple'>Quiz 3</font>

**Question:** What does the slope measure?

**Options:**
- A) Fare at zero distance
- B) Number of rides
- C) Predicted fare change per kilometre
- D) Actual fare for every ride

**Correct Answer:** C

**Explanation:**
- **A)** Fare at zero distance is the intercept.
- **B)** Number of rides is the sample size, not the objective.
- **C)** Predicted fare change per kilometre: correct.
- **D)** Individual actual fares may differ from predictions.

## <font color='blue'>Topic 4: Prediction</font> `25 min`

> <font color='purple'>**How can we use that line and inspect a miss?**</font>

### <font color='green'>Example: Estimate a new ride</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to predict the result before showing the output.

```python
new = pd.DataFrame({'distance_km': [12]})
estimate = model.predict(new)[0]
print('estimate:', round(estimate, 2))
print('error if actual is 200:', round(200 - estimate, 2))
```

**Output**

```
estimate: 184.89
error if actual is 200: 15.11
```

#### <font color='#c2410c'>Code Explanation</font>

- The code predicts the new fare and subtracts it from an illustrative actual fare.

Prediction uses the fitted line. The error here is actual minus predicted; a positive value means the actual fare was higher. It is an illustrative new observation, not a measured test-set score.

> <font color='green'>**Result**</font> The estimate and the miss are separate quantities.

<p align="center"><img src="images/04.png" alt="Residuals against distance" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

> <font color='purple'>**How reliable might a prediction at 30 km be?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

A prediction outside the observed 1–20 km range is extrapolation and may be unreliable. Evaluate future errors on held-out rides before using the estimate operationally.

### <font color='green'>Extending it: Compare error signs</font>

> <font color='purple'>**If the 12 km actual fare were ₹170 instead, what would the error mean?**</font>

Give learners 30 seconds to respond in chat. Ask learners to write actual minus prediction before calculating.

#### <font color='#c2410c'>Logic Explanation</font>

Using the displayed estimate, $170-184.89=-14.89$ rupees. The negative sign means the prediction was higher than this illustrative actual fare. For the ₹200 example the positive error means the prediction was too low. These examples show individual misses, not the model's overall accuracy.

> <font color='green'>**Result**</font> Error sign indicates the direction of a miss under the chosen subtraction convention.

### <font color='purple'>Quiz 4</font>

**Question:** If actual exceeds predicted, what is actual minus predicted?

**Options:**
- A) Always zero
- B) Negative
- C) A percentage
- D) Positive

**Correct Answer:** D

**Explanation:**
- **A)** A positive difference is not zero.
- **B)** Actual exceeds predicted, so the difference is positive.
- **C)** The difference is in rupees, not a percentage.
- **D)** Positive: correct.

## <font color='blue'>Closing: Outcome & Summary</font> `15 min`

Distance is the feature and fare is the target. The least-squares fit provides a line; the slope explains the change per kilometre and the intercept is the line's zero-distance value. For 12 km the result above is an estimate; an actual fare of 200 INR gives the displayed error.

### <font color='green'>Outcome</font>

| Measure | Estimate | Illustrative actual |
|:--|:--|:--|
| 12 km fare | 184.89 INR | 200 INR |
| Actual minus estimate | — | 15.11 INR |

> <font color='green'>**Therefore,**</font> Use the fitted estimate as a transparent starting point, while checking errors and allowing for factors distance alone misses.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, rides at the same distance need not have the same actual fare.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Line relationship | One feature maps to a numerical prediction. |
| Fit | `LinearRegression().fit(X, y)` fits the line. |
| Slope and intercept | Read change per km and the value at zero. |
| Prediction and errors | Predict on new data and compare actual minus predicted. |
| **Practical value** | Explain an estimate and its limitations. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.
