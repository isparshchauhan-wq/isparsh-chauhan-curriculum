# <font color='#1d4ed8'>Lecture Script: Exploratory Data Analysis: An End-to-End Practice</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Inspect the dataset | Run an end-to-end exploratory data analysis on a real dataset | 25 |
| 2 | Clean and explore | Clean, explore, aggregate, and visualise in one workflow | 35 |
| 3 | Examine patterns | Surface the key patterns and questions in the data | 30 |
| 4 | Tell the story | Summarise the analysis as a short data story | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend extra time on cleaning decisions and comparing like with like. Keep the final story concise.

---

## <font color='blue'>Scenario</font>

A planning team at a Yulu-style bike service wants a clearer picture of daily demand before deciding when to investigate staffing needs. They are practising on a public bike-share export, not the company's own records.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; the real observations are from Capital Bikeshare in Washington, DC, and do not describe Yulu. Open the lecture folder as the working directory.

The file `data/capital_bikeshare_export.csv` is a teaching copy of the first 120 daily records of the [UCI Bike Sharing dataset](https://archive.ics.uci.edu/dataset/275/bike%2Bsharing%2Bdataset), Hadi Fanaee-T (2013), DOI 10.24432/C5W894, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It selects five fields and changes date, total and day-type formatting; the rental counts are unchanged. The [CSV mirror](https://github.com/udacity/deep-learning/blob/master/first-neural-network/Bike-Sharing-Dataset/day.csv) supplies the source `day.csv`. It covers January–April 2011 and is not representative of every season or location.

The teaching copy deliberately varies the case and spacing of day-type labels. In the source, a working day is neither a weekend nor a holiday; all other days are non-working days.

---

## <font color='blue'>Problem Statement</font>

A planner assumes every kind of day has the same demand and schedules staff using one average. Busy days can then be missed, while a number that looks precise hides variation.

> <font color='purple'>**How can the team use the available daily records to describe demand and choose what to investigate next?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Does a single average describe every day well?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Run the Python blocks in order in the same session. Python needs pandas and matplotlib; the CSV is supplied beside this script.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas | Inspect records, fields and missing values. |
| 2 | pandas, matplotlib | Clean types and examine daily rentals. |
| 3 | groupby, charts | Compare groups and trends. |
| 4 | summary tables | Make a claim with evidence and limits. |

---

## <font color='blue'>How: Walking Through Daily Bike Rentals</font>

```mermaid
flowchart LR
    A["Topic 1<br>Inspect"] --> B["Topic 2<br>Clean and explore"]
    B --> C["Topic 3<br>Compare patterns"]
    C --> D["Topic 4<br>Tell a story"]
    D --> E["Closing<br>Choose a question"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Inspect the Records</font> `25 min`

> <font color='purple'>**What do the records actually contain before we trust an average?**</font>

Each row represents one calendar day across the Capital Bikeshare network, not a trip or an individual rider. We first inspect the file's shape and empty fields.

### <font color='green'>Example: Load the records</font>

> <font color="red">**🎯 Instructor Note**</font> Expect 120 rows and five columns. Give learners 30 seconds to respond in chat.

**Predict before running: What will happen?**

```python
import pandas as pd
import matplotlib.pyplot as plt
raw = pd.read_csv("data/capital_bikeshare_export.csv", dtype="string", keep_default_na=False)
print("Rows, columns:", raw.shape)
print("Fields:", ", ".join(raw.columns))
print("Empty cells:", int(raw.eq("").sum().sum()))
```

**Output**

```text
Rows, columns: (120, 5)
Fields: Day Type, Total Rentals, Day, Casual, Registered
Empty cells: 0
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–2 import the table and chart tools.
- Lines 3–5 load the supplied copy as text and report its size and fields.
- Line 6 counts empty strings; loading with `keep_default_na=False` keeps them visible.
> <font color='green'>**Result**</font> The file has 120 daily records and no empty cells, but text formatting still needs checking.

### <font color='green'>Extending it: Inspect the labels</font>

> <font color='purple'>**Do all day-type labels use one consistent spelling?**</font>

**Predict before running: What will happen?**

```python
print("Raw labels:", raw["Day Type"].nunique())
print("First and last day:", raw["Day"].iloc[0], raw["Day"].iloc[-1])
```

**Output**

```text
Raw labels: 4
First and last day: 01/01/2011 30/04/2011
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 counts distinct raw text labels.
- Line 2 prints the first and last date strings without yet assuming they are valid dates.
> <font color='green'>**Result**</font> Several raw labels represent the same day types; normalising whitespace and case can make them comparable.

### <font color='purple'>Quiz 1</font>

**Question:** What is one row in this file?

**Options:**
- A) One network day
- B) One rider
- C) One station
- D) One trip

**Correct Answer:** A

**Explanation:**
- **A)** Correct: each row is a daily network total.
- **B)** A day can include many riders.
- **C)** The file does not contain station-level rows.
- **D)** A day includes many trips.

---

## <font color='blue'>Topic 2: Clean and Explore</font> `35 min`

> <font color='purple'>**How can we make those labels and counts usable without changing the original records?**</font>

### <font color='green'>Example: Parse and validate</font>

The comma in a count is a thousands separator. Parsing with `errors="coerce"` makes failures visible as missing values; it does not prove a source value is correct. Keep the original table for tracing.

**Predict before running: What will happen?**

```python
clean = raw.copy()
clean["date"] = pd.to_datetime(clean["Day"], format="%d/%m/%Y", errors="coerce")
clean["day_type"] = clean["Day Type"].str.lower().str.split().str.join(" ")
clean["rentals"] = pd.to_numeric(clean["Total Rentals"].str.replace(",", "", regex=False), errors="coerce")
clean["casual"] = pd.to_numeric(clean["Casual"], errors="coerce")
clean["registered"] = pd.to_numeric(clean["Registered"], errors="coerce")
print("Invalid date or counts:", clean[["date", "rentals", "casual", "registered"]].isna().any(axis=1).sum())
print("Duplicate dates:", clean["date"].duplicated().sum())
print("Component mismatches:", (clean["casual"] + clean["registered"] != clean["rentals"]).sum())
```

**Output**

```text
Invalid date or counts: 0
Duplicate dates: 0
Component mismatches: 0
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–6 copy the input and create parsed columns, normalising labels and numeric separators.
- Lines 7–9 count parse failures, repeated dates and disagreement between the two rider counts and the total.
> <font color='green'>**Result**</font> These checks find no parse failures, duplicate days or component mismatches in this slice. They do not establish that all source observations are error-free.

### <font color='green'>Extending it: Examine the distribution</font>

> <font color='purple'>**How much do daily totals vary?**</font>

**Predict before running: What will happen?**

```python
print(clean["rentals"].agg(["min", "median", "max"]).to_string())
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(clean["rentals"], bins=10, edgecolor="white")
ax.set(title="Daily rentals: Jan–Apr 2011", xlabel="Rentals per day", ylabel="Days")
fig.tight_layout(); fig.savefig("images/01_distribution.png", dpi=200); plt.close(fig)
```

**Output**

```text
min        431.0
median    1833.0
max       5312.0
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 reports the minimum, median and maximum; the median is the middle value after sorting.
- Lines 2–5 save a histogram using the same daily totals.
<p align="center"><img src="images/01_distribution.png" alt="Histogram of 120 daily rental totals, showing substantial variation." width="900"></p>
> <font color='green'>**Result**</font> Totals vary widely; one average cannot describe every day. An unusually large value deserves investigation, not automatic deletion.

### <font color='purple'>Quiz 2</font>

**Question:** Why convert counts before computing a mean?

**Options:**
- A) Commas make days independent
- B) Numeric operations need numeric values
- C) It proves every value is accurate
- D) It removes all unusual days

**Correct Answer:** B

**Explanation:**
- **A)** Separators concern formatting, not independence.
- **B)** Correct: the values were loaded as text.
- **C)** Parsing cannot prove source accuracy.
- **D)** Conversion does not remove outliers.

---

## <font color='blue'>Topic 3: Surface Patterns and Questions</font> `30 min`

> <font color='purple'>**Does the variation look the same across day types and months?**</font>

### <font color='green'>Example: Compare day types</font>

The mean is the total divided by the number of observed days. Report counts alongside means so that the unequal group sizes are visible.

**Predict before running: What will happen?**

```python
summary = clean.groupby("day_type")["rentals"].agg(["count", "mean", "median"]).round(1)
print(summary.to_string())
fig, ax = plt.subplots(figsize=(7, 4))
summary["mean"].plot.bar(ax=ax, color=["#2563eb", "#16a34a"])
ax.set(title="Mean daily rentals by day type", xlabel="Day type", ylabel="Rentals per day")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout(); fig.savefig("images/02_day_type.png", dpi=200); plt.close(fig)
```

**Output**

```text
                 count    mean  median
day_type                              
non-working day     38  1969.9  1664.0
working day         82  2078.8  1868.5
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–2 group normalised labels and report count, mean and median.
- Lines 3–7 chart the two observed means; the axis starts at zero.
<p align="center"><img src="images/02_day_type.png" alt="Bar chart comparing mean daily rentals on working and non-working days." width="900"></p>
> <font color='green'>**Result**</font> Working days have a slightly higher observed mean, but the groups have different counts and overlapping daily variation may matter.

### <font color='green'>Extending it: Check month and spread</font>

> <font color='purple'>**Could a time pattern change the question we ask?**</font>

**Predict before running: What will happen?**

```python
clean["month"] = clean["date"].dt.to_period("M").astype(str)
monthly = clean.groupby("month")["rentals"].agg(["count", "mean"]).round(1)
print(monthly.to_string())
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(monthly.index, monthly["mean"], marker="o")
ax.set(title="Mean daily rentals by month", xlabel="Month in 2011", ylabel="Rentals per day")
fig.tight_layout(); fig.savefig("images/03_month.png", dpi=200); plt.close(fig)
```

**Output**

```text
         count    mean
month                 
2011-01     31  1231.9
2011-02     28  1722.0
2011-03     31  2066.0
2011-04     30  3162.3
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–3 derive a month label and summarise daily counts by month.
- Lines 4–7 plot the means in chronological order.
<p align="center"><img src="images/03_month.png" alt="Line chart of monthly mean daily rentals from January through April 2011." width="900"></p>
**Predict before running: What will happen?**

```python
groups = [clean.loc[clean["day_type"] == label, "rentals"] for label in summary.index]
fig, ax = plt.subplots(figsize=(7, 4))
ax.boxplot(groups, tick_labels=summary.index)
ax.set(title="Daily rental spread by day type", xlabel="Day type", ylabel="Rentals per day")
fig.tight_layout(); fig.savefig("images/04_spread.png", dpi=200); plt.close(fig)
print("Group sizes:", [len(group) for group in groups])
```

**Output**

```text
Group sizes: [38, 82]
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–2 collect daily counts for each day type and create a figure.
- Lines 3–5 draw and save boxplots: the box spans the middle half, and the line inside marks the median.
- Line 6 prints the group sizes used in the chart.
<p align="center"><img src="images/04_spread.png" alt="Boxplots of daily rental counts by day type showing overlapping spreads." width="900"></p>
> <font color='green'>**Result**</font> Monthly means rise across this slice, while the day-type distributions overlap. Ask whether weather, season, holidays or network changes explain the patterns; these observations alone cannot establish causes.

### <font color='purple'>Quiz 3</font>

**Question:** What does a higher group mean establish here?

**Options:**
- A) Working days cause higher demand
- B) Every working day is busier
- C) The observed working-day mean is higher
- D) The pattern holds for all years

**Correct Answer:** C

**Explanation:**
- **A)** An observational comparison does not prove cause.
- **B)** The distributions overlap.
- **C)** Correct: this describes the observed slice.
- **D)** Four months from one year cannot establish that.

---

## <font color='blue'>Topic 4: Summarise a Data Story</font> `20 min`

> <font color='purple'>**How can a planner use these patterns without overstating them?**</font>

### <font color='green'>Example: Assemble the evidence</font>

**Predict before running: What will happen?**

```python
print("Period:", clean["date"].min().date(), "to", clean["date"].max().date())
print("Daily records:", len(clean))
print("Mean difference, working minus non-working:", round(summary.loc["working day", "mean"] - summary.loc["non-working day", "mean"], 1))
print("First and last monthly means:", monthly["mean"].iloc[0], monthly["mean"].iloc[-1])
```

**Output**

```text
Period: 2011-01-01 to 2011-04-30
Daily records: 120
Mean difference, working minus non-working: 108.9
First and last monthly means: 1231.9 3162.3
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–2 state the period and number of observations.
- Line 3 compares the displayed rounded group means; subtraction can differ slightly from a difference calculated before rounding.
- Line 4 selects the first and last monthly mean.
> <font color='green'>**Result**</font> The day-type mean difference is modest compared with the overall spread, and the monthly trend suggests a useful follow-up.

### <font color='green'>Extending it: Tell the story and choose a next question</font>

> <font color='purple'>**What should the planner hear in one short story?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- **Context:** These are 120 observed days in a single network, January to April 2011.
- **Finding:** Daily rentals vary considerably; average demand rose over these four months and was slightly higher on working days in this slice.
- **Action:** Investigate monthly and day-type demand together before changing staffing. Check weather, holidays and a full year of data.
- **Limit:** This is an observational historical slice, not evidence of causation or a forecast for another company or city.

> <font color='green'>**Result**</font> The story ties an action to evidence and makes the limits visible.

### <font color='purple'>Quiz 4</font>

**Question:** Which statement is the strongest responsible story?

**Options:**
- A) Working days cause demand to rise
- B) The four-month sample proves future demand
- C) One mean covers all daily variation
- D) Observed demand varied; check season and more data before staffing changes

**Correct Answer:** D

**Explanation:**
- **A)** Cause is not established.
- **B)** The sample is historical and limited.
- **C)** The distribution shows substantial variation.
- **D)** Correct: it connects the observed pattern, action and limitation.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. What did we inspect and clean?**</font>

We loaded a real daily export, retained raw fields, normalised labels, parsed dates and counts, and checked for missing values, duplicate dates and total mismatches.

> <font color='purple'>**2. What did the comparisons show and what should happen next?**</font>

**Predict before running: What will happen?**

```python
print(summary.to_string())
print("Overall median:", clean["rentals"].median())
print("Monthly means:", monthly["mean"].to_dict())
```

**Output**

```text
                 count    mean  median
day_type                              
non-working day     38  1969.9  1664.0
working day         82  2078.8  1868.5
Overall median: 1833.0
Monthly means: {'2011-01': 1231.9, '2011-02': 1722.0, '2011-03': 2066.0, '2011-04': 3162.3}
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 reuses the Topic 3 day-type summary.
- Line 2 recalls the Topic 2 overall median.
- Line 3 shows the monthly evidence for the Topic 4 story.
### <font color='green'>Outcome</font>

| Measure | Non-working day | Working day |
|:--|--:|--:|
| Observed days | 38 | 82 |
| Mean rentals per day, rounded | 1969.9 | 2078.8 |
| Median rentals per day | 1664.0 | 1868.5 |

> <font color='green'>**Therefore,**</font> Use the daily distribution and monthly trend to frame a staffing investigation rather than relying on one average. Obtain more recent, full-year local data before making a decision.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, one average does not describe every day well; the daily distribution and group comparison show variation.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Run an end-to-end exploratory data analysis on a real dataset | Inspect the real daily export and trace each conclusion to the data. |
| Clean, explore, aggregate, and visualise in one workflow | Parse and validate fields, summarise groups and show distributions. |
| Surface the key patterns and questions in the data | Demand varies and monthly means rise; investigate possible explanations. |
| Summarise the analysis as a short data story | State context, finding, action and limits. |
| **Practical value** | A team can identify which evidence to collect before a staffing decision. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
