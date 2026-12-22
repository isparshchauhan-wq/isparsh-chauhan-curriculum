# <font color='#1d4ed8'>Lecture Script: Sampling and Estimation</font>

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Sampling | Explain why samples can mislead and how uncertainty arises | 25 |
| 2 | Estimation | Distinguish population from sample, and parameter from estimate | 25 |
| 3 | Reliability | Reason about the reliability of an insight from sample size and variability | 35 |
| 4 | Uncertainty | Communicate uncertainty honestly in reported numbers | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend extra time comparing sample size, variability and selection in Topic 3; keep the definitions in Topic 2 concise.

## <font color='blue'>Scenario</font>

At a Swiggy-style delivery app, a manager wants to describe delivery times across all orders in one city on a particular day. The team can inspect only some orders before making a report.

> <font color="red">**🎯 Instructor Note**</font> Swiggy is framing only; all counts and times below are invented for teaching and do not describe its operations. The numbers are written in this document.

## <font color='blue'>Problem Statement</font>

The manager looks at a few quick deliveries and tells customers that every delivery takes about the same time. A customer then waits much longer than expected.

> <font color='purple'>**How can the team describe delivery time without hiding what its sample cannot tell it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Does a large sample always make a report trustworthy?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Idea | Meaning |
|:--|:--|
| Population | All orders in the city on the specified day. |
| Sample | The orders selected for inspection from that population. |
| Parameter $\mu$ | The population's true mean delivery time. |
| Estimate $\bar{x}$ | A sample-based value used to estimate the parameter. |
| Variability | How much delivery times differ from one another. |

$$\boxed{\bar{x}=\frac{x_1+x_2+\cdots+x_n}{n}}$$

Here $x_i$ is one sampled delivery time and $n$ is the sample size. An estimate is not automatically the true population value.

## <font color='blue'>How: Walking Through the Delivery Report</font>

```mermaid
flowchart LR
    A["Topic 1: Sampling"] --> B["Topic 2: Estimation"]
    B --> C["Topic 3: Reliability"]
    C --> D["Topic 4: Uncertainty"]
    D --> E["Closing: Report"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

## <font color='blue'>Topic 1: Sampling</font> `25 min`

> <font color='purple'>**Can a few quick deliveries represent the whole day?**</font>

### <font color='green'>Example: Two ways to choose orders</font>

Suppose the city has $100$ orders: $50$ at lunch and $50$ at dinner. The team selects $10$ lunch orders because those records are easiest to reach. The result does not include dinner. It may mislead about the full day if dinner times differ.

#### <font color='#c2410c'>Logic Explanation</font>

A sample is a subset. **Selection bias** can arise when selection systematically favours certain orders. **Sampling variability** is the difference among results that could occur when different random samples are drawn, even with a sound selection process. Neither effect tells us the direction or size of the actual error without more information.

> <font color='green'>**Result**</font> The chosen orders do not establish the full-day mean.

### <font color='green'>Extending it: Random selection</font>

Imagine selecting $10$ orders uniformly at random from all $100$, without replacement. Every order has the same selection chance, $10/100=10\%$. Different random selections can still have different means, and a small sample can happen to miss dinner entirely.

> <font color="red">**🎯 Instructor Note**</font> Ask learners to explain why random does not mean perfectly representative in every draw. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 1</font>

**Question:** What is a concern with selecting only convenient lunch orders to describe the full day?

**Options:**
- A) Dinner orders are excluded and may differ.
- B) The sample necessarily equals the population.
- C) Every random sample has the same mean.
- D) The population changes into a sample.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the selection excludes a relevant group.
- **B)** The selected subset is smaller than the population.
- **C)** Random sample means can vary.
- **D)** Selection does not redefine the population.

## <font color='blue'>Topic 2: Estimation</font> `25 min`

> <font color='purple'>**If selections can differ, which value are we trying to learn?**</font>

### <font color='green'>Example: Mean of the selected orders</font>

Consider a separate illustrative random sample of $4$ orders, taking $20$, $30$, $40$ and $50$ minutes. Its sample mean is

$$\bar{x}=\frac{20+30+40+50}{4}=35\text{ minutes}.$$

#### <font color='#c2410c'>Logic Explanation</font>

The population is all $100$ orders that day; the sample is these $4$. The parameter $\mu$ is the mean over all $100$, unknown to the team. The estimate $\bar{x}=35$ minutes is calculated from the sample. It is a plausible summary of that sample, not proof that $\mu=35$.

> <font color='green'>**Result**</font> The sample mean is an estimate of the population mean.

### <font color='green'>Extending it: Another sample</font>

A different possible sample has times $20,20,30,50$ minutes and mean $(20+20+30+50)/4=30$ minutes. The estimate changes with the sample; the fixed day's population mean does not.

> <font color='#b45309'>**Common mistake**</font> Do not call the sample mean the population parameter just because both are measured in minutes.

### <font color='purple'>Quiz 2</font>

**Question:** Which quantity is a parameter in this scenario?

**Options:**
- A) The mean of the four selected orders.
- B) The mean of all orders in the city that day.
- C) One selected delivery time.
- D) The number of selected orders.

**Correct Answer:** B

**Explanation:**
- **A)** This is a sample statistic and estimate.
- **B)** Correct: it describes the full defined population.
- **C)** This is an individual observation.
- **D)** This is the sample size.

## <font color='blue'>Topic 3: Reliability</font> `35 min`

> <font color='purple'>**How much trust should we place in the estimate of $35$ minutes?**</font>

### <font color='green'>Example: Sample size</font>

Under independent random sampling from a stable population with standard deviation $\sigma$, the standard error of the sample mean is

$$\boxed{\operatorname{SE}(\bar{x})=\frac{\sigma}{\sqrt{n}}}.$$

Standard error describes the spread of sample means across repeated samples, not the spread of individual delivery times. For illustration, assume $\sigma=20$ minutes and independent draws. For $n=4$, the standard error is $20/\sqrt{4}=10$ minutes; for $n=16$, it is $20/\sqrt{16}=5$ minutes. Four times the sample size halves this standard error, under these assumptions.

#### <font color='#c2410c'>Logic Explanation</font>

For a finite population sampled without replacement, draws are not independent; the finite-population correction can matter. Here the comparison is an idealised independent-draw illustration, not a precision calculation for our $100$ orders.

> <font color='green'>**Result**</font> More independent observations reduce sampling variation, with diminishing returns.

### <font color='green'>Extending it: Variability</font>

With the same independent-draw assumptions and $n=16$, if $\sigma=40$ minutes instead, the standard error is $40/4=10$ minutes. Greater variability makes the mean less precise at the same sample size.

### <font color='green'>Extending it: Selection quality</font>

Even $80$ convenient lunch orders drawn from a larger, different day would not necessarily represent dinner. More observations do not fix systematic exclusion. In our actual $100$-order scenario there are only $50$ lunch orders, so $80$ distinct lunch orders cannot be selected; the larger day is only a thought experiment.

> <font color="red">**🎯 Instructor Note**</font> Ask learners to compare size, variability and coverage before accepting a claim. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 3</font>

**Question:** Under the independent-draw model with unchanged variability, what happens to standard error when sample size rises from $4$ to $16$?

**Options:**
- A) It quadruples.
- B) It remains unchanged.
- C) It halves.
- D) It becomes zero.

**Correct Answer:** C

**Explanation:**
- **A)** The square root of sample size is in the denominator.
- **B)** The denominator doubles.
- **C)** Correct: $\sqrt{16}/\sqrt{4}=2$.
- **D)** A finite sample does not force sampling variation to zero.

## <font color='blue'>Topic 4: Uncertainty</font> `25 min`

> <font color='purple'>**How should the team report the $35$-minute estimate?**</font>

### <font color='green'>Example: A careful report</font>

“Among four randomly selected orders from the city's specified day, the mean was $35$ minutes. This small sample may not represent all orders; individual times ranged from $20$ to $50$ minutes. We need a larger, well-selected sample before making a precise full-day claim.”

#### <font color='#c2410c'>Logic Explanation</font>

The report gives the quantity, units, sample size, selection and population scope. The observed range describes these four deliveries; it is neither a confidence interval for the mean nor a guarantee for future orders. No numerical margin of error has been established for this sample.

> <font color='green'>**Result**</font> A useful report gives the estimate and its limitations together.

### <font color='green'>Extending it: A misleading headline</font>

Replace “All deliveries take $35$ minutes” with the careful report. Even a true population mean would not imply that every individual delivery equals that mean. The four observed values already differ.

> <font color="red">**🎯 Instructor Note**</font> Ask learners to rewrite the headline with a sample size and a limitation. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 4</font>

**Question:** Which statement best reports the four-order example?

**Options:**
- A) Every delivery takes exactly $35$ minutes.
- B) The full-day mean is definitely $35$ minutes.
- C) The observed range is a guaranteed interval for all future orders.
- D) The sample mean is $35$ minutes from four orders; the full-day mean remains uncertain.

**Correct Answer:** D

**Explanation:**
- **A)** Individual observed times differ.
- **B)** A sample estimate need not equal the parameter.
- **C)** The sample range gives no such guarantee.
- **D)** Correct: it states the estimate, size and limitation.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. What did selection tell us?**</font>

Lunch-only selection can miss an important part of the day. Random selection helps address systematic selection, though a particular sample still varies.

> <font color='purple'>**2. What can we say about the $35$ minutes?**</font>

It is the mean of the four selected times, an estimate of the full-day mean. The individual observed times range from $20$ to $50$ minutes.

### <font color='green'>Outcome</font>

| | Convenient lunch sample | Four-order random sample |
|:--|:--|:--|
| Coverage | Dinner excluded | Selected from the defined day's orders |
| Claim | Full-day mean cannot be inferred from selection alone | Estimate is $35$ minutes; precision remains uncertain |

> <font color='green'>**Therefore,**</font> report the estimate with its sample and limitations; gather a larger, well-selected sample before making a precise full-day claim.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, a large sample alone does not fix systematic exclusion. Discuss both coverage and sampling variation.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Samples and uncertainty | Selection can exclude groups; random samples can differ by chance. |
| Population and estimates | A parameter describes the population; a sample statistic estimates it. |
| Reliability | Sample size and variability affect precision under stated assumptions; coverage matters too. |
| Honest reporting | Include units, scope, selection, size and limitations. |
| **Practical value** | Readers can judge whether a delivery-time claim is supported. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
