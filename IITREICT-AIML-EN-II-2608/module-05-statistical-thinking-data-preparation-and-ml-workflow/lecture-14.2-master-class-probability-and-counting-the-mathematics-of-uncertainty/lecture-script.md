# <font color='#1d4ed8'>Lecture Script: Master Class Probability & Counting: The Mathematics of Uncertainty</font>

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Define outcomes and events | Define sample space, event, and probability as a ratio | 15 |
| 2 | Count unions and conditions | Compute P(A∪B) and P(A\|B) manually from a small table or Venn diagram | 20 |
| 3 | Derive Bayes' theorem | Derive Bayes' Theorem from the definition of conditional probability — no shortcuts | 20 |
| 4 | Interpret a positive test | Work through a complete Bayes' example numerically (e.g., if 1% of population has disease, test is 90% accurate — what is P(disease \| positive test)?)<br>Explain in plain language why conditional probability is different from joint probability | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Keep definitions brief; allow learners time to reconstruct the derivation and explain the denominator in the final example.

---

## <font color='blue'>Scenario</font>

Imagine a health information message in a Tata-style employee benefits app. The message describes an invented screening example for teaching, using a hypothetical population of $10{,}000$ people. A positive result is a flag for follow-up, not a diagnosis.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; the population, disease and test figures are invented for teaching and are not claims about the company.

---

## <font color='blue'>Problem Statement</font>

A reader sees a positive result and assumes it means a $90\%$ chance of having the condition. That mistake could cause unnecessary alarm. The message needs a clear explanation of what the result actually tells the reader.

> <font color='purple'>**Among people who test positive, what fraction have the condition?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Is the answer necessarily $90\%$?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

| Term | Meaning |
|:--|:--|
| $S$ | Sample space: all possible outcomes of the selection. |
| $A$, $B$ | Events: subsets of $S$. |
| $A\cap B$, $A\cup B$ | Both events; at least one event. |
| $P(A\mid B)$ | Probability of $A$ among outcomes in $B$, when $P(B)>0$. |

For equally likely outcomes, $P(A)=\frac{|A|}{|S|}$. Also, $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ and $P(A\mid B)=\frac{P(A\cap B)}{P(B)}$ for $P(B)>0$.

---

## <font color='blue'>How: Walking Through the screening message</font>

```mermaid
flowchart LR
    A["Topic 1<br>Outcomes and events"] --> B["Topic 2<br>Union and condition"]
    B --> C["Topic 3<br>Derive Bayes"]
    C --> D["Topic 4<br>Positive test"]
    D --> E["Closing<br>Explain the result"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Outcomes and events</font> `15 min`

> <font color='purple'>**What are we selecting from before we count a result?**</font>

### <font color='green'>Example: A small screening table</font>

Select one person uniformly at random from this invented group of $20$. Each individual is a possible outcome in sample space $S$. Let $D$ mean the person has the condition, and $+$ mean the test is positive.

| | Positive $+$ | Negative $-$ | Total |
|:--|--:|--:|--:|
| Condition $D$ | $2$ | $2$ | $4$ |
| No condition $D^c$ | $3$ | $13$ | $16$ |
| Total | $5$ | $15$ | $20$ |

> <font color='purple'>**What is the probability of selecting someone with the condition?**</font>

$$\boxed{P(D)=\frac{|D|}{|S|}=\frac{4}{20}=0.20}$$

#### <font color='#c2410c'>Logic Explanation</font>

- An event is a subset of the possible outcomes. Here $D$ contains the $4$ people with the condition.
- The ratio counts favorable individuals over all $20$ equally likely individuals. A ratio of outcome counts is not generally valid for outcomes with unequal chances.

> <font color='green'>**Result**</font> One randomly selected person has a $20\%$ chance of being in $D$ in this small group.

<p align="center"><img src="images/01_small_group.png" alt="Small group of 20: 4 with the condition and 16 without it." width="900"></p>

### <font color='green'>Extending it: Count positive results</font>

> <font color='purple'>**What is $P(+)$?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. The positive column contains $5$ people, so the answer is $5/20=0.25$.

#### <font color='#c2410c'>Logic Explanation</font>

The event $+$ includes people with and without the condition. Divide its $5$ members by the full sample of $20$.

> <font color='green'>**Result**</font> The probability of a positive result in this group is $25\%$.

### <font color='purple'>Quiz 1</font>

**Question:** For a uniformly selected person, which is an event in this example?

**Options:**
- A) The set of people who test positive.
- B) Only the number $20$.
- C) The probability formula by itself.
- D) The ratio $5/20$.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: it is a subset of the sample space.
- **B)** The number counts outcomes; it is not a set of outcomes.
- **C)** A formula calculates a probability; it is not an event.
- **D)** This ratio is a probability, not a set of outcomes.

---

## <font color='blue'>Topic 2: Union and conditional probability</font> `20 min`

> <font color='purple'>**How do we count people in either event without counting anyone twice?**</font>

### <font color='green'>Example: Either condition or positive result</font>

> <font color='purple'>**What is $P(D\cup +)$ in the same table?**</font>

$$\boxed{P(D\cup +)=P(D)+P(+)-P(D\cap +)=\frac{4+5-2}{20}=\frac{7}{20}=0.35}$$

#### <font color='#c2410c'>Logic Explanation</font>

The $2$ people in both events appear in both margins, so subtract that overlap once. Equivalently, count $2+2+3=7$ in the three relevant cells.

> <font color='green'>**Result**</font> A randomly selected person has a $35\%$ chance of having the condition, testing positive, or both.

<p align="center"><img src="images/02_union_cells.png" alt="Union includes 2 with condition and positive, 2 with condition and negative, and 3 without condition and positive." width="900"></p>

### <font color='green'>Extending it: Restrict the denominator</font>

> <font color='purple'>**Among positive results, what fraction have the condition?**</font>

$$\boxed{P(D\mid +)=\frac{P(D\cap +)}{P(+)}=\frac{2/20}{5/20}=\frac{2}{5}=0.40}$$

#### <font color='#c2410c'>Logic Explanation</font>

The condition after the bar restricts attention to the $5$ positive results. Of those, $2$ have the condition. The denominator must be nonzero.

> <font color='green'>**Result**</font> In this small group, $40\%$ of positive results belong to people with the condition.

> <font color='#b45309'>**Common mistake**</font> Using $20$ as the denominator answers the joint question, not the question restricted to positives.

### <font color='purple'>Quiz 2</font>

**Question:** In the small table, what is $P(D\cup +)$?

**Options:**
- A) $9/20$
- B) $7/20$
- C) $2/5$
- D) $2/20$

**Correct Answer:** B

**Explanation:**
- **A)** Adding margins without subtracting the overlap counts $2$ people twice.
- **B)** Correct: $(4+5-2)/20=7/20$.
- **C)** This is the conditional probability $P(D\mid +)$.
- **D)** This is the joint probability $P(D\cap +)$.

---

## <font color='blue'>Topic 3: Derive Bayes' theorem</font> `20 min`

> <font color='purple'>**Can the same overlap be expressed from either direction?**</font>

### <font color='green'>Example: Start with conditional definitions</font>

> <font color='purple'>**How can we obtain $P(D\mid +)$ from $P(+\mid D)$?**</font>

For $P(D)>0$ and $P(+)>0$, start with both definitions and use the fact that the intersection is the same set in either order:

$$P(D\mid +)=\frac{P(D\cap +)}{P(+)}\quad\Rightarrow\quad P(D\cap +)=P(D\mid +)P(+)$$

$$P(+\mid D)=\frac{P(+\cap D)}{P(D)}\quad\Rightarrow\quad P(D\cap +)=P(+\mid D)P(D)$$

Equate the right sides, then divide by $P(+)$:

$$P(D\mid +)P(+)=P(+\mid D)P(D)$$

$$\boxed{P(D\mid +)=\frac{P(+\mid D)P(D)}{P(+)}}$$

#### <font color='#c2410c'>Logic Explanation</font>

The numerator is the probability of the shared overlap. The denominator makes the positive-result group the new reference group. No independence assumption is needed.

> <font color='green'>**Result**</font> Bayes' theorem reverses the condition by expressing both probabilities through their shared intersection.

### <font color='green'>Extending it: Find the whole positive group</font>

> <font color='purple'>**How can we calculate $P(+)$ if we know rates within each condition group?**</font>

The disjoint groups $D$ and $D^c$ cover everyone, so

$$P(+)=P(+\cap D)+P(+\cap D^c)=P(+\mid D)P(D)+P(+\mid D^c)P(D^c).$$

#### <font color='#c2410c'>Logic Explanation</font>

Add positives from people with the condition and positives from people without it; each person belongs to exactly one of those groups.

> <font color='green'>**Result**</font> The denominator counts both sources of positive results.

### <font color='purple'>Quiz 3</font>

**Question:** Which expression equals $P(D\cap +)$ when $P(D)>0$?

**Options:**
- A) $P(+\mid D)+P(D)$
- B) $P(D\mid +)$
- C) $P(+\mid D)P(D)$
- D) $P(+)/P(D)$

**Correct Answer:** C

**Explanation:**
- **A)** Adding does not reconstruct the intersection.
- **B)** This is a conditional probability with a different denominator.
- **C)** Correct: multiply the conditional definition by $P(D)$.
- **D)** This ratio is not the intersection formula.

---

## <font color='blue'>Topic 4: Interpret a positive test</font> `25 min`

> <font color='purple'>**What changes when the condition is rare?**</font>

### <font color='green'>Example: A complete numerical calculation</font>

The phrase “$90\%$ accurate” alone does not tell us both kinds of error. For this invented example, explicitly assume $P(+\mid D)=0.90$ (sensitivity) and $P(-\mid D^c)=0.90$ (specificity), with $P(D)=0.01$. Thus $P(+\mid D^c)=0.10$ and $P(D^c)=0.99$.

In a hypothetical $10{,}000$ people, apply these rates to obtain:

| | Positive $+$ | Negative $-$ | Total |
|:--|--:|--:|--:|
| Condition $D$ | $90$ | $10$ | $100$ |
| No condition $D^c$ | $990$ | $8{,}910$ | $9{,}900$ |
| Total | $1{,}080$ | $8{,}920$ | $10{,}000$ |

> <font color='purple'>**What fraction of positive results come from people with the condition?**</font>

$$P(+)=0.90(0.01)+0.10(0.99)=0.108$$

$$\boxed{P(D\mid +)=\frac{0.90(0.01)}{0.108}=\frac{90}{1080}=\frac{1}{12}\approx 0.0833=8.33\%}$$

#### <font color='#c2410c'>Logic Explanation</font>

Of the $100$ people with the condition, $90$ test positive. Of the $9{,}900$ without it, $990$ test positive. The relevant group has $1{,}080$ positive results, not just the $90$ true positives. These are expected counts under the assumptions, not observations or medical advice.

> <font color='green'>**Result**</font> Under these assumptions, about $8.33\%$ of positive results are from people with the condition; a positive result alone does not establish a diagnosis.

<p align="center"><img src="images/03_positive_sources.png" alt="In the hypothetical population, 90 positive results are from people with the condition and 990 from people without it." width="900"></p>

### <font color='green'>Extending it: Joint versus conditional</font>

> <font color='purple'>**How is “has the condition and tests positive” different from “has the condition given a positive test”?**</font>

$$P(D\cap +)=\frac{90}{10{,}000}=0.009=0.9\%,\qquad P(D\mid +)=\frac{90}{1{,}080}\approx 8.33\%.$$

#### <font color='#c2410c'>Logic Explanation</font>

Both use the same $90$ people in the numerator. The joint probability asks about everyone in the population; the conditional probability asks only about those with positive results. Changing the reference group changes the denominator.

> <font color='green'>**Result**</font> The joint probability is $0.9\%$ of everyone, while the conditional probability is about $8.33\%$ of positives.

<p align="center"><img src="images/04_reference_groups.png" alt="Reference groups for the same 90 people: all 10,000 people and the 1,080 positive results." width="900"></p>

### <font color='green'>Extending it: Change specificity</font>

> <font color='purple'>**If specificity becomes $99\%$, with prevalence and sensitivity unchanged, what happens?**</font>

$$P(D\mid +)=\frac{0.90(0.01)}{0.90(0.01)+0.01(0.99)}=\frac{90}{90+99}=\frac{10}{21}\approx 47.62\%.$$

#### <font color='#c2410c'>Logic Explanation</font>

There are still $90$ true positives per $10{,}000$, but only $99$ false positives. The smaller positive group raises the fraction with the condition.

> <font color='green'>**Result**</font> With these changed assumptions the conditional probability rises to about $47.62\%$.

### <font color='purple'>Quiz 4</font>

**Question:** In the original $10{,}000$-person example, which expression answers “among positive results, what fraction have the condition?”

**Options:**
- A) $90/10{,}000$
- B) $90/100$
- C) $990/1{,}080$
- D) $90/1{,}080$

**Correct Answer:** D

**Explanation:**
- **A)** This is the joint fraction of the entire population.
- **B)** This is the fraction testing positive among people with the condition.
- **C)** This is the fraction without the condition among positive results.
- **D)** Correct: $90$ true positives divided by $1{,}080$ total positives.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. What is the sample space and which event do we count?**</font>

Select one person from the hypothetical $10{,}000$; the event $+$ contains the $1{,}080$ positive results.

> <font color='purple'>**2. How do the overlap and its denominator answer the message?**</font>

The union rule avoids double counting, and the conditional definition restricts the denominator to positives. The derivation expresses the overlap as $P(+\mid D)P(D)$, so $P(D\mid +)=90/1{,}080\approx 8.33\%$.

### <font color='green'>Outcome</font>

| | Joint: condition and positive | Conditional: condition given positive |
|:--|:-:|:-:|
| Reference group | All $10{,}000$ people | All $1{,}080$ positives |
| Fraction | $90/10{,}000=0.9\%$ | $90/1{,}080\approx 8.33\%$ |

> <font color='green'>**Therefore,**</font> The message should say that under the stated prevalence, sensitivity and specificity assumptions, about $8.33\%$ of positives have the condition. It should distinguish a screening result from a diagnosis.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the answer is not necessarily $90\%$; the reference group and both error rates matter.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Sample space, event and ratio | Count event outcomes over equally likely outcomes in the sample space. |
| Union and conditional probability | Subtract overlap once for a union; restrict the denominator for a condition. |
| Bayes' derivation | Equate two expressions for the same intersection. |
| Numerical Bayes example | Add true and false positives before finding the positive-group fraction. |
| Joint versus conditional | The numerator can match while the reference group differs. |
| **Practical value** | State the assumptions and reference group when explaining uncertain results. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
