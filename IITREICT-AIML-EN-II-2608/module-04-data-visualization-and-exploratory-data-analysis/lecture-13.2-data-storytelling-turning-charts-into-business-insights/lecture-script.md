# <font color='#1d4ed8'>Lecture Script: Data Storytelling: Turning Charts into Business Insights</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Read a chart as an insight | Turn a chart into a clear business insight | 30 |
| 2 | Build a stakeholder narrative | Structure a short visual narrative for a stakeholder | 25 |
| 3 | Make the visual trustworthy | Avoid misleading or cluttered visuals | 25 |
| 4 | Make a recommendation | Present a finding with a recommendation | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on the evidence-to-insight distinction and the recommendation practice; keep the narrative ordering exercise moving.

---

## <font color='blue'>Scenario</font>

A BigBasket-style grocery app has a regional operations manager choosing where to investigate late deliveries. A reporting analyst has a small monthly summary and five minutes to explain it. The manager can authorize a limited investigation, but the summary does not identify why delays occur.

> <font color="red">**🎯 Instructor Note**</font> The company is only a familiar setting; all figures below are invented for teaching and make no claim about the company. The summary is included in this document.

---

## <font color='blue'>Problem Statement</font>

The analyst previously showed a crowded chart without saying which area needed attention. The manager left without a clear action, and the team did not investigate the delays.

> <font color='purple'>**How can the analyst show the manager where to investigate and recommend a sensible next action?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should the team immediately conclude that staffing caused the delays?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Comparison, rate, context | Describe a measured difference and its business meaning. |
| 2 | Audience, sequence, chart selection | Order evidence around a stakeholder's decision. |
| 3 | Scales, labels, visual emphasis | Make the comparison readable and fair. |
| 4 | Finding, action, uncertainty | Make a bounded recommendation and a follow-up measure. |

---

## <font color='blue'>How: Walking Through the delivery decision</font>

```mermaid
flowchart LR
    A["Topic 1<br>Read the evidence"] --> B["Topic 2<br>Order the story"]
    B --> C["Topic 3<br>Clarify the visual"]
    C --> D["Topic 4<br>Recommend an investigation"]
    D --> E["Closing<br>Decide what to do"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: From chart to business insight</font> `30 min`

> <font color='purple'>**What can the delivery summary actually tell the manager?**</font>

### <font color='green'>Example: Compare late-delivery rates</font>

A delivery is late when it arrives after its promised window. The reporting period is one invented month, and each delivery belongs to one region. The following chart compares the regional rates; both bars start at zero.

<p align="center"><img src="images/01_regional_rates.png" alt="Zero-based bars: North 10 percent, 20 of 200 deliveries; South 15 percent, 30 of 200." width="900"></p>

> <font color='purple'>**What is the difference, and why might it matter?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

The rate is late deliveries divided by all deliveries in the same region: $\boxed{\text{late rate}=\frac{\text{late deliveries}}{\text{all deliveries}}\times100\%}$. North is $20/200\times100\%=10\%$ and South is $30/200\times100\%=15\%$. The gap is $15\%-10\%=5$ percentage points, not 5%. Relative to North, South's rate is $5/10=50\%$ higher. Both regions have the same denominator here. Ten more South deliveries were late in this sample.

An observation is “South has a 15% late rate.” An insight adds a relevant comparison and implication: “South's late rate is 5 percentage points higher than North's this month, so South is a reasonable place to investigate missed promises.” This is an observed difference, not proof of its cause or a prediction for every month.

> <font color='green'>**Result**</font> The comparison identifies a priority for investigation, with its period and limits attached.

### <font color='green'>Extending it: Separate volume from rate</font>

Suppose another month had 30 late South deliveries out of 300. Its rate would be $10\%$, even though the count of late deliveries stayed at 30. Ask learners to explain why a rate is useful when volumes differ. Give learners 30 seconds to respond in chat.

#### <font color='#c2410c'>Logic Explanation</font>

The denominator puts the count in context. The chart below shows the original month’s counts, not the hypothetical 300-delivery month. Show both count and rate when the manager needs to understand affected deliveries as well as the share affected.

<p align="center"><img src="images/02_late_counts.png" alt="Late delivery counts in the original month: North 20 of 200 and South 30 of 200." width="900"></p>

> <font color='green'>**Result**</font> A count alone does not show the share of deliveries affected.

### <font color='green'>Extending it: Check the claim</font>

A colleague writes, “South is late because it has too few drivers.” Ask learners to rewrite it using only the summary.

> <font color="red">**🎯 Instructor Note**</font> Expected: South's observed late rate is higher; staffing is a possible question, not an established cause.

> <font color='green'>**Result**</font> A sound insight distinguishes observation from explanation.

### <font color='purple'>Quiz 1</font>

**Question:** Which statement is supported by the original summary?

**Options:**
- A) South's rate is 5 percentage points higher than North's in the month shown.
- B) Staffing caused South's delays.
- C) South's rate is 5% of North's rate.
- D) Every South delivery was late.

**Correct Answer:** A

**Explanation:**
- **A)** $15\%-10\%=5$ percentage points.
- **B)** The summary contains no cause.
- **C)** The 5 is a percentage-point gap, not a ratio.
- **D)** 30 of 200 South deliveries were late.

---

## <font color='blue'>Topic 2: Structure a visual narrative</font> `25 min`

> <font color='purple'>**How can the manager see the implication of that difference quickly?**</font>

### <font color='green'>Example: Order the story for the decision</font>

The manager needs to choose an investigation, not review every available measure. Use a short sequence:

| Narrative element | What the manager sees |
|:--|:--|
| Context and decision | “Where should we investigate missed delivery promises this month?” |
| Evidence | A zero-based bar chart comparing the two regional late rates, with counts and the month labelled. |
| Insight | “South's late rate is 5 percentage points higher: 15% versus 10%.” |
| Action and limit | “Investigate South first; the chart does not show the cause.” |

For a comparison of categories, a bar chart makes the regional gap easy to read. For a question about change across months, use a line chart with consistently defined monthly rates and a time axis; one month cannot establish a trend. For parts of a whole, a clearly labelled stacked bar can show composition when the categories are mutually exclusive and sum to the whole. Match the chart to the question and data, not the decoration.

#### <font color='#c2410c'>Logic Explanation</font>

The decision gives the comparison a purpose. The evidence supports the insight, and the action follows while preserving uncertainty. A chart title can state the finding: “South's late rate is 5 percentage points higher this month.”

> <font color='green'>**Result**</font> The manager can follow context, evidence, implication and next action in one short story.

### <font color='green'>Extending it: Change the audience</font>

A dispatch lead asks which delivery windows contribute to the South rate. The existing summary cannot answer that question. Ask learners what additional breakdown and denominator they would request, and which comparison chart could show it.

> <font color="red">**🎯 Instructor Note**</font> Expected: late and total deliveries by window for the same period; compare rates across windows with labelled bars. Do not invent the breakdown.

> <font color='green'>**Result**</font> The audience's decision changes the detail needed, not the facts already observed.

### <font color='purple'>Quiz 2</font>

**Question:** Which display best answers the original regional comparison question?

**Options:**
- A) A line chart implying a trend from the single month.
- B) A labelled bar chart comparing the regional late rates.
- C) A decorative map with no values or scale.
- D) A list of unrelated customer names.

**Correct Answer:** B

**Explanation:**
- **A)** One period cannot establish a trend.
- **B)** Bars support the category comparison directly.
- **C)** The reader cannot assess the size of the difference.
- **D)** Names do not answer the rate comparison.

---

## <font color='blue'>Topic 3: Avoid misleading or cluttered visuals</font> `25 min`

> <font color='purple'>**How can the chosen comparison remain honest and easy to read?**</font>

### <font color='green'>Example: Repair the bar chart</font>

A draft chart starts its bar axis at 9%, uses a different bright colour for each bar, and omits the denominator. Its bars appear to run from 9% to 10% and from 9% to 15%: the visible lengths are 1 and 6 percentage points. That makes the South bar appear six times as long, even though the actual rates are 15% and 10%, a ratio of $1.5$.

<p align="center"><img src="images/03_truncated_warning.png" alt="Misleading example: a bar axis beginning at 9 percent exaggerates the difference between North at 10 percent and South at 15 percent." width="900"></p>

Replace it with the zero-based chart below, label the metric, period, rates and counts, and use a neutral colour with one restrained highlight for South.

<p align="center"><img src="images/04_repaired_comparison.png" alt="Repaired zero-based comparison: North 10 percent, 20 of 200; South 15 percent, 30 of 200." width="900"></p> Keep the same scale for both regions. State the percentage-point gap in the title; remove unnecessary decoration and redundant labels. Do not remove a caveat merely to make the slide shorter.

#### <font color='#c2410c'>Logic Explanation</font>

Bar length encodes magnitude from its baseline. Starting at zero lets those lengths represent the rates fairly. A line chart can use a clearly labelled nonzero vertical range when the scale suits a question about change, but readers must be able to see that range and interpret it without exaggeration.

> <font color='green'>**Result**</font> The revised visual focuses attention on the gap without magnifying it through a truncated bar baseline.

### <font color='green'>Extending it: Review a slide</font>

The slide has 3-D bars, a patterned background, twelve colours and no definition of “late.” Ask learners to name two changes and explain the reason for each. Give learners 30 seconds to respond in chat.

> <font color="red">**🎯 Instructor Note**</font> Expected: remove 3-D and excess decoration to make lengths legible; define late and label the period and denominator to make the measure interpretable.

> <font color='green'>**Result**</font> Simpler presentation helps only when the information needed to interpret the data remains visible.

### <font color='purple'>Quiz 3</font>

**Question:** What is the best correction for the misleading regional bar chart?

**Options:**
- A) Remove the axis labels.
- B) Add 3-D effects.
- C) Start the bar axis at zero and label the rates and period.
- D) Omit North to make South stand out.

**Correct Answer:** C

**Explanation:**
- **A)** Readers would lose the scale.
- **B)** 3-D effects can obscure the comparison.
- **C)** A zero baseline and context support an honest comparison.
- **D)** Removing the comparison hides the evidence for the gap.

---

## <font color='blue'>Topic 4: Present a finding with a recommendation</font> `30 min`

> <font color='purple'>**What should the manager do with the clarified comparison?**</font>

### <font color='green'>Example: Deliver a bounded recommendation</font>

Model a one-minute briefing:

“Of 200 South deliveries this month, 30 were late: 15%. North had 20 late deliveries out of 200, or 10%. South is 5 percentage points higher. I recommend that the operations team investigate South first, using delivery-window and route records to identify where delays occur. This comparison does not tell us the cause. Review the breakdown with the dispatch lead, then select a targeted intervention if the evidence supports it. Track late deliveries and total deliveries by region in subsequent months, alongside the same late-rate definition.”

#### <font color='#c2410c'>Logic Explanation</font>

The recommendation is proportionate to the evidence: investigate rather than claim a cause. The proposed owner is the operations team; the next evidence is a breakdown by window and route. A later rate can be compared using the same definition, but a change alone would not prove the investigation or intervention caused it. The manager decides timing and resources; none are implied by the summary.

> <font color='green'>**Result**</font> The manager receives a specific next action, evidence for it and a clear limitation.

### <font color='green'>Extending it: Practise the briefing</font>

In pairs, give the briefing in 60 seconds. The listener checks for the decision, both rates and period, the percentage-point gap, the proposed action and the uncertainty. Swap roles and revise one sentence for clarity. Ask two learners to share their revisions.

> <font color="red">**🎯 Instructor Note**</font> Listen for unsupported causal language. A good revision names the observed gap and recommends investigation, not an untested staffing change.

> <font color='green'>**Result**</font> The evidence and recommendation can be understood without a long chart tour.

### <font color='green'>Extending it: Address a challenge</font>

The manager asks, “Does this prove that adding drivers will fix the problem?” Answer: “No. We need to examine when and where delays happen and evaluate possible causes before choosing a remedy.” Ask learners to suggest a question for the dispatch lead.

> <font color='green'>**Result**</font> A credible presenter treats the proposed cause as a question to investigate.

### <font color='purple'>Quiz 4</font>

**Question:** Which recommendation follows from the available evidence?

**Options:**
- A) Hire drivers immediately because staffing is proven to be the cause.
- B) Ignore South because the rate has no denominator.
- C) Claim the gap will persist throughout the year.
- D) Investigate South's delays first and inspect route and window breakdowns.

**Correct Answer:** D

**Explanation:**
- **A)** The cause has not been established.
- **B)** The denominator is 200 deliveries.
- **C)** A single month does not prove a future pattern.
- **D)** The observed gap supports a focused investigation, with cause still open.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. What does the chart show?**</font>

South's late rate is 15%, versus 10% in North: a gap of 5 percentage points for the invented month.

> <font color='purple'>**2. How should the manager see and use it?**</font>

Use the labelled zero-based regional bar comparison in a short sequence: decision, evidence, insight, and action with a limitation. Recommend investigating South's route and window breakdowns before selecting a remedy.

### <font color='green'>Outcome</font>

| Measure | North | South |
|:--|--:|--:|
| Late deliveries / total | 20 / 200 | 30 / 200 |
| Late rate | 10% | 15% |

> <font color='green'>**Therefore,**</font> Investigate South first because its observed late rate is higher, while recognizing that the summary does not establish a cause and that a single month may not represent later periods.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the data do not establish that staffing caused the delays. A cause requires further evidence.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Turn a chart into a clear business insight | State the observed comparison, its period and its relevance. |
| Structure a short visual narrative for a stakeholder | Order the decision, evidence, insight and action for the audience. |
| Avoid misleading or cluttered visuals | Use a fair scale, clear labels and restrained emphasis. |
| Present a finding with a recommendation | Propose a proportionate action and name the uncertainty and follow-up. |
| **Practical value** | Help a decision-maker act on evidence without mistaking a comparison for a cause. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
