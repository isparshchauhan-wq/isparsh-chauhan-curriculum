# <font color='#1d4ed8'>Lecture Script: Probability and Distributions</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Count uncertain outcomes | Reason about uncertainty with basic and conditional probability | 30 |
| 2 | Read distributions | Read discrete and continuous distributions in real datasets | 30 |
| 3 | Recognise common distributions | Recognise common distributions and where they appear in practice | 25 |
| 4 | Interpret model confidence | Connect probability to how models express confidence | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on changing denominators and interpreting area; keep distribution names and confidence examples practical.

## <font color='blue'>Scenario</font>

A Swiggy-style delivery team must choose a promise. A small review of $100$ completed orders gives the following counts, invented for teaching:

| Route | At most 30 minutes | Over 30 minutes | Total |
|:--|--:|--:|--:|
| Near | 54 | 6 | 60 |
| Far | 24 | 16 | 40 |
| Total | 78 | 22 | 100 |

> <font color="red">**🎯 Instructor Note**</font> This company is framing only; these are invented teaching numbers, not claims about its operations. Counts describe this review, not all future orders.

## <font color='blue'>Problem Statement</font>

A customer was promised delivery within half an hour because the team treated every route as equally likely to be quick. The order arrived late and the customer missed a meeting.

> <font color='purple'>**How can the team describe delivery uncertainty and choose a more honest promise?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Is the overall on-time fraction enough to describe a far-route order?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Term | Meaning |
|:--|:--|
| Event | A set of outcomes, such as arrival within $30$ minutes. |
| Probability | A number from $0$ to $1$ describing the chance of an event under a specified model. |
| Conditional probability | Chance of an event within a specified group: $P(A\mid B)=P(A\cap B)/P(B)$ when $P(B)>0$. |
| Distribution | How probability or observed frequency is spread across possible values. |
| Model score | A model's stated probability, whose reliability should be checked against outcomes. |

## <font color='blue'>How: Walking Through the delivery promise</font>

```mermaid
flowchart LR
    A["Topic 1: probability"] --> B["Topic 2: distributions"]
    B --> C["Topic 3: common distributions"]
    C --> D["Topic 4: model confidence"]
    D --> E["Closing: promise"]
```

## <font color='blue'>Topic 1: Probability and conditional probability</font> `30 min`

> <font color='purple'>**What can the review tell us about a randomly selected order?**</font>

### <font color='green'>Example: Overall and route-specific chances</font>

Choose one of the $100$ reviewed orders uniformly at random. Let $A$ mean arrival within $30$ minutes and $F$ mean far route. An empirical fraction is the count of matching orders divided by the count in the relevant group.

$$\boxed{P(A\mid F)=\frac{P(A\cap F)}{P(F)}=\frac{24/100}{40/100}=0.60}$$

#### <font color='#c2410c'>Logic Explanation</font>

Overall, $P(A)=78/100=0.78$. Among far orders, only the $40$ far orders are eligible, and $24$ qualify. The intersection is $P(A\cap F)=24/100=0.24$, not $0.60$.

> <font color='green'>**Result**</font> In this review, $60\%$ of far orders arrived within $30$ minutes, compared with $78\%$ overall.

### <font color='green'>Extending it: Change the condition</font>

> <font color='purple'>**Among near orders, what fraction arrived within $30$ minutes?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expected: $54/60=0.90$.

#### <font color='#c2410c'>Logic Explanation</font>

The near-route denominator is $60$, giving $P(A\mid N)=0.90$. The complement among far orders is $P(A^c\mid F)=16/40=0.40$. A conditional probability with an empty conditioning group is undefined.

> <font color='green'>**Result**</font> Route changes the fraction in this review; association alone does not establish why.

### <font color='purple'>Quiz 1</font>

**Question:** Among reviewed far orders, what fraction took over $30$ minutes?

**Options:**
- A) $16/40$
- B) $16/100$
- C) $24/40$
- D) $22/100$

**Correct Answer:** A

**Explanation:**
- **A)** Correct: $16$ of $40$ far orders.
- **B)** This is the joint fraction of all orders.
- **C)** This is the far-route on-time fraction.
- **D)** This is the overall late fraction.

## <font color='blue'>Topic 2: Reading distributions</font> `30 min`

> <font color='purple'>**What does a single on-time fraction leave out about delivery times?**</font>

### <font color='green'>Example: Counts and measurements</font>

A discrete variable takes separate countable values; a continuous measurement can take values across an interval. Suppose the same $100$ reviewed orders have the following time bins, with no order taking exactly $30$ minutes:

| Minutes | $[0,20)$ | $[20,30)$ | $[30,40)$ | $[40,60]$ |
|:--|--:|--:|--:|--:|
| Orders | 10 | 68 | 12 | 10 |

#### <font color='#c2410c'>Logic Explanation</font>

The count in each bin is discrete; underlying time is treated as continuous. The fraction below $30$ is $(10+68)/100=0.78$. With no observations exactly at $30$, this agrees with the at-most-$30$ total in the route table. In actual datasets check units, bin boundaries, missing values and the sample's representativeness before comparing fractions.

> <font color='green'>**Result**</font> A distribution shows where times accumulate, while bins hide individual values.

### <font color='green'>Extending it: Read a real dataset</font>

The [published Iris dataset summary](https://lmacakova.github.io/notebooks/iris_analysis.html) describes $150$ measured flowers. This is a separate real dataset, not delivery data. Its three species each have $50$ observations. If $X$ is the number of flowers in a species selected uniformly from the three species, the observed distribution has $P(X=50)=3/3=1$; the possible count is discrete. This equal count reflects this dataset's composition, not the prevalence of species in nature.

The same summary reports sepal lengths in centimetres: minimum $4.3$, first quartile $5.1$, median $5.8$, third quartile $6.4$, and maximum $7.9$. Length is a continuous measurement even though recorded values are rounded. Roughly the middle half of these observations lies between $5.1$ and $6.4$ cm; quartiles summarise the spread but do not reveal its full shape. Measurement precision and sampling limit what can be inferred beyond these flowers.

> <font color='green'>**Result**</font> Read discrete frequencies and continuous measurement summaries with their units and sampling context.

### <font color='green'>Extending it: Density and area</font>

> <font color='purple'>**If a continuous time is uniform from $0$ to $60$ minutes, what is the chance it falls between $20$ and $30$?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

For this hypothetical model the density is $1/60$ per minute. Probability is area: $(30-20)(1/60)=1/6$. A density is not itself a probability; probability at exactly one time is $0$ in a continuous model. A rounded observed time can nevertheless repeat.

> <font color='green'>**Result**</font> Interval width as well as density determines probability.

### <font color='purple'>Quiz 2</font>

**Question:** In the table, what fraction of orders took at least $30$ minutes?

**Options:**
- A) $0.12$
- B) $0.22$
- C) $0.78$
- D) $0.10$

**Correct Answer:** B

**Explanation:**
- **A)** This omits the last bin.
- **B)** Correct: $(12+10)/100=0.22$.
- **C)** This counts times below $30$.
- **D)** This includes only the last bin.

## <font color='blue'>Topic 3: Common distributions</font> `25 min`

> <font color='purple'>**Which probability models might describe the quantities we have seen?**</font>

### <font color='green'>Example: Bernoulli and binomial</font>

A Bernoulli variable represents one yes/no outcome, for example whether a far order is on time. Suppose a model assigns $p=0.60$ to each of two independent far orders. Their count of on-time orders is binomial with $n=2$ and $p=0.60$.

$$\boxed{P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}}$$

#### <font color='#c2410c'>Logic Explanation</font>

For $k=2$, $P(X=2)=0.60^2=0.36$. For exactly one on-time order there are two possible orders of outcomes, so $P(X=1)=2(0.60)(0.40)=0.48$. The remaining probability $P(X=0)=0.16$ makes the total $1$.

> <font color='green'>**Result**</font> A binomial model counts successes under a fixed number of independent trials with a common success probability. Shared traffic may violate independence.

### <font color='green'>Extending it: Other shapes</font>

A Poisson model can describe counts of arrivals in a fixed interval when its constant-rate and independence assumptions are plausible. A normal distribution is continuous and symmetric around its mean; it may approximate some measurements, but can assign positive probability to negative times. Inspect data and domain constraints before choosing either model. A long right tail of delivery times may make a symmetric normal model a poor fit.

> <font color='green'>**Result**</font> Choose a distribution for the variable and its assumptions, not its familiar name alone.

### <font color='purple'>Quiz 3</font>

**Question:** Under the two independent far-order model above, what is the chance exactly one arrives within $30$ minutes?

**Options:**
- A) $0.36$
- B) $0.24$
- C) $0.48$
- D) $0.60$

**Correct Answer:** C

**Explanation:**
- **A)** Both orders are on time.
- **B)** This counts only one ordering.
- **C)** Correct: two orderings each have probability $0.24$.
- **D)** This is the probability for one specified order.

## <font color='blue'>Topic 4: Probability and model confidence</font> `25 min`

> <font color='purple'>**How should a model's predicted probability guide a promise?**</font>

### <font color='green'>Example: Scores and outcomes</font>

Suppose a model assigns $0.80$ probability of arrival within $30$ minutes to each of $50$ reviewed orders; $40$ actually arrive within that time. The observed fraction is $40/50=0.80$.

#### <font color='#c2410c'>Logic Explanation</font>

This group is consistent with calibration at this score: approximately $80\%$ of cases assigned $0.80$ should occur over many comparable cases. One group matching does not establish overall calibration, future performance, or certainty about any single order. Scores describe a model's assessment, not a guarantee.

> <font color='green'>**Result**</font> Compare predicted probabilities with outcomes on independent, representative data before trusting confidence.

### <font color='green'>Extending it: A decision has costs</font>

If a late delivery is expensive for a customer, the team may require stronger evidence before promising $30$ minutes. A threshold is a decision rule, not a change in the underlying probability. Check calibration by route as well as overall: a good overall average can hide subgroup errors.

> <font color='green'>**Result**</font> An honest promise combines a reliable probability with the consequences of being wrong.

### <font color='purple'>Quiz 4</font>

**Question:** What does a well-calibrated $0.80$ score mean for many comparable orders assigned that score?

**Options:**
- A) Every order arrives on time.
- B) Exactly $80\%$ must arrive on time in every small group.
- C) The model is correct on every route.
- D) About $80\%$ arrive on time in the long run under comparable conditions.

**Correct Answer:** D

**Explanation:**
- **A)** A probability below $1$ is not a guarantee.
- **B)** Small groups can vary.
- **C)** Overall calibration does not prove subgroup calibration.
- **D)** Correct: this is the calibration interpretation.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The poll answer is no: the far-route fraction in this review differs from the overall fraction. The observed distribution describes variation; a binomial model adds assumptions; a model score needs calibration evidence before it supports a promise.

### <font color='green'>Outcome</font>

| Measure | All routes | Far routes |
|:--|--:|--:|
| Reviewed orders | $100$ | $40$ |
| Within $30$ minutes | $78\%$ | $60\%$ |

> <font color='green'>**Therefore,**</font> Show route-specific uncertainty and consider a longer promise for far orders, after collecting representative evidence; the trade-off is a less attractive promise against fewer missed expectations.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll answer and emphasise that this small invented review is not a future guarantee.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Basic and conditional probability | Change the denominator when the condition changes. |
| Discrete and continuous distributions | Counts and interval areas answer different questions. |
| Common distributions | Match the model and assumptions to the variable. |
| Model confidence | Check calibration and subgroup performance. |
| **Practical value** | Communicate uncertainty before making a promise. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.
