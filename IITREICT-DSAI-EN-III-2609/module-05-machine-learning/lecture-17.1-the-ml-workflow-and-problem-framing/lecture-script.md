# <font color='#1d4ed8'>Lecture Script: The ML Workflow and Problem Framing</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | ML Workflow | Convert a business question into an ML problem with a defined target | 25 |
| 2 | Problem Framing | Choose success metrics before modelling begins | 25 |
| 3 | Success Metrics | Set up training, validation, and test splits correctly | 30 |
| 4 | Data Splits | Explain why leakage-free evaluation decides whether a model can be trusted | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend most time on splitting and leakage. Use the framing and metric decisions to motivate the later checks.

## <font color='blue'>Scenario</font>

Imagine a Tata 1mg-style medicine delivery service. A customer is waiting for an order, and a support team can contact a limited number of customers before delivery. The team wants to identify orders likely to be late.

> <font color="red">**🎯 Instructor Note**</font> This is a fictional situation and the numbers are invented for teaching; no claim is made about the company.

## <font color='blue'>Problem Statement</font>

A team uses information recorded after delivery to predict a delay at checkout. Its reported score looks excellent, but customers do not receive useful warnings.

> <font color='purple'>**How can the team make and test a useful early warning?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: Can an excellent score alone establish that the warning will work at checkout? Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Workflow and target | Turn an action into a prediction task. |
| 2 | Decision specification | Define the unit, timing and available information. |
| 3 | Precision and recall | Choose measures reflecting missed and unnecessary alerts. |
| 4 | Held-out splits and availability checks | Estimate performance without future information. |

## <font color='blue'>How: Walking Through the warning</font>

```mermaid
flowchart LR
 A["Topic 1: Workflow"] --> B["Topic 2: Framing"]
 B --> C["Topic 3: Metrics"]
 C --> D["Topic 4: Splits and leakage"]
 D --> E["Closing: Decision"]
```

## <font color='blue'>Topic 1: ML Workflow</font> `25 min`

> <font color='purple'>**What must be decided before a score can help a customer?**</font>

### <font color='green'>Example: From action to target</font>

The action is to contact a customer before delivery. Define one observation as one order at checkout. The target is whether it arrives after its promised delivery time: late is 1, otherwise 0. The label becomes known only after delivery. This is a binary classification task, not a forecast of the exact delivery time. Decide the warning and evaluation policy before fitting a model.

#### <font color='#c2410c'>Logic Explanation</font>

The workflow is: specify the decision and target; identify information available at prediction time; set success criteria; reserve evaluation data; fit and select on appropriate data; test once; then monitor after any approved deployment. Evaluation does not itself establish that the intervention helps customers.

> <font color='green'>**Result**</font> A specific target connects a checkout decision to a measurable future outcome.

### <font color='green'>Extending it: Change the decision</font>

If the team instead needs a predicted number of minutes, the target becomes a numerical duration and the task changes. State the time origin and unit before collecting labels.

### <font color='purple'>Quiz 1</font>

**Question:** Which is a usable target for the original decision?

**Options:**
- A) Whether the order arrives after its promised time.
- B) The customer support team's name.
- C) The model's chosen warning.
- D) The order's unknown future customer identity.

**Correct Answer:** A

**Explanation:**
- **A)** It is the future outcome defined for each order.
- **B)** It is not the outcome.
- **C)** A prediction is not the observed label.
- **D)** It does not measure lateness.

## <font color='blue'>Topic 2: Problem Framing</font> `25 min`

> <font color='purple'>**Which information belongs in the checkout decision?**</font>

### <font color='green'>Example: A prediction contract</font>

| Element | Agreed definition |
|:--|:--|
| Decision | Contact selected customers before delivery. |
| Unit and time | One order, at checkout. |
| Label | Actual arrival after the promise, observed later. |
| Candidate inputs | Delivery area and promised window, if recorded at checkout. |
| Exclude | Actual arrival time and final delivery status, unavailable at checkout. |
| Population | Future orders in the service area, subject to data coverage. |

The target cannot be known when the prediction is made; later labels can be used for training only after they mature. Decide how cancelled orders and missing outcomes are handled rather than silently treating them as on-time deliveries.

#### <font color='#c2410c'>Logic Explanation</font>

A feature is eligible only when its value would be available at the decision time and can be reproduced for future orders. A proxy derived from a later event is also unavailable even if its column name sounds harmless.

> <font color='green'>**Result**</font> The contract distinguishes inputs available now from outcomes observed later.

### <font color='green'>Extending it: Operational constraint</font>

Suppose only 20 orders can receive a call each day. Rank eligible orders by predicted risk and evaluate the selected 20, subject to the number of orders available. Agree this capacity with the support team before model selection. Before modelling, agree to measure precision among the selected orders and recall among all late orders, and set an acceptable minimum recall with the team.

### <font color='purple'>Quiz 2</font>

**Question:** Which field must be excluded from a checkout prediction?

**Options:**
- A) A delivery area known at checkout.
- B) Actual arrival time recorded after delivery.
- C) The promise shown at checkout.
- D) The decision timestamp.

**Correct Answer:** B

**Explanation:**
- **A)** It can be available at the decision time.
- **B)** It is future information.
- **C)** It is available under the stated contract.
- **D)** It identifies the prediction time.

## <font color='blue'>Topic 3: Success Metrics</font> `30 min`

> <font color='purple'>**How will the team judge a warning before fitting a model?**</font>

### <font color='green'>Example: Count the trade-off</font>

Suppose a separate evaluation set contains 100 orders, of which 20 are late. A proposed warning flags 20 orders: 12 are late and 8 are on time. Of the 80 unflagged orders, 8 are late and 72 are on time.

| Actual outcome | Flagged | Not flagged | Total |
|:--|--:|--:|--:|
| Late | 12 | 8 | 20 |
| On time | 8 | 72 | 80 |

$$\boxed{\text{precision}=\frac{\text{late and flagged}}{\text{flagged}},\quad \text{recall}=\frac{\text{late and flagged}}{\text{late}}}$$

Here precision is $12/20=0.60$ and recall is $12/20=0.60$. Precision describes how many calls reach late orders; recall describes how many late orders receive a call. Accuracy is $(12+72)/100=0.84$; it can look high even when late orders are missed.

#### <font color='#c2410c'>Logic Explanation</font>

Choose a capacity-based measure such as precision among the top 20 orders per day and a minimum acceptable recall, with business owners, before modelling. These numbers illustrate a possible result, not evidence that an actual model meets a threshold. A small test set yields uncertain estimates. To evaluate these measures, allocate earlier orders to training, later orders to validation, and the latest orders to a test set; fit on training, select on validation, and reserve test for a final assessment.

> <font color='green'>**Result**</font> The team can compare warnings against a pre-agreed capacity and missed-delay constraint.

### <font color='green'>Extending it: A misleading baseline</font>

A rule that never flags any order has accuracy $80/100=0.80$ and recall $0/20=0$. Precision is undefined because it flags no orders. High accuracy alone does not show that the team catches delays.

### <font color='purple'>Quiz 3</font>

**Question:** If 12 of 20 flagged orders are late, what is precision?

**Options:**
- A) 0.12
- B) 0.40
- C) 0.60
- D) 0.84

**Correct Answer:** C

**Explanation:**
- **A)** Uses all orders as denominator.
- **B)** Counts on-time flagged orders instead.
- **C)** $12/20=0.60$.
- **D)** Is the example's accuracy.

## <font color='blue'>Topic 4: Data Splits</font> `30 min`

> <font color='purple'>**How can the team estimate those metrics without seeing the future?**</font>

### <font color='green'>Example: Hold out future orders</font>

Order examples by checkout time. For an illustration with 120 orders, reserve the oldest 72 for training, the next 24 for validation and the latest 24 for test. Keep orders with identical decision times together, so the stated counts are illustrative and may change. Allow labels to mature and include only training labels that were available at the training cutoff. If the same customer appears repeatedly, decide whether evaluation must measure new customers or later orders from existing customers; use a customer-disjoint split for the former and check temporal ordering in either case.

| Partition | Illustrative count | Role |
|:--|--:|:--|
| Training | 72 | Fit model parameters and preprocessing. |
| Validation | 24 | Choose features, threshold and model. |
| Test | 24 | Estimate final performance after choices are frozen. |

#### <font color='#c2410c'>Logic Explanation</font>

Fit any imputation, scaling or feature selection on training data only, then apply the learned transformation unchanged to validation and test. Pick the threshold on validation, and report the final test metric once after decisions are fixed. If the team revises choices after inspecting test results, obtain a fresh untouched test set for an unbiased final assessment. Time-based splitting helps mimic future use but does not guarantee the future has the same distribution.

> <font color='green'>**Result**</font> Held-out later orders and time-valid features provide a more credible estimate, subject to sample size and future change.

### <font color='green'>Extending it: Spot leakage</font>

A final delivery status predicts lateness almost perfectly but is created after checkout. Exclude it. Also exclude aggregates that include future orders or use labels not yet available; compute historical aggregates as of each prediction time. Check duplicate orders across partitions and keep related records together where appropriate.

### <font color='green'>Extending it: Monitor the contract</font>

After any approved rollout, compare observed late rates and warning quality with the evaluation, once labels mature. Investigate changes in data availability, population and service practices; offline performance does not prove that contacting customers causes better outcomes.

### <font color='purple'>Quiz 4</font>

**Question:** Which practice protects the final performance estimate?

**Options:**
- A) Fit preprocessing on all orders before splitting.
- B) Select the threshold using test labels.
- C) Include actual delivery status at checkout.
- D) Freeze choices on validation and evaluate once on a later untouched test set.

**Correct Answer:** D

**Explanation:**
- **A)** It leaks information from held-out data.
- **B)** It tunes to the test set.
- **C)** It uses a future outcome.
- **D)** It preserves an independent final evaluation under the stated setup.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

At checkout, define a late-order target and an action. Agree on the calling capacity and precision/recall criteria. Choose using training and validation data, then evaluate once on later test orders with only time-valid inputs.

### <font color='green'>Outcome</font>

| | Never warn | Illustrative warning |
|:--|--:|--:|
| Late orders flagged | 0 | 12 |
| On-time orders flagged | 0 | 8 |
| Recall | 0 | 0.60 |

> <font color='green'>**Therefore,**</font> A useful warning needs a defined target, agreed metrics, a realistic split and no future information; calls and missed delays remain a trade-off.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, a high score alone cannot establish checkout usefulness; it may reflect leakage or a misleading metric.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Define the target | Match a future outcome to a specific decision time and unit. |
| Choose success metrics | Agree on capacity, precision and recall before modelling. |
| Set up splits | Train on earlier data, select on validation and reserve later test data. |
| Explain leakage-free evaluation | Exclude future information and fit transformations only on training data. |
| **Practical value** | Make a warning decision whose measured performance is more relevant to future use. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
