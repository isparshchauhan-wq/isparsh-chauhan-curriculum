# <font color='#1d4ed8'>Lecture Script: Multiple Linear Regression</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Multiple Regression and Coefficients | Extend regression to many features and interpret coefficients | 30 |
| 2 | Multicollinearity | Recognise multicollinearity and why it muddies interpretation | 30 |
| 3 | Compare Simple and Multiple Regression | Compare simple and multiple regression on the same problem | 30 |
| 4 | Select Features with Judgement | Select features with judgement, not exhaustive search | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend time interpreting coefficients and correlated features; keep selection focused on a small reasoned shortlist.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping app must estimate a delivery charge before an order is dispatched. A mentor compares distance and parcel weight as possible inputs.

> <font color="red">**🎯 Instructor Note**</font> The data in `data/orders.csv` is invented for teaching; it makes no claim about the company. Run from this lecture directory.

## <font color='blue'>Problem Statement</font>

A planner uses distance alone to quote a charge, but heavy packages can cost more. An unreliable quote can mislead a customer.

> <font color='purple'>**How can the planner choose useful inputs and make a more informed charge estimate?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Will adding every available input always improve a model on new orders?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | LinearRegression | Fit a line with several inputs |
| 2 | Correlation | Inspect related inputs |
| 3 | Holdout errors | Compare predictions on the same orders |
| 4 | Domain judgement | Choose available, useful inputs |

## <font color='blue'>How: Walking Through the delivery quote</font>

```mermaid
flowchart LR
 A["Topic 1: Fit"] --> B["Topic 2: Correlation"] --> C["Topic 3: Compare"] --> D["Topic 4: Choose"] --> E["Closing: Decision"]
```

---

## <font color='blue'>Topic 1: Multiple Regression and Coefficients</font> `30 min`

> <font color='purple'>**A prediction can use more than one input. What does each fitted coefficient mean?**</font>

### <font color='green'>Example: Fit the charge model</font>

The model uses $\hat y=b_0+b_1x_1+b_2x_2$. A coefficient describes the fitted change in charge for a one-unit increase in that feature while the other is held fixed. This association is not a causal effect. The intercept is the prediction at zero for both inputs, which may be outside the observed range.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction before showing the observed output.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
df = pd.read_csv('data/orders.csv')
train, test = train_test_split(df, test_size=0.25, random_state=42)
model = LinearRegression().fit(train[['distance_km', 'weight_kg']], train['charge'])
print('intercept:', round(model.intercept_, 2))
print('coefficients:', model.coef_.round(2))
```

**Output**

```
intercept: 14.17
coefficients: [2.01 4.2 ]
```

#### <font color='#c2410c'>Code Explanation</font>

- The code loads the data, splits it and fits the multiple model.

> <font color='green'>**Result**</font> The fitted coefficients describe changes in the predicted charge with the other input fixed.

<p align="center"><img src="images/distance.png" alt="Distance against charge" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

If weight increases by $1$ kg at fixed distance, the fitted estimate changes by the weight coefficient in charge units. Predictions far beyond observed distances or weights are extrapolations and may be unreliable.

#### <font color='#c2410c'>Logic Explanation</font>

Discuss the change and its limits with learners. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 1</font>

**Question:** What does the weight coefficient describe?

**Options:**
- A) The change in fitted charge for one extra kg at fixed distance
- B) A causal effect proven by the model
- C) The change when both features necessarily increase
- D) The intercept

**Correct Answer:** A

**Explanation:**
- **A)** Correct: The change in fitted charge for one extra kg at fixed distance.
- **B)** Incorrect: A causal effect proven by the model does not follow from this lesson.
- **C)** Incorrect: The change when both features necessarily increase does not follow from this lesson.
- **D)** Incorrect: The intercept does not follow from this lesson.

---

## <font color='blue'>Topic 2: Multicollinearity</font> `30 min`

> <font color='purple'>**If inputs move together, how confidently can we separate their contributions?**</font>

### <font color='green'>Example: Inspect related inputs</font>

Multicollinearity means one feature is approximately a linear combination of others. Strongly related inputs leave little independent variation, so small data changes can produce large coefficient changes even when predictions remain similar. Correlation is a useful pairwise warning, not a complete test for all multicollinearity.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction before showing the observed output.

```python
print('distance/route correlation:', round(train['distance_km'].corr(train['route_index']), 3))
wide = LinearRegression().fit(train[['distance_km', 'weight_kg', 'route_index']], train['charge'])
print('three coefficients:', wide.coef_.round(2))
```

**Output**

```
distance/route correlation: 0.998
three coefficients: [ 2.91  4.19 -0.45]
```

#### <font color='#c2410c'>Code Explanation</font>

- The code measures correlation and fits the model with the extra input.

> <font color='green'>**Result**</font> Distance and route index are strongly related in this sample.

<p align="center"><img src="images/correlation.png" alt="Distance against route index" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

Two identical distance columns cannot uniquely split their combined effect; neither separate coefficient has a stable standalone meaning. Check context and remove or combine redundant inputs when interpretation matters.

#### <font color='#c2410c'>Logic Explanation</font>

Discuss the change and its limits with learners. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 2</font>

**Question:** What is a likely consequence of strong multicollinearity?

**Options:**
- A) Guaranteed lower test error
- B) Unstable individual coefficients
- C) A target with no variation
- D) A proven causal relationship

**Correct Answer:** B

**Explanation:**
- **A)** Incorrect: Guaranteed lower test error does not follow from this lesson.
- **B)** Correct: Unstable individual coefficients.
- **C)** Incorrect: A target with no variation does not follow from this lesson.
- **D)** Incorrect: A proven causal relationship does not follow from this lesson.

---

## <font color='blue'>Topic 3: Compare Simple and Multiple Regression</font> `30 min`

> <font color='purple'>**Does adding weight help on the same held-out orders?**</font>

### <font color='green'>Example: Compare on the holdout</font>

Both models use the same training and test rows. Mean absolute error (MAE) is the average absolute difference between observed and predicted charge; lower is better on this sample. One holdout is uncertain and selection on it would make the estimate optimistic.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction before showing the observed output.

```python
simple = LinearRegression().fit(train[['distance_km']], train['charge'])
y = test['charge']
for name, fitted, cols in [('simple', simple, ['distance_km']), ('multiple', model, ['distance_km', 'weight_kg'])]:
    pred = fitted.predict(test[cols])
    print(name, 'holdout MAE:', round(abs(y - pred).mean(), 2))
```

**Output**

```
simple holdout MAE: 10.53
multiple holdout MAE: 6.16
```

#### <font color='#c2410c'>Code Explanation</font>

- The code fits a one-feature model and compares both on the same test rows.

> <font color='green'>**Result**</font> The multiple model has a lower observed holdout MAE by $4.37$ charge units on these orders. This exploratory comparison cannot establish future performance.

<p align="center"><img src="images/weight.png" alt="Weight against charge" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

A smaller training error alone does not prove better predictions on future orders. Keep the test set for a final comparison and use a separate validation split when choosing among candidates.

#### <font color='#c2410c'>Logic Explanation</font>

Discuss the change and its limits with learners. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 3</font>

**Question:** Which comparison is fairer?

**Options:**
- A) Different test orders for each model
- B) Training error only
- C) Both models evaluated on the same held-out orders
- D) Choosing using the final test set repeatedly

**Correct Answer:** C

**Explanation:**
- **A)** Incorrect: Different test orders for each model does not follow from this lesson.
- **B)** Incorrect: Training error only does not follow from this lesson.
- **C)** Correct: Both models evaluated on the same held-out orders.
- **D)** Incorrect: Choosing using the final test set repeatedly does not follow from this lesson.

---

## <font color='blue'>Topic 4: Select Features with Judgement</font> `20 min`

> <font color='purple'>**Which inputs can the planner reasonably use at quote time?**</font>

### <font color='green'>Example: Record a shortlist</font>

Choose features available before the quote, plausible for the task, and reliable to measure. Distance and weight satisfy this invented scenario; route index largely repeats distance. Exclude a final charge or information only available after delivery, which would leak the answer.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction before showing the observed output.

```python
print('selected:', ['distance_km', 'weight_kg'])
print('held-out orders:', len(test))
```

**Output**

```
selected: ['distance_km', 'weight_kg']
held-out orders: 30
```

#### <font color='#c2410c'>Code Explanation</font>

- The code prints the selected inputs and test-set size.

> <font color='green'>**Result**</font> The shortlist uses two available inputs.

<p align="center"><img src="images/charge.png" alt="Distribution of charge" width="900"></p>

### <font color='green'>Extending it: Consider a variation</font>

A feature can be useful even if it is correlated with another when it adds independent information. Compare a short, justified list on validation data and consider cost and availability; do not search every possible subset.

#### <font color='#c2410c'>Logic Explanation</font>

Discuss the change and its limits with learners. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 4</font>

**Question:** Which feature should be excluded from a quote-time model?

**Options:**
- A) Distance known at booking
- B) Weight known at booking
- C) A reliable pre-booking route estimate
- D) Final charge recorded after delivery

**Correct Answer:** D

**Explanation:**
- **A)** Incorrect: Distance is available at quote time and may be useful.
- **B)** Incorrect: Weight is available at quote time and may be useful.
- **C)** Incorrect: A pre-booking estimate is available; check whether it adds independent information.
- **D)** Correct: Final charge recorded after delivery.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The multiple model uses distance and weight, while correlated route index needs caution. Compare the same held-out orders and choose a small set available at quote time.

### <font color='green'>Outcome</font>

| Measure | Simple | Multiple |
|:--|:--|:--|
| Holdout MAE | 10.53 | 6.16 |
| Features | Distance | Distance, weight |

> <font color='green'>**Therefore,**</font> Treat distance and weight as a candidate shortlist, while recognising sample uncertainty and measurement costs. Because this holdout has informed the choice, evaluate the selected model on fresh, untouched orders before relying on its reported performance.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, extra inputs do not always improve performance on new orders.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Extend regression to many features and interpret coefficients | Interpret each coefficient holding the other input fixed. |
| Recognise multicollinearity and why it muddies interpretation | Related inputs can make individual effects unstable. |
| Compare simple and multiple regression on the same problem | Compare on identical held-out orders. |
| Select features with judgement, not exhaustive search | Use availability and judgement to shortlist inputs. |
| **Practical value** | Make better informed estimates with transparent limitations. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
