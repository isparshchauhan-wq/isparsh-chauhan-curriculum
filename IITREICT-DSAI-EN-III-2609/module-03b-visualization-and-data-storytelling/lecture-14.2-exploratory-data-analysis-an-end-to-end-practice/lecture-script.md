# <font color='#1d4ed8'>Lecture Script: Exploratory Data Analysis: An End-to-End Practice</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Inspect the source | Run an end-to-end exploratory data analysis on a real dataset | 25 |
| 2 | Clean and aggregate | Clean, explore, aggregate, and visualise in one workflow | 30 |
| 3 | Compare patterns | Surface the key patterns and questions in the data | 30 |
| 4 | Tell the story | Summarise the analysis as a short data story | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on the cleaning decision and comparisons; reserve ten minutes for the final explanation.

## <font color='blue'>Scenario</font>

Imagine a Tata-style science outreach team preparing an educational display about penguin measurements. The team wants an accurate, compact description and an honest limitation.

> <font color="red">**🎯 Instructor Note**</font> The company and stakeholder are invented for teaching; the measurements are real Palmer Penguins data, not company data. Run from this lesson directory. Source and selection details are in `data/README.md`.

## <font color='blue'>Problem Statement</font>

A draft display reports one overall average without checking missing measurements or which species appear. Visitors could mistake that average for a description of every species.

> <font color='purple'>**What can the team accurately say about body mass in this selected set, and what should it qualify?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Is one overall average enough to describe all three species?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

Use Python, pandas and Matplotlib on one local CSV. Measurements are body mass in grams and flipper length in millimetres.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas | Read and inspect records and missing values. |
| 2 | pandas, Matplotlib | Select required fields, count exclusions and aggregate. |
| 3 | Matplotlib | Compare distributions and a relationship. |
| 4 | Summary table | Turn evidence and limits into a narrative. |

## <font color='blue'>How: Walking Through the display</font>

```mermaid
flowchart TD
    A["Topic 1: Inspect"] --> B["Topic 2: Clean and aggregate"]
    B --> C["Topic 3: Compare"]
    C --> D["Topic 4: Tell the story"]
    D --> E["Closing: Answer"]
```

## <font color='blue'>Topic 1: Inspect the data</font> `25 min`

> <font color='purple'>**What is in the file before we draw a conclusion?**</font>

### <font color='green'>Example: Load and inspect</font>

This purposive teaching subset contains the first 40 source rows for each species, in source order. It is not a random or population-representative sample. A row is a penguin record; a missing value is unknown, not zero.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 120 rows and eight columns; four measurement fields each have one missing value, and sex has six.

```python
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
raw = pd.read_csv("data/penguins_120.csv")
print("shape:", raw.shape)
print("columns:", ", ".join(raw.columns))
print(raw.isna().sum().to_string())
```

**Output**

```text
shape: (120, 8)
columns: species, island, bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g, sex, year
species              0
island               0
bill_length_mm       1
bill_depth_mm        1
flipper_length_mm    1
body_mass_g          1
sex                  6
year                 0
```

#### <font color='#c2410c'>Code Explanation</font>

- Import tools, read the selected records, then report dimensions, fields and null counts.

> <font color='green'>**Result**</font> The file has 120 records, with missing measurements and missing sex values. Missingness must be checked against the fields used for each question.

### <font color='green'>Extending it: Inspect the selection</font>

The source rows are selected by species rather than randomly; equal input counts are a design choice, not a population composition estimate.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 40 records for each species, reflecting the selection.

```python
counts = raw["species"].value_counts().sort_index()
print(counts.to_string())
ax = counts.plot.bar(color=["#3673a4", "#dd8946", "#4a9566"])
ax.set(title="Selected records by species", xlabel="Species", ylabel="Records")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig("images/01_species.png", dpi=200); plt.close()
print("Saved: images/01_species.png")
```

**Output**

```text
species
Adelie       40
Chinstrap    40
Gentoo       40
Saved: images/01_species.png
```

#### <font color='#c2410c'>Code Explanation</font>

- Count the selected records and plot the same counts; the chart is saved at 200 dpi.

<p align="center"><img src="images/01_species.png" alt="Bar chart with 40 selected records for each of three penguin species." width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does the equal species count show?

**Options:**
- A) The populations are equally large.
- B) The selection deliberately included 40 per species.
- C) All observations have complete measurements.
- D) The source contains only 120 records.

**Correct Answer:** B

**Explanation:**
- **A)** The selection cannot estimate population sizes.
- **B)** Correct: the selection takes the first 40 per species.
- **C)** Completeness needs a missing-value check.
- **D)** The source has 344 records.

## <font color='blue'>Topic 2: Clean, explore and aggregate</font> `30 min`

> <font color='purple'>**Which rows can answer the measurement question?**</font>

### <font color='green'>Example: Make the analysis set</font>

For this shared analysis, require species, body mass and flipper length. Keep `sex` even when it is missing because it is not used in these questions. Dropping a row here is a scoped analysis decision, not a correction of the original data.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one excluded record, 119 retained and five retained missing sex values; counts are 39, 40 and 40.

```python
needed = ["species", "body_mass_g", "flipper_length_mm"]
clean = raw.dropna(subset=needed).copy()
print("input:", len(raw), "excluded:", len(raw) - len(clean))
print("retained:", len(clean))
print("retained missing sex:", clean["sex"].isna().sum())
print(clean.groupby("species").size().to_string())
```

**Output**

```text
input: 120 excluded: 1
retained: 119
retained missing sex: 5
species
Adelie       39
Chinstrap    40
Gentoo       40
```

#### <font color='#c2410c'>Code Explanation</font>

- Drop only rows missing fields required for these comparisons, then report attrition and retained counts.

> <font color='green'>**Result**</font> The analysis reports its denominator and preserves records with missing unused sex values.

### <font color='green'>Extending it: Group and plot mean mass</font>

The mean is the sum of observed masses divided by the number of retained records in that species. It describes this subset; it does not establish a species-wide population mean.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect Gentoo to have the highest mean mass, about 5071.2 g.

```python
summary = clean.groupby("species").agg(n=("body_mass_g", "size"),
    mean_mass_g=("body_mass_g", "mean"),
    mean_flipper_mm=("flipper_length_mm", "mean")).round(1)
print(summary.to_string())
ax = summary["mean_mass_g"].plot.bar(color="#3673a4", ylim=(0, 6000))
ax.set(title="Mean body mass in retained records", xlabel="Species", ylabel="Mean mass (g)")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig("images/02_mean_mass.png", dpi=200); plt.close()
print("Saved: images/02_mean_mass.png")
```

**Output**

```text
            n  mean_mass_g  mean_flipper_mm
species                                    
Adelie     39       3717.3            186.3
Chinstrap  40       3745.0            194.3
Gentoo     40       5071.2            215.0
Saved: images/02_mean_mass.png
```

#### <font color='#c2410c'>Code Explanation</font>

- Group the cleaned records, show counts and means, and draw the mean mass chart from that table.

<p align="center"><img src="images/02_mean_mass.png" alt="Bar chart of mean body mass in grams by species for retained records." width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why keep a record with missing sex when its required measurements are present?

**Options:**
- A) Missing fields always mean zero.
- B) Sex predicts the mean.
- C) Sex is not needed for the stated comparisons.
- D) Removing it would change the source file.

**Correct Answer:** C

**Explanation:**
- **A)** Unknown is not zero.
- **B)** No predictive claim has been established.
- **C)** Correct: the analysis requires species, mass and flipper length.
- **D)** The source remains unchanged regardless of the analysis filter.

## <font color='blue'>Topic 3: Surface patterns and questions</font> `30 min`

> <font color='purple'>**What does the group mean hide?**</font>

### <font color='green'>Example: Look at the distribution</font>

A box shows the median and middle half of observed values; whiskers extend to values within 1.5 interquartile ranges and points beyond them are shown individually. A point is not automatically an error.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect overlapping observed ranges and a Gentoo median of 5075 g.

```python
groups = [clean.loc[clean["species"] == s, "body_mass_g"] for s in summary.index]
fig, ax = plt.subplots()
ax.boxplot(groups, tick_labels=summary.index)
ax.set(title="Body mass distribution in retained records", xlabel="Species", ylabel="Body mass (g)")
plt.tight_layout(); plt.savefig("images/03_mass_box.png", dpi=200); plt.close()
print("Saved: images/03_mass_box.png")
print(clean.groupby("species")["body_mass_g"].agg(["min", "median", "max"]).to_string())
```

**Output**

```text
Saved: images/03_mass_box.png
              min  median     max
species                          
Adelie     3150.0  3700.0  4675.0
Chinstrap  2700.0  3712.5  4800.0
Gentoo     4100.0  5075.0  6300.0
```

#### <font color='#c2410c'>Code Explanation</font>

- Plot each retained species distribution and report its minimum, median and maximum in grams.

<p align="center"><img src="images/03_mass_box.png" alt="Box plots showing body mass distributions in grams for each species." width="900"></p>

> <font color='green'>**Result**</font> Species groups differ in their observed distributions, and their ranges can overlap. Compare actual records as well as averages.

### <font color='green'>Extending it: Examine two measurements</font>

A scatter plot shows the paired measurements. Association in selected observational data does not establish cause. Species and island composition can also matter.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 119 paired points and variation within each species.

```python
fig, ax = plt.subplots()
for species, group in clean.groupby("species"):
    ax.scatter(group["flipper_length_mm"], group["body_mass_g"], label=species, alpha=0.7)
ax.set(title="Paired measurements in retained records", xlabel="Flipper length (mm)", ylabel="Body mass (g)")
ax.legend(title="Species"); plt.tight_layout()
plt.savefig("images/04_scatter.png", dpi=200); plt.close()
print("Saved: images/04_scatter.png")
print("paired records:", len(clean))
```

**Output**

```text
Saved: images/04_scatter.png
paired records: 119
```

#### <font color='#c2410c'>Code Explanation</font>

- Plot one point per retained record, preserving species labels and units.

<p align="center"><img src="images/04_scatter.png" alt="Scatter plot of body mass in grams against flipper length in millimetres, colored by species." width="900"></p>

Ask: How do patterns vary within each species? Does island or year affect the comparison? These are follow-up questions, not conclusions from this plot.

### <font color='purple'>Quiz 3</font>

**Question:** What can the scatter plot establish on its own?

**Options:**
- A) The selected records show an association in two measured variables.
- B) Longer flippers cause higher mass.
- C) Each species is equally common in nature.
- D) Every point represents a complete population.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: it displays paired observations in this selected set.
- **B)** A scatter plot alone cannot establish causation.
- **C)** Selection fixed the species counts.
- **D)** These are selected records, not the population.

## <font color='blue'>Topic 4: Build a short data story</font> `25 min`

> <font color='purple'>**How can the team communicate a finding without overstating it?**</font>

### <font color='green'>Example: Evidence and audience</font>

Start with a question, state a measured finding, show its evidence and end with a limitation and useful action. For a display, the action is to label the comparison and its scope, not to infer a business outcome.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 119 retained records and Gentoo to have the highest observed mean.

```python
print(summary[["n", "mean_mass_g"]].to_string())
print("total retained:", int(summary["n"].sum()))
print("highest observed mean:", summary["mean_mass_g"].idxmax())
```

**Output**

```text
            n  mean_mass_g
species                   
Adelie     39       3717.3
Chinstrap  40       3745.0
Gentoo     40       5071.2
total retained: 119
highest observed mean: Gentoo
```

#### <font color='#c2410c'>Code Explanation</font>

- Reuse the same grouped counts and means as evidence for the display.

> <font color='green'>**Result**</font> The highest mean in these retained records is Gentoo. This statement concerns the selected records, not every penguin.

### <font color='green'>Extending it: Draft and critique the narrative</font>

**Draft:** “In 119 retained records selected from the Palmer Penguins dataset, Gentoo had the highest mean body mass among the three species. The chart also shows variation within species. This deliberately selected subset is not population-representative; label the species, units, counts and selection on the display.”

#### <font color='#c2410c'>Logic Explanation</font>

- The result uses a group comparison and its denominator. The limitation prevents the selection from being mistaken for a population estimate.
- Ask learners to replace “highest mean” with “all Gentoo are heavier.” Why is that stronger claim unsupported? Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 4</font>

**Question:** Which narrative is best supported?

**Options:**
- A) All Gentoo penguins outweigh all others.
- B) Flipper length causes mass differences.
- C) The selected records represent population proportions.
- D) Gentoo has the highest mean mass in the retained subset, with selection limitations.

**Correct Answer:** D

**Explanation:**
- **A)** The group mean does not establish every individual comparison.
- **B)** The observations do not establish causation.
- **C)** The selection fixes equal starting counts.
- **D)** Correct: it states the comparison and its scope.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The team inspected the real file, retained rows complete for the chosen measurements, compared species and distributions, and turned the result into a qualified display statement.

### <font color='green'>Outcome</font>

| Evidence | Interpretation |
|:--|:--|
| Selected rows | 120 total, 40 per species by design |
| Retained paired measurements | 119 total; the group table gives the species counts |
| Group means | Gentoo is highest in this selected analysis |
| Scope | Purposive subset; no population or causal claim |

> <font color='green'>**Therefore,**</font> Show species-specific means with counts and units, and disclose the selection and excluded rows; one overall mean would hide group differences.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: one overall average is not enough to describe the three groups. It may still summarize the particular selected set when labeled.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| End-to-end analysis | Inspect, clean, compare and communicate the same real data. |
| One workflow | Apply a purpose-specific missing-value rule and aggregate retained records. |
| Patterns and questions | Compare distributions and examine paired measurements without assuming causation. |
| Short data story | State the finding, evidence, scope and action. |
| **Practical value** | A reader can judge both the result and its limits. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.

