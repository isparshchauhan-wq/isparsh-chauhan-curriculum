# <font color='#1d4ed8'>Lecture Script: Hypothesis Testing, A/B Testing, and Correlation vs Causation</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Frame a test | Frame a hypothesis test: null, alternative, and what a p-value means | 30 |
| 2 | Read an A/B result | Read an A/B test result and avoid the common false conclusions | 30 |
| 3 | Examine causation | Distinguish correlation from causation with real examples | 25 |
| 4 | Communicate limits | Communicate the limitations of an analysis responsibly | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on interpreting the test and distinguishing statistical from practical significance. Reserve the final ten minutes for the decision.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping app is considering a new checkout message. The old message is A; the new one is B. The team wants more completed purchases without misleading its customers.

> <font color="red">**🎯 Instructor Note**</font> All scenario figures are invented for teaching; they make no claim about the real company. The result is an illustration, not a report from an actual experiment.

## <font color='blue'>Problem Statement</font>

A manager sees a higher purchase rate after changing a message and plans to launch it everywhere. If the increase is due to another change, customers may see a message that does not help.

> <font color='purple'>**What can the team responsibly conclude before deciding whether to launch B?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Does a higher observed rate prove B caused an improvement?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Null, alternative, p-value | Compare an observation with a stated null model. |
| 2 | Random assignment, rates, uncertainty | Read the difference in outcomes between variants. |
| 3 | Association, confounding | Ask what else could explain a pattern. |
| 4 | Estimate, limitations, decision | Tell a stakeholder what is known and unknown. |

## <font color='blue'>How: Walking Through the checkout decision</font>

```mermaid
flowchart LR
    A["Topic 1: Frame the test"] --> B["Topic 2: Read the result"]
    B --> C["Topic 3: Examine causation"]
    C --> D["Topic 4: Communicate limits"]
    D --> E["Closing: Decide"]
```

## <font color='blue'>Topic 1: Hypothesis Testing</font> `30 min`

> <font color='purple'>**How can we test whether the messages differ?**</font>

### <font color='green'>Example: Specify the question first</font>

Let $p_A$ and $p_B$ be the population purchase probabilities under A and B for eligible customers. Before collecting data, set a two-sided test and significance threshold $\alpha=0.05$:

$$\boxed{H_0:p_B-p_A=0 \qquad H_1:p_B-p_A\ne0}$$

The null says the population rates are equal; the alternative includes an increase or a decrease. The p-value is the probability, **assuming the null and the test's other assumptions**, of a result at least as extreme as the observed result according to the chosen test statistic. It is not the probability that the null is true.

#### <font color='#c2410c'>Logic Explanation</font>

Imagine repeated valid tests under equal rates. Some differences arise from random assignment alone. A small p-value says the observed difference is relatively surprising under that model; it does not measure the size or importance of the effect.

> <font color='green'>**Result**</font> We have a testable comparison and a precise interpretation of its p-value.

### <font color='green'>Extending it: A threshold decision</font>

Suppose a valid pre-specified test yields $p=0.03$. Since $0.03<0.05$, reject $H_0$ at this threshold. This is evidence against equal rates, not proof that B is valuable or that the probability of the null is $3\%$.

> <font color="red">**🎯 Instructor Note**</font> Ask learners to explain what is assumed when interpreting the p-value. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 1</font>

**Question:** What does a p-value measure?

**Options:**
- A) The probability, under the null and test assumptions, of a result at least as extreme as observed.
- B) The probability that the null is true.
- C) The size of the business benefit.
- D) The chance that the next test will succeed.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: it is a tail probability under the specified model.
- **B)** It is not a probability assigned to the hypothesis.
- **C)** An effect estimate measures size, not the p-value.
- **D)** It does not give the outcome of the next test.

## <font color='blue'>Topic 2: A/B Testing</font> `30 min`

> <font color='purple'>**What would the result look like in a fair comparison?**</font>

### <font color='green'>Example: Read the rates</font>

Imagine eligible customers were randomly assigned once to A or B, with one outcome per customer and the same purchase window. A has $100$ purchases among $1{,}000$ customers; B has $120$ among $1{,}000$. A pre-specified two-sided pooled two-proportion $z$ test reports $p=0.15$; the unpooled normal $95\%$ confidence interval for $p_B-p_A$ is $[-0.007,0.047]$, rounded. Treat these as illustrative reported results, not proof that assumptions hold.

$$\boxed{\hat p_B-\hat p_A=\frac{120}{1000}-\frac{100}{1000}=0.02}$$

#### <font color='#c2410c'>Logic Explanation</font>

The observed increase is $2$ percentage points, or $20\%$ relative to A's $10\%$ rate. At $\alpha=0.05$, $p=0.15$ does not justify rejecting equality. The interval includes both a small decrease and an increase; a non-significant result does not establish equality or no effect. The interval procedure would cover the true difference in $95\%$ of repeated samples under its assumptions.

> <font color='green'>**Result**</font> B's observed rate is higher, but this result is compatible with a range of effects.

### <font color='green'>Extending it: Practical value</font>

If the team needs at least a $3$ percentage-point gain to pay for a launch, the point estimate of $2$ points is below that target, while the interval includes gains above and below it. Consider a better-powered, pre-planned follow-up rather than treating the result as a guaranteed gain. Check assignment balance, tracking, independence, and whether the stopping rule and primary metric were set before inspecting results.

> <font color='#b45309'>**Common mistake**</font> Repeatedly checking and stopping when significant, or testing many metrics without adjustment, can increase false-positive risk.

### <font color='purple'>Quiz 2</font>

**Question:** What does $p=0.15$ at $\alpha=0.05$ justify here?

**Options:**
- A) B is proven identical to A.
- B) The test does not reject equal rates at this threshold.
- C) B has a $15\%$ chance of being better.
- D) B must be launched.

**Correct Answer:** B

**Explanation:**
- **A)** Failure to reject is not proof of equality.
- **B)** Correct: $0.15$ exceeds $0.05$.
- **C)** The p-value is not that probability.
- **D)** The result alone does not establish launch value.

## <font color='blue'>Topic 3: Correlation vs Causation</font> `25 min`

> <font color='purple'>**Would a higher rate without random assignment establish the message caused it?**</font>

### <font color='green'>Example: Another explanation</font>

Imagine B was shown only during a festival, while A was shown earlier. Purchase rates and exposure to B moved together, but festival discounts could also increase purchases. The festival is a possible confounder: it is associated with exposure and can affect the outcome. We cannot attribute the observed difference to the message alone.

#### <font color='#c2410c'>Logic Explanation</font>

Correlation describes a relationship in observed data. A causal claim asks what would have happened to the same population under the other message. Random assignment helps make groups comparable on average, including unknown confounders, but implementation problems can still bias a result.

> <font color='green'>**Result**</font> An association by itself does not isolate the effect of B.

### <font color='green'>Extending it: A real-world analogy</font>

Ice cream sales and drowning incidents can rise together in hot weather. Heat and seasonal activity are plausible common causes; the association alone does not show that buying ice cream causes drowning. A controlled design and appropriate data are needed to investigate the actual causal question.

### <font color='purple'>Quiz 3</font>

**Question:** Why is the festival comparison inconclusive?

**Options:**
- A) Associations can never be measured.
- B) A higher rate always proves causation.
- C) Festival conditions may affect purchases as well as message exposure.
- D) Random assignment guarantees no implementation error.

**Correct Answer:** C

**Explanation:**
- **A)** Associations can be measured.
- **B)** Other explanations can produce a difference.
- **C)** Correct: festival conditions may confound the comparison.
- **D)** Randomisation does not prevent tracking or implementation errors.

## <font color='blue'>Topic 4: Communicating limitations responsibly</font> `25 min`

> <font color='purple'>**How do we tell the manager what the comparison supports?**</font>

### <font color='green'>Example: A decision note</font>

“Among the eligible customers in this illustrative test, B's observed purchase rate was $12\%$ versus $10\%$ for A, a $2$ percentage-point increase. The reported $95\%$ interval spans approximately $-0.7$ to $4.7$ percentage points, and $p=0.15$. The data do not rule out a small decline or a meaningful gain. Check randomisation and tracking, and plan a follow-up before a broad launch.”

#### <font color='#c2410c'>Logic Explanation</font>

The note relies on the sample sizes stated in the test, distinguishes the observed difference from the uncertain population effect, and makes a bounded recommendation. Applicability is limited to the eligible customers, time, outcome definition, and conditions studied. A wider rollout may behave differently.

> <font color='green'>**Result**</font> The manager gets an estimate, its uncertainty, the relevant population and a next action.

### <font color='green'>Extending it: Missing information</font>

If tracking excluded some purchases differently across variants, the reported contrast might be biased. State this as a possible limitation until checked; do not claim a defect without evidence. Report the sample sizes and outcome window alongside the note when sharing it.

### <font color='purple'>Quiz 4</font>

**Question:** Which statement best communicates the result?

**Options:**
- A) B definitely increases purchases by $2$ points everywhere.
- B) There is no effect because the test is not significant.
- C) The p-value is the probability B is harmful.
- D) B was $2$ points higher in the sample; the plausible range includes a decline and a gain.

**Correct Answer:** D

**Explanation:**
- **A)** The observed difference is uncertain and context-specific.
- **B)** Non-significance does not establish no effect.
- **C)** A p-value is not the probability of harm.
- **D)** Correct: it reports the estimate and uncertainty.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

A fair comparison starts with the null and alternative, then examines the observed difference and its uncertainty. Random assignment supports causal interpretation when the design and execution are sound. Communicate remaining limits before deciding.

### <font color='green'>Outcome</font>

| Measure | A | B |
|:--|:-:|:-:|
| Customers | $1{,}000$ | $1{,}000$ |
| Purchases | $100$ | $120$ |
| Observed rate | $10\%$ | $12\%$ |

> <font color='green'>**Therefore,**</font> Do not treat the observed increase as a guaranteed benefit. Check the experiment and plan a follow-up against the minimum worthwhile effect.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: a higher observed rate alone does not prove the message caused improvement.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Frame a test | Specify hypotheses and interpret the p-value under the null. |
| Read A/B results | Compare rates, uncertainty and practical value. |
| Distinguish causation | Consider confounding and the design. |
| Communicate limitations | State the population, estimate, uncertainty and next action. |
| **Practical value** | Avoid costly conclusions that the evidence cannot support. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll to collect learner feedback.
