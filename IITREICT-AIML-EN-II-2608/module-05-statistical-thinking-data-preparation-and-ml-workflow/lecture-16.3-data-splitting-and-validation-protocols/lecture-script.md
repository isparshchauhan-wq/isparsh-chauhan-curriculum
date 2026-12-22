# <font color='#1d4ed8'>Lecture Script: Data Splitting and Validation Protocols</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Train-Test Split | Split data into training and test sets and explain why the split exists | 25 |
| 2 | Validation | Use a validation set or holdout to guide modelling decisions | 30 |
| 3 | Overfitting | Recognise overfitting as the reason validation protocols exist | 30 |
| 4 | Holdout | Apply train-test discipline consistently across the projects ahead | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend extra time on the choice of model and the interpretation of the gap; keep the final protocol review concise.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping app wants to predict whether an order will be returned. A mentor has a table of $100$ past orders and two candidate models. A model's prediction will help the team plan return handling.

> <font color="red">**🎯 Instructor Note**</font> All orders and results are invented for teaching; no claim is made about the company. The table and results below are a paper exercise.

## <font color='blue'>Problem Statement</font>

A team reports a model's score on the same orders it used to fit the model. It expects that score on new orders, but the model makes more mistakes than expected. Staff plan too little capacity for returns.

> <font color='purple'>**How can the team choose a model and get a more credible estimate for new orders?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should the team choose a model using its final test orders?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Training and test sets | Separate learning from final evaluation. |
| 2 | Validation holdout | Compare candidates without using the test set. |
| 3 | Accuracy gap | Compare training and validation performance. |
| 4 | Evaluation protocol | Protect the holdout through a project. |

## <font color='blue'>How: Walking Through the order predictions</font>

```mermaid
flowchart LR
    A["Topic 1: Split"] --> B["Topic 2: Validate"]
    B --> C["Topic 3: Interpret"]
    C --> D["Topic 4: Protect holdout"]
    D --> E["Closing: Decide"]
```

## <font color='blue'>Topic 1: Train-Test Split</font> `25 min`

> <font color='purple'>**How can we reserve orders to check a model on data it did not learn from?**</font>

### <font color='green'>Example: Reserve orders</font>

Before fitting, assign $80$ orders to development and $20$ to test, with no order in both sets. The development set is available for training and model choice; the test set is sealed for final evaluation. In an independent-order setting a reproducible random assignment can be suitable. A fixed seed makes the assignment repeatable, not automatically representative.

#### <font color='#c2410c'>Logic Explanation</font>

The test set represents unseen examples only if its construction matches the intended use and information from it does not influence model development. A small test set gives a noisy estimate; $20$ is used here for easy arithmetic, not as a universal recommendation.

> <font color='green'>**Result**</font> The team has $80$ development orders and $20$ reserved test orders.

### <font color='green'>Extending it: Related orders</font>

If several orders belong to one customer and the intended use is prediction for new customers, keep each customer's orders together in one partition. Otherwise the model might benefit from customer-specific information seen during training. For predicting future orders, consider a chronological split instead; a random split can leak future information.

### <font color='purple'>Quiz 1</font>

**Question:** Why reserve test orders before fitting?

**Options:**
- A) To estimate final performance on held-out orders.
- B) To make training accuracy higher.
- C) To tune every model repeatedly.
- D) To guarantee future performance.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: held-out orders support a final evaluation.
- **B)** The test set does not fit the model.
- **C)** Repeated tuning belongs to validation.
- **D)** A finite sample cannot guarantee future performance.

## <font color='blue'>Topic 2: Validation</font> `30 min`

> <font color='purple'>**How can we choose between candidates while keeping those test orders sealed?**</font>

### <font color='green'>Example: Compare candidates</font>

Split the $80$ development orders into $60$ training and $20$ validation orders. Fit each candidate using the same training orders, then compare their predictions on the same validation orders. Accuracy is the fraction of predictions that are correct:

$$\boxed{\text{accuracy} = \frac{\text{correct predictions}}{\text{number of predictions}}}$$

| Candidate | Correct on training, out of $60$ | Correct on validation, out of $20$ |
|:--|--:|--:|
| A | 54 | 16 |
| B | 60 | 13 |

#### <font color='#c2410c'>Logic Explanation</font>

A has validation accuracy $16/20=0.80$; B has $13/20=0.65$. On this exercise, select A using validation accuracy. The choice of metric should reflect the actual cost of mistakes; accuracy alone can hide poor performance on rare returns.

> <font color='green'>**Result**</font> Candidate A wins this validation comparison; the test orders remain untouched.

### <font color='green'>Extending it: A different cost</font>

Suppose missing a return is much costlier than flagging an order that is not returned. Compare the candidates using an agreed cost-sensitive measure and the validation predictions, rather than automatically choosing the highest accuracy. The counts above alone do not tell us those costs or the types of errors.

### <font color='green'>Extending it: Repeated decisions</font>

Trying many candidates against the same validation orders can adapt choices to that particular holdout. Record trials and use a suitable validation design, such as cross-validation within development data, when appropriate. Keep the test set separate.

### <font color='purple'>Quiz 2</font>

**Question:** Which set guides the choice between A and B here?

**Options:**
- A) Final test set.
- B) Validation set.
- C) Future live orders with unknown outcomes.
- D) The whole dataset including the test set.

**Correct Answer:** B

**Explanation:**
- **A)** Using it to choose compromises final evaluation.
- **B)** Correct: validation supports model selection.
- **C)** Unknown outcomes do not provide a labelled comparison.
- **D)** This leaks test information into the decision.

## <font color='blue'>Topic 3: Overfitting</font> `30 min`

> <font color='purple'>**Why did B's perfect training result not win the validation comparison?**</font>

### <font color='green'>Example: Read the gap</font>

Candidate B scores $60/60=1.00$ on training and $13/20=0.65$ on validation, a gap of $0.35$. Candidate A scores $54/60=0.90$ on training and $16/20=0.80$ on validation, a gap of $0.10$.

#### <font color='#c2410c'>Logic Explanation</font>

Overfitting occurs when a model captures training-specific patterns that do not generalise well. B's larger gap is a warning consistent with overfitting, not proof of the cause: small samples, a different distribution or chance can also contribute. Both sets must use the same metric for this comparison.

> <font color='green'>**Result**</font> B fits these training orders perfectly but performs worse than A on the validation orders.

### <font color='green'>Extending it: More complexity</font>

Imagine B memorises individual orders. Ask learners whether that rule can predict an unfamiliar order and why. Give learners 30 seconds to respond in chat. A simpler candidate may generalise better, but simplicity alone does not guarantee it.

### <font color='green'>Extending it: Check the split</font>

If validation orders are from a later period, a change in customer behaviour can also produce a gap. Investigate the population and time boundary, rather than concluding that model complexity is the only explanation.

### <font color='purple'>Quiz 3</font>

**Question:** What does B's gap establish on its own?

**Options:**
- A) B will always fail on every future order.
- B) Training labels must be wrong.
- C) B's weaker validation score is a warning, but the cause needs investigation.
- D) B is certainly the best candidate.

**Correct Answer:** C

**Explanation:**
- **A)** A sample cannot establish failure on every order.
- **B)** The gap does not establish a label error.
- **C)** Correct: overfitting is one plausible explanation.
- **D)** A has the higher validation score here.

## <font color='blue'>Topic 4: Holdout</font> `25 min`

> <font color='purple'>**Having selected A, how can the team protect a credible final check?**</font>

### <font color='green'>Example: Commit to a protocol</font>

Record the prediction target, intended population, split rule, metric and candidate-selection rule before looking at test results. Fit any learned preprocessing, such as an imputation value or scaling parameters, only on the training portion for each fit; apply those learned parameters to validation or test rows. Select A using validation. If the protocol calls for refitting A on all development orders, do so with choices fixed, then evaluate once on the reserved test orders.

#### <font color='#c2410c'>Logic Explanation</font>

The test score estimates performance of the final fitted procedure on the test population, subject to sampling uncertainty and the quality of the split. If the team changes features or chooses another model after seeing the test score, the test has informed development; a fresh, appropriately collected evaluation set is needed for a new independent final assessment.

> <font color='green'>**Result**</font> The final score is interpretable as a held-out evaluation only while the test set remains outside model choices.

### <font color='green'>Extending it: Apply the checklist</font>

For the next project, identify the prediction time and unit first. Group related records or respect time order when the use case requires it; preserve the split assignment and fit preprocessing within each training fold. Document the metric, decisions, final test result and limitations. Do not repeatedly tune against the test set.

### <font color='purple'>Quiz 4</font>

**Question:** Which action preserves the final test set's role?

**Options:**
- A) Fit a scaler on all orders before splitting.
- B) Choose features by inspecting test scores.
- C) Change models until test accuracy rises.
- D) Fix model choices using development data before final test evaluation.

**Correct Answer:** D

**Explanation:**
- **A)** It lets test information affect preprocessing.
- **B)** It uses the test set for development.
- **C)** Repeated test tuning compromises the estimate.
- **D)** Correct: the test remains reserved for the final evaluation.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The team separates development and test orders, compares candidates on validation orders, notices B's training–validation gap, and fixes its choices before final testing. The exercise has not supplied a test outcome, so it cannot claim a final score.

### <font color='green'>Outcome</font>

| Measure | Candidate A | Candidate B |
|:--|--:|--:|
| Training accuracy | $0.90$ | $1.00$ |
| Validation accuracy | $0.80$ | $0.65$ |
| Decision on validation | Select | Do not select |

> <font color='green'>**Therefore,**</font> Select A for this example and evaluate the fixed final procedure on untouched test orders; a small holdout makes the estimate uncertain.

> <font color="red">**🎯 Instructor Note**</font> Reveal the opening poll: no, the final test orders should not be used to choose the model.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Split data | Reserve test data to evaluate the final procedure. |
| Use validation | Make modelling choices using development data. |
| Recognise overfitting | A large train–validation gap is a warning to investigate. |
| Apply discipline | Fit preprocessing on training data and protect the test set. |
| **Practical value** | Decisions are supported by a more credible estimate on unseen data. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
