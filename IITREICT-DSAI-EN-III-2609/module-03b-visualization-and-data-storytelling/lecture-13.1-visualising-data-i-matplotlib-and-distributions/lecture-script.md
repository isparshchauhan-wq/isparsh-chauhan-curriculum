# <font color='#1d4ed8'>Lecture Script: Visualising Data I: Matplotlib and Distributions</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Make a line chart | Create core plots with Matplotlib | 25 |
| 2 | Compare distributions | Visualise a distribution with histograms and boxplots | 35 |
| 3 | Label a chart | Label and title a chart for clarity | 20 |
| 4 | Read and compare | Read a chart to draw a conclusion | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend most time on distributions and interpretation; keep the labeling exercise focused.

## <font color='blue'>Scenario</font>

| Decision | Evidence available |
|:--|:--|
| A Lenskart-style eyewear shop wants to decide which of two counters needs attention for long customer visits. | Each counter has 60 invented visit times in minutes, recorded in visit order. |

> <font color="red">**🎯 Instructor Note**</font> Lenskart is only the setting; all data is invented for teaching and makes no claim about the company. Run the code from this lecture directory; use `data/visit_times.csv`.

## <font color='blue'>Problem Statement</font>

A manager sees the same middle visit time at both counters and assumes that waiting experiences are equally predictable. A customer could be surprised by a much longer visit.

> <font color='purple'>**How can charts reveal whether the counters have different visit-time patterns?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: Does the same median mean the two distributions are identical? Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

Use Python and Matplotlib to draw and read charts from a CSV file.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas, Matplotlib line plot | Load records and plot visits in order. |
| 2 | histogram, boxplot | Show frequencies, median and spread. |
| 3 | title and axis labels | Explain what the axes measure. |
| 4 | comparative chart | Read patterns without claiming a cause. |

## <font color='blue'>How: Walking Through the Visit Times</font>

```mermaid
flowchart LR
    A["Topic 1: Line chart"] --> B["Topic 2: Distributions"]
    B --> C["Topic 3: Labels"]
    C --> D["Topic 4: Conclusion"]
    D --> E["Closing: Decision"]
```

## <font color='blue'>Topic 1: A first Matplotlib chart</font> `25 min`

> <font color='purple'>**How can we see individual visit times in order?**</font>

### <font color='green'>Example: Plot visits at counter A</font>

Each CSV row is one visit. A line joins consecutive visit numbers; it shows the sequence, not a causal relationship.

> <font color="red">**🎯 Instructor Note**</font> Expect 60 records and values between 10 and 20 minutes for A.


**Predict before running: What will happen?**

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/visit_times.csv")
a = df[df["shop"] == "A"]
b = df[df["shop"] == "B"]
print("Rows:", len(df), "A:", len(a), "B:", len(b))
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(a["visit"], a["minutes"], marker=".", linewidth=1)
ax.set(title="Counter A visit times", xlabel="Visit number", ylabel="Minutes")
fig.tight_layout(); fig.savefig("images/01_line.png", dpi=200); plt.close(fig)
```

**Output**

```text
Rows: 120 A: 60 B: 60
```

#### <font color='#c2410c'>Code Explanation</font>

- Imports load the tools; `read_csv` reads the dataset and the filters select each counter.
- `subplots` makes a figure and axes; `plot` draws the line. The last lines label, save and close it.

<p align="center"><img src="images/01_line.png" alt="Line plot of counter A visit times, from 10 to 20 minutes across 60 visits." width="900"></p>

> <font color='green'>**Result**</font> Individual A visits vary over the sequence; a line shows order, not a frequency distribution.

### <font color='green'>Extending it: Plot counter B</font>

What does the other counter's sequence look like?


**Predict before running: What will happen?**

```python
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(b["visit"], b["minutes"], marker=".", linewidth=1, color="darkorange")
ax.set(title="Counter B visit times", xlabel="Visit number", ylabel="Minutes")
fig.tight_layout(); fig.savefig("images/02_line_b.png", dpi=200); plt.close(fig)
print("B range:", b["minutes"].min(), "to", b["minutes"].max(), "minutes")
```

**Output**

```text
B range: 8 to 32 minutes
```

#### <font color='#c2410c'>Code Explanation</font>

- The plot uses B’s same visit-order and time columns; the print statement checks its range.

<p align="center"><img src="images/02_line_b.png" alt="Line plot of counter B visit times, ranging from 8 to 32 minutes." width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does each point on the line chart represent?

**Options:**
- A) One visit and its time
- B) A histogram bin
- C) The average of every visit
- D) A proven cause of waiting

**Correct Answer:** A

**Explanation:**
- **A)** Correct: one row gives one visit number and time.
- **B)** A bin groups values in a histogram.
- **C)** The line uses individual times.
- **D)** A chart alone does not establish a cause.

## <font color='blue'>Topic 2: Shape and spread</font> `35 min`

> <font color='purple'>**The sequences vary; how are their times distributed?**</font>

### <font color='green'>Example: Histograms on common bins</font>

A histogram counts observations in intervals. Bars touch because minutes are numeric intervals. With these edges, bins include the left edge and exclude the right, except the final bin includes both edges.


**Predict before running: What will happen?**

```python
bins = [0, 10, 15, 20, 25, 30, 35]
fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharey=True)
axes[0].hist(a["minutes"], bins=bins, edgecolor="black")
axes[1].hist(b["minutes"], bins=bins, edgecolor="black", color="darkorange")
for ax, name in zip(axes, ["A", "B"]):
    ax.set(title="Counter " + name, xlabel="Visit time (minutes)", ylabel="Visits")
fig.suptitle("Visit time distributions"); fig.tight_layout()
fig.savefig("images/03_histograms.png", dpi=200); plt.close(fig)
print("A bin counts:", pd.cut(a["minutes"], bins, right=False).value_counts(sort=False).tolist())
print("B bin counts:", pd.cut(b["minutes"], bins, right=False).value_counts(sort=False).tolist())
```

**Output**

```text
A bin counts: [0, 30, 20, 10, 0, 0]
B bin counts: [10, 20, 10, 10, 0, 10]
```

#### <font color='#c2410c'>Code Explanation</font>

- The same bin edges and shared vertical scale make counts comparable.
- The chart counts each value in its interval; `pd.cut` checks the counts for this dataset, whose maximum is below the final edge.

<p align="center"><img src="images/03_histograms.png" alt="Side-by-side histograms of A and B on the same bins and count scale." width="900"></p>

> <font color='green'>**Result**</font> The bins show different concentrations, even before comparing a single summary value.

### <font color='green'>Extending it: Compare boxplots</font>

A box spans the first to third quartile, with a line at the median. Default whiskers extend to the most extreme observations within 1.5 interquartile ranges of the box; points beyond them are flagged as potential outliers, not automatically errors.


**Predict before running: What will happen?**

```python
fig, ax = plt.subplots(figsize=(7, 4))
ax.boxplot([a["minutes"], b["minutes"]], tick_labels=["A", "B"])
ax.set(title="Visit time spread by counter", xlabel="Counter", ylabel="Visit time (minutes)")
fig.tight_layout(); fig.savefig("images/04_boxplots.png", dpi=200); plt.close(fig)
print("Medians:", a["minutes"].median(), b["minutes"].median())
print("Ranges:", a["minutes"].min(), a["minutes"].max(), b["minutes"].min(), b["minutes"].max())
```

**Output**

```text
Medians: 15.0 15.0
Ranges: 10 20 8 32
```

#### <font color='#c2410c'>Code Explanation</font>

- The boxplot compares the two sets on the same scale.
- Median and range checks support interpretation; equal medians do not imply equal spread.

<p align="center"><img src="images/04_boxplots.png" alt="Side-by-side boxplots with equal medians and wider overall range at counter B." width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does the central line in a standard boxplot show?

**Options:**
- A) The maximum
- B) The median
- C) The total count
- D) The cause of the spread

**Correct Answer:** B

**Explanation:**
- **A)** The maximum is not the central line.
- **B)** Correct: the line marks the median.
- **C)** Count is not represented by this line.
- **D)** A boxplot does not explain causes.

## <font color='blue'>Topic 3: Chart anatomy</font> `20 min`

> <font color='purple'>**How can someone understand the comparison without asking its author?**</font>

### <font color='green'>Example: Label a bar chart</font>

A title states the subject; axis labels state the measure and units. Bar height here is the median in minutes, not the number of visits.


**Predict before running: What will happen?**

```python
medians = [a["minutes"].median(), b["minutes"].median()]
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["A", "B"], medians, color=["steelblue", "darkorange"])
ax.set(title="Median visit time by counter", xlabel="Counter", ylabel="Median time (minutes)")
ax.set_ylim(0, 20)
fig.tight_layout(); fig.savefig("images/05_medians.png", dpi=200); plt.close(fig)
print("Median times (minutes):", medians)
```

**Output**

```text
Median times (minutes): [np.float64(15.0), np.float64(15.0)]
```

#### <font color='#c2410c'>Code Explanation</font>

- The bars use each counter’s median. The title, axis labels and zero baseline make the measure and comparison clear.

<p align="center"><img src="images/05_medians.png" alt="Bar chart of median visit times, both at 15 minutes, with labelled axes." width="900"></p>

> <font color='green'>**Result**</font> Both medians are 15 minutes, but the bar chart alone hides spread.

### <font color='green'>Extending it: Check a label</font>

A label of “Visits” on the vertical axis would imply a count. “Median time (minutes)” identifies the statistic and units, preventing that confusion.

#### <font color='#c2410c'>Logic Explanation</font>

The height encodes a time summary, not the count of visits.


### <font color='purple'>Quiz 3</font>

**Question:** Which vertical-axis label best describes the median chart?

**Options:**
- A) Visits
- B) Counter
- C) Median time (minutes)
- D) Median customers per hour

**Correct Answer:** C

**Explanation:**
- **A)** Visits implies a count.
- **B)** Counter labels the horizontal categories.
- **C)** Correct: this names both the statistic and unit.
- **D)** The chart does not measure customers per hour.

## <font color='blue'>Topic 4: Read a conclusion</font> `30 min`

> <font color='purple'>**What decision is supported when the medians match but the distributions differ?**</font>

### <font color='green'>Example: Count long visits</font>

For this exercise, a visit above 20 minutes is called long. This threshold is a decision rule for the example, not a claim about company policy.


**Predict before running: What will happen?**

```python
long_a = int((a["minutes"] > 20).sum())
long_b = int((b["minutes"] > 20).sum())
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["A", "B"], [long_a, long_b], color=["steelblue", "darkorange"])
ax.set(title="Visits longer than 20 minutes", xlabel="Counter", ylabel="Number of visits")
fig.tight_layout(); fig.savefig("images/06_long_visits.png", dpi=200); plt.close(fig)
print("Long visits (A, B):", long_a, long_b)
print("Shares (A, B):", long_a / len(a), long_b / len(b))
```

**Output**

```text
Long visits (A, B): 0 20
Shares (A, B): 0.0 0.3333333333333333
```

#### <font color='#c2410c'>Code Explanation</font>

- The comparison uses a strict greater-than threshold; exactly 20 minutes is not counted.
- Counts and shares are calculated from each counter’s 60 visits.

<p align="center"><img src="images/06_long_visits.png" alt="Bar chart of visits longer than 20 minutes: zero at A and twenty at B." width="900"></p>

> <font color='green'>**Result**</font> B has 20 of 60 visits above 20 minutes; A has none in this sample. Examine B first, without claiming the chart establishes why.

### <font color='green'>Extending it: Change the question</font>

A “20 minutes or more” question includes exactly 20. The comparison changes because the boundary changes.


**Predict before running: What will happen?**

```python
print("At least 20 minutes (A, B):", int((a["minutes"] >= 20).sum()), int((b["minutes"] >= 20).sum()))
```

**Output**

```text
At least 20 minutes (A, B): 10 20
```

#### <font color='#c2410c'>Code Explanation</font>

- `>=` includes the boundary, unlike the previous strict `>` test.

### <font color='purple'>Quiz 4</font>

**Question:** What conclusion does the sample support?

**Options:**
- A) A and B have identical distributions
- B) B necessarily causes long visits
- C) Both counters have no visits above 20 minutes
- D) B has more visits above 20 minutes in this sample

**Correct Answer:** D

**Explanation:**
- **A)** Their ranges and counts differ.
- **B)** The chart alone cannot establish a cause.
- **C)** B has 20 such visits.
- **D)** Correct: B has 20 and A has none in the observed records.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The line charts show individual visits in order; histograms and boxplots show spread; titles and axes state the measures; the long-visit comparison points to counter B for further investigation.

### <font color='green'>Outcome</font>

| Measure | Counter A | Counter B |
|:--|:-:|:-:|
| Visits | 60 | 60 |
| Median time | 15 minutes | 15 minutes |
| Range | 10–20 minutes | 8–32 minutes |
| Visits above 20 minutes | 0 | 20 |

> <font color='green'>**Therefore,**</font> Investigate B's long visits first; equal medians hide a wider range. These invented observations cannot establish a cause or predict future performance.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, matching medians do not imply identical distributions. Ask learners to point to the histograms and boxplots as evidence.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Create core plots with Matplotlib | Make a figure and axes, plot the data, then save the figure. |
| Visualise a distribution with histograms and boxplots | Use common bins and scales to compare frequency and spread. |
| Label and title a chart for clarity | Name the subject, measure and units. |
| Read a chart to draw a conclusion | Describe the observed pattern and distinguish it from cause. |
| **Practical value** | Compare customer experiences beyond a single summary. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.

