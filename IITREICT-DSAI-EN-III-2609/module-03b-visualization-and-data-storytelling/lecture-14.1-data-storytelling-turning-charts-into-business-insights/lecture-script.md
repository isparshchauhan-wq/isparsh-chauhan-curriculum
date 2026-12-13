# <font color='#1d4ed8'>Lecture Script: Data Storytelling: Turning Charts into Business Insights</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Find a decision-ready insight | Turn a chart into a clear business insight | 27 |
| 2 | Choose a chart and order the story | Structure a short visual narrative for a stakeholder | 28 |
| 3 | Check visual honesty | Avoid misleading or cluttered visuals | 30 |
| 4 | Make a bounded recommendation | Present a finding with a recommendation | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend extra time on interpreting rates and repairing misleading visuals; keep the final presentation concise.

## <font color='blue'>Scenario</font>

A Tanishq-style online shop has two delivery options. A delivery manager must decide where to investigate late deliveries using six weeks of order records. The decision is about where to look first, not which option caused a delay.

> <font color="red">**🎯 Instructor Note**</font> The company is only a familiar setting; all data was invented for teaching and does not describe the company. The 120 order records are in `data/orders.csv`.

## <font color='blue'>Problem Statement</font>

A report says that one delivery option is dramatically better because its bar looks much taller. The manager could direct attention to the wrong issue if the visual exaggerates a small gap or hides the number of orders.

> <font color='purple'>**How can the manager use these records to decide what to investigate first without overstating the evidence?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Does a taller bar alone prove one option caused better delivery performance?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Claim, evidence, context | Turn a count into an insight with a denominator. |
| 2 | Bar and line charts | Match a comparison or time question to a visual. |
| 3 | Axes, labels and denominators | Make magnitude and scope visible. |
| 4 | Recommendation and limitation | Tie a next action to what the evidence supports. |

## <font color='blue'>How: Walking Through the delivery decision</font>

```mermaid
flowchart LR
    A["Topic 1: Insight"] --> B["Topic 2: Narrative"]
    B --> C["Topic 3: Honest visuals"]
    C --> D["Topic 4: Recommendation"]
    D --> E["Closing: Decision"]
```

## <font color='blue'>Topic 1: From a chart to an insight</font> `27 min`

> <font color='purple'>**What does the chart actually tell the manager?**</font>

### <font color='green'>Example: Count, rate and context</font>

The file has one row per order. `on_time` is 1 if the order arrived by its promised time and 0 otherwise. Each option has 60 orders, ten per week for six weeks. The bars count on-time orders, not all orders.

<p align="center"><img src="images/01_counts.png" alt="Standard has 48 on-time orders and Express has 54, each out of 60." width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

The rate uses all orders in the option as its denominator:

$$\boxed{\text{On-time rate} = \frac{\text{on-time orders}}{\text{all orders in the option}}\times 100\%}$$

Standard: $48/60=80\%$; Express: $54/60=90\%$. The difference is $90\%-80\%=10$ percentage points, not 10 percent relative improvement. Relative to Standard's rate, the increase is $10/80=12.5\%$.

Say: **Claim:** Express had a higher observed on-time rate. **Evidence:** $90\%$ versus $80\%$, a $10$ percentage-point gap. **Context:** 60 orders per option over six weeks in this invented dataset. This is a descriptive comparison, not proof of a cause.

> <font color='green'>**Result**</font> A useful insight states what changed or differs, quantifies it and names its scope.

### <font color='green'>Extending it: Ask what the count leaves out</font>

> <font color='purple'>**Would 54 versus 48 on-time orders alone be enough if the options had different order totals?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. No: the totals are needed for comparable rates.

If Express had 54 on-time out of 90 and Standard had 48 out of 60, their rates would be $60\%$ and $80\%$ respectively. More successes would then coexist with a lower success rate. Those alternative totals are a thought experiment, not rows in the file.

### <font color='purple'>Quiz 1</font>

**Question:** Which statement is supported by the displayed records?

**Options:**
- A) Express caused 10% more orders to arrive on time.
- B) Express had a 10 percentage-point higher observed on-time rate across 60 orders per option.
- C) Express was on time for all 60 orders.
- D) Standard had the higher observed rate.

**Correct Answer:** B

**Explanation:**
- **A)** The comparison does not establish cause and the gap is in percentage points.
- **B)** $90\%-80\%=10$ percentage points with 60 orders per option.
- **C)** Express had 54 on-time orders, not 60.
- **D)** Standard's rate was $80\%$, below $90\%$.

## <font color='blue'>Topic 2: Select and sequence the visual story</font> `28 min`

> <font color='purple'>**How can the manager see whether the overall gap appears across time?**</font>

### <font color='green'>Example: Match the question to the chart</font>

The bar chart compares the two overall categories. For a week-by-week pattern, use a line chart: position shows the rate and connected points follow the ordered weeks. Each point uses ten orders for that option and week.

<p align="center"><img src="images/02_weekly.png" alt="Weekly on-time rates for Standard are 70, 80, 80, 80, 80 and 90 percent; Express rates are 80, 90, 90, 90, 90 and 100 percent." width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

Express is 10 percentage points higher in each observed week. The six weekly points per option are small groups: one order changes a weekly rate by $10$ percentage points. The chart does not show individual order histories, longer-term performance or why a difference occurred.

For a delivery manager, use this short sequence: (1) decision: where to investigate late deliveries; (2) overall comparison and denominator; (3) weekly context; (4) recommendation and limitation. A title such as “Express was on time for 90% versus 80% for Standard in these orders” states the evidence, while the labels and source define its scope.

> <font color='green'>**Result**</font> The chart type and order serve the stakeholder's question, not decoration.

### <font color='green'>Extending it: Change the question</font>

> <font color='purple'>**Which visual would suit a comparison of the two overall rates, and which would show their weekly pattern?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Use bars for the category comparison and lines for the ordered weeks; ask learners to explain the axes.

A single overall bar per option cannot reveal the sequence of weeks. A line joining the two unordered delivery categories would imply an ordering that the categories do not possess. Invite learners to narrate the comparison in two sentences, then identify the audience and decision.

### <font color='purple'>Quiz 2</font>

**Question:** The manager wants to see how each option's rate varies over six ordered weeks. What fits best?

**Options:**
- A) A line chart with weeks on the horizontal axis and labelled rates on the vertical axis.
- B) A pie chart of the two overall counts.
- C) A decorative picture with no scale.
- D) A single number for the entire six-week period.

**Correct Answer:** A

**Explanation:**
- **A)** Lines show the sequence of weekly observations for each option.
- **B)** Overall counts hide the weekly sequence.
- **C)** A missing scale prevents a clear comparison.
- **D)** One aggregate hides variation over time.

## <font color='blue'>Topic 3: Avoid misleading visuals</font> `30 min`

> <font color='purple'>**Could the same rates tell an exaggerated story?**</font>

### <font color='green'>Example: Inspect the axis</font>

The next picture is deliberately misleading. Both bars use the correct rates, but the vertical axis starts at $75\%$. Bar length normally represents magnitude from zero; here the visible lengths exaggerate the gap.

<p align="center"><img src="images/03_misleading.png" alt="Deliberately misleading bars at 80 and 90 percent with a vertical axis starting at 75 percent." width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

The displayed bar portions extend 5 and 15 percentage points above the truncated baseline, giving a misleading three-to-one visual length. The underlying rates are $80\%$ and $90\%$, not a threefold difference. For bars, show a zero baseline so length represents the whole value; use clear units and labels.

<p align="center"><img src="images/04_corrected.png" alt="Corrected bars show Standard at 80 percent and Express at 90 percent, both out of 60, on a zero to 100 percent axis." width="900"></p>

> <font color='green'>**Result**</font> The corrected display preserves the gap without making it look three times as large.

### <font color='green'>Extending it: Remove clutter and check denominators</font>

> <font color='purple'>**What should remain when a chart is crowded with decorative icons, repeated labels and unnecessary colours?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Keep the title, category names, units, meaningful scale, rates and group sizes; remove decoration that competes with the message.

Check that both rates use the same definition of on-time and that the denominator includes every order in its stated group. Label the six-week window and $n=60$ per option. Do not replace a missing group total with an assumption. Keep distinctive colours only to identify the options; the category names remain readable without colour.

> <font color='#b45309'>**Common mistake**</font> A correct numerator can still mislead if the denominator, time window or axis baseline is hidden.

### <font color='purple'>Quiz 3</font>

**Question:** Which revision best fixes a bar chart of $80\%$ and $90\%$ that begins at $75\%$?

**Options:**
- A) Keep the truncated axis and remove its tick labels.
- B) Make the $90\%$ bar wider.
- C) Use a zero baseline and show the rates and group sizes.
- D) Add decorative icons to fill the space.

**Correct Answer:** C

**Explanation:**
- **A)** Hiding ticks makes the truncation harder to detect.
- **B)** Width adds another misleading visual cue.
- **C)** A zero baseline and denominators make the comparison readable.
- **D)** Decoration does not correct the axis.

## <font color='blue'>Topic 4: Present a finding and recommendation</font> `25 min`

> <font color='purple'>**What can the manager responsibly do with the observed gap?**</font>

### <font color='green'>Example: A brief for the delivery manager</font>

Say: “In these six weeks, Standard delivered 48 of 60 orders on time ($80\%$), compared with 54 of 60 ($90\%$) for Express. Start a targeted investigation of the 12 late Standard orders, including route, location and promise time, and compare the same details for the six late Express orders. Report what is found before changing policy.”

#### <font color='#c2410c'>Logic Explanation</font>

The recommendation names an owner and next action. Twelve is $60-48$ and six is $60-54$. Standard has more late orders in this equal-sized dataset, making it a reasonable place to investigate first. The data contains only the delivery option, week and on-time flag; it does not contain route, location or promise time, so those details must be collected separately.

The observations cover only 120 invented orders and six weeks, with ten orders per option per week. They may not represent other periods or customers. Options might serve different orders or locations, so this comparison cannot establish that the delivery option caused the difference. A larger, representative dataset and a well-designed comparison of similar orders, or a feasible controlled test, could strengthen a later decision.

> <font color='green'>**Result**</font> Recommend an investigation proportional to the evidence, and tell the manager what would change confidence.

### <font color='green'>Extending it: Practise the 30-second briefing</font>

> <font color='purple'>**What would you say if the manager asked to replace Standard immediately?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Look for the observed gap, an investigation action and the limitation that the comparison is not causal.

Ask learners to deliver one sentence each for evidence, action and limitation. Have a partner check whether the recommended action can actually be performed with the available information and whether it overclaims. The manager can commission the missing detail rather than infer it from this file.

### <font color='purple'>Quiz 4</font>

**Question:** Which recommendation best matches the evidence?

**Options:**
- A) Replace Standard immediately because the chart proves causation.
- B) Ignore the rates because a chart cannot support any observation.
- C) Claim Express will be on time for every future order.
- D) Investigate Standard's late orders, compare relevant order details and collect more evidence before a policy change.

**Correct Answer:** D

**Explanation:**
- **A)** The observed comparison does not prove cause.
- **B)** The records do support a scoped descriptive comparison.
- **C)** The 54 of 60 result does not guarantee future outcomes.
- **D)** The action follows the observed gap and acknowledges missing context.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Return to the manager's decision: compare rates and their denominators, select the visual for the question, inspect its baseline, then recommend an investigation with its limits.

### <font color='green'>Outcome</font>

| Measure | Standard | Express |
|:--|:-:|:-:|
| Orders | 60 | 60 |
| On time | 48 ($80\%$) | 54 ($90\%$) |
| Late | 12 | 6 |

> <font color='green'>**Therefore,**</font> Investigate the 12 late Standard orders first and compare order conditions before changing policy; the observed 10 percentage-point gap does not establish cause.

> <font color="red">**🎯 Instructor Note**</font> Reveal the opening poll: no, a taller bar alone does not prove causation. Its baseline and the underlying comparisons matter.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Chart to insight | State a claim, numerical evidence and the context. |
| Visual narrative | Order the chart and explanation around a stakeholder decision. |
| Honest visuals | Check the baseline, denominator and labels; remove clutter. |
| Recommendation | Name the next action and disclose what the evidence cannot establish. |
| **Practical value** | A concise, honest story helps a decision maker choose an appropriate next action. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
