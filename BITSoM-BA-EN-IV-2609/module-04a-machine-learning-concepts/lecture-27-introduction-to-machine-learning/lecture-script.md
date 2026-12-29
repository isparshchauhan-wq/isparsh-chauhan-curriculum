# <font color='#1d4ed8'>Lecture Script: Introduction to Machine Learning</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Describe learning from examples | This lecture covers the core concepts of Machine Learning | 18 |
| 2 | Compare types of learning | It introduces the main types of learning: supervised learning (regression and classification), unsupervised learning (clustering), and reinforcement learning at a high level | 25 |
| 3 | Name the parts of a dataset | Key terminologies such as features, labels, datasets, training and testing sets, and models are discussed | 20 |
| 4 | Trace learning and generalization | The lecture also helps students visualize how a model learns patterns from data and generalizes to unseen examples | 20 |
| — | Closing: Outcome & Summary | | 7 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend the most time comparing learning types and tracing the held-out example. Keep terminology concrete.

## <font color='blue'>Scenario</font>

Imagine a Flipkart-style shopping app estimating delivery time before a customer places an order. The team has past deliveries with their distances and actual delivery times.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; the small examples are invented for teaching and do not describe its operations.

## <font color='blue'>Problem Statement</font>

A customer sees the same delivery estimate for every order. A long-distance order arrives later than promised, and the customer misses a planned event.

> <font color='purple'>**How can the team use past examples to make a more useful estimate for a new order?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Does a model that fits past examples necessarily predict every new order correctly?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Examples and patterns | Describe learning a relationship from data. |
| 2 | Learning types | Match feedback and outputs to a task. |
| 3 | Dataset terms | Distinguish inputs, outcomes and data splits. |
| 4 | Held-out example | Trace prediction on an unseen order. |

## <font color='blue'>How: Walking Through the delivery estimate</font>

```mermaid
flowchart LR
    A["Topic 1: Patterns"] --> B["Topic 2: Learning types"]
    B --> C["Topic 3: Dataset terms"]
    C --> D["Topic 4: Unseen order"]
    D --> E["Closing: Decision"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

## <font color='blue'>Topic 1: Learning patterns from examples</font> `18 min`

> <font color='purple'>**What could past orders tell us about a new delivery?**</font>

### <font color='green'>Example: A pattern in deliveries</font>

Consider three invented orders:

| Order | Distance (km) | Actual delivery time (minutes) |
|:--|--:|--:|
| A | 1 | 12 |
| B | 2 | 14 |
| C | 3 | 16 |

A model is a learned mapping that produces an output from inputs. Machine learning uses data and a learning procedure to select such a mapping, rather than requiring a person to specify every individual prediction. Here the examples suggest that longer distances may take longer. This is a tiny illustration, not proof of a reliable delivery system.

#### <font color='#c2410c'>Logic Explanation</font>

The observed time rises by two minutes for each additional kilometre in these examples. Other factors and variation can change real delivery times; a pattern in a few examples need not hold everywhere.

> <font color='green'>**Result**</font> Past examples can suggest a relationship that a model may use for a new estimate.

### <font color='green'>Extending it: A different order</font>

Suppose another order at 2 km took 20 minutes. Does distance determine time perfectly? No: identical distances can have different outcomes, perhaps because other relevant conditions differ.

> <font color='green'>**Result**</font> An estimate is not a guarantee.

### <font color='purple'>Quiz 1</font>

**Question:** What does a model do in this example?

**Options:**
- A) Maps an order's input to an estimated time.
- B) Guarantees every delivery arrives on time.
- C) Replaces all observations with one fixed promise.
- D) Proves distance causes every delay.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: it maps inputs to an estimate.
- **B)** A prediction does not guarantee an outcome.
- **C)** Learning can use variation among examples.
- **D)** The examples alone do not establish that claim.

## <font color='blue'>Topic 2: Types of learning</font> `25 min`

> <font color='purple'>**What kind of feedback could teach a model to make that estimate?**</font>

### <font color='green'>Example: Matching tasks to learning types</font>

In supervised learning, examples include the desired output. Predicting delivery minutes is regression because the output is numerical. Predicting a category such as late or on time is classification; the label must be defined consistently, for example against a stated promise.

Unsupervised learning uses input examples without target labels for the task. Clustering groups similar orders, perhaps by distance and basket size; the groups are not automatically meaningful or correct. Reinforcement learning concerns an agent choosing actions, receiving rewards from an environment and learning a policy to improve cumulative reward. For example, a simulated dispatch agent could receive feedback for delivery outcomes; feedback may arrive after several actions.

#### <font color='#c2410c'>Logic Explanation</font>

Ask what feedback is available and what output the task requires. A number, a category, a grouping and a sequence of actions are different goals.

> <font color='green'>**Result**</font> Delivery-time prediction from known times is a supervised regression task.

### <font color='green'>Extending it: Change the question</font>

If the team has order features but no delivery-time labels and wants similar groups, clustering is a possible approach. A cluster is a grouping, not a delivery-time label.

### <font color='green'>Extending it: Choose an action</font>

A dispatch agent choosing among actions and receiving rewards faces a reinforcement-learning formulation. A single historical label per order by itself is not that interaction.

### <font color='purple'>Quiz 2</font>

**Question:** Which task is classification?

**Options:**
- A) Estimate the number of delivery minutes.
- B) Predict whether an order will be late or on time.
- C) Group orders without target labels.
- D) Learn a dispatch policy from rewards.

**Correct Answer:** B

**Explanation:**
- **A)** A numerical time is regression.
- **B)** Correct: late and on time are categories.
- **C)** This describes clustering.
- **D)** This describes reinforcement learning.

## <font color='blue'>Topic 3: Features, labels and datasets</font> `20 min`

> <font color='purple'>**What information does the supervised delivery example need?**</font>

### <font color='green'>Example: Identify the pieces</font>

A dataset is a collection of examples. In the delivery table, each order is an example, distance is a feature available for prediction, and actual delivery time is the label to learn to predict. A model learns from the training set. A separate test set is held back for an assessment on examples not used to fit the model or select it.

#### <font color='#c2410c'>Logic Explanation</font>

Features must be available when the estimate is made. The actual time is known only after delivery, so it cannot be an input to a genuine pre-order prediction. Keep test outcomes out of model choices to avoid misleading assessment.

> <font color='green'>**Result**</font> The same table has different roles for input and outcome, and the split separates learning from assessment.

### <font color='green'>Extending it: Check availability</font>

Would actual arrival time be a valid feature before an order is placed? No; it is future information. A feature recorded at prediction time, such as distance, can be considered instead.

### <font color='purple'>Quiz 3</font>

**Question:** In the time prediction task, what is the label?

**Options:**
- A) Distance before ordering.
- B) The model's predicted time.
- C) The observed actual delivery time.
- D) The name of the training set.

**Correct Answer:** C

**Explanation:**
- **A)** Distance is an input feature.
- **B)** A prediction is the model's output, not the observed target.
- **C)** Correct: the observed time is the target.
- **D)** A set name is not an outcome.

## <font color='blue'>Topic 4: Learning and generalizing</font> `20 min`

> <font color='purple'>**How can we see whether a learned pattern helps on an unseen order?**</font>

### <font color='green'>Example: A held-out delivery</font>

Imagine training only on A and B above, and a learning procedure that returns the illustrative rule:

$$\boxed{\text{predicted minutes} = 10 + 2 \times \text{distance in kilometres}}$$

This is a chosen illustrative result, not evidence that a particular algorithm was run. The rule gives 12 minutes for A and 14 for B. Hold C back: at 3 km it predicts 16 minutes, matching C's observed 16 minutes.

#### <font color='#c2410c'>Logic Explanation</font>

The rule is fitted using the training examples, then applied to a feature value from an example withheld from fitting. Generalization means useful performance on new examples, not merely matching the training rows. One matching test example is far too little evidence for a dependable claim; representative, independent test examples are needed.

> <font color='green'>**Result**</font> The rule matches this held-out illustration, but its wider performance remains uncertain.

### <font color='green'>Extending it: A surprise</font>

If C actually took 19 minutes instead, the same rule still predicts 16: its estimate is 3 minutes below the observed time. The test result tells us about this example; it does not guarantee future performance.

> <font color='#b45309'>**Common mistake**</font> Do not adjust the model repeatedly using the test set and then treat that same set as an untouched final assessment.

### <font color='purple'>Quiz 4</font>

**Question:** What does matching the single held-out order establish?

**Options:**
- A) All future deliveries will match.
- B) The model was assessed on a large representative test set.
- C) The training data includes every possible order.
- D) The prediction matches this one held-out example.

**Correct Answer:** D

**Explanation:**
- **A)** One match cannot guarantee future outcomes.
- **B)** One example is not a large representative set.
- **C)** The example says nothing of the sort.
- **D)** Correct: this is the observed result for C.

## <font color='blue'>Closing: Outcome & Summary</font> `7 min`

A model can learn a pattern from past examples. For a numerical delivery estimate with known past times, supervised regression fits the goal. Use distance as an available feature, actual time as the label, and separate training and test examples. Check predictions on representative unseen orders before relying on the estimate.

### <font color='green'>Outcome</font>

| | Fixed estimate | Learned estimate |
|:--|:--|:--|
| Uses order distance | No | Can do so |
| Evidence of reliability | Needs assessment | Needs held-out assessment |

> <font color='green'>**Therefore,**</font> A learned estimate can account for distance, but its usefulness depends on data and performance on new orders.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, fitting past examples does not guarantee correct predictions on new orders.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Core concepts | Models learn patterns from examples. |
| Types of learning | Regression predicts numbers, classification categories, clustering groups, and reinforcement learning policies from rewards. |
| Terminology | Features are inputs, labels are targets, and training and test sets serve different roles. |
| Generalization | Use unseen examples to assess whether a learned pattern transfers. |
| **Practical value** | Match the question and available feedback to a learning approach. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
