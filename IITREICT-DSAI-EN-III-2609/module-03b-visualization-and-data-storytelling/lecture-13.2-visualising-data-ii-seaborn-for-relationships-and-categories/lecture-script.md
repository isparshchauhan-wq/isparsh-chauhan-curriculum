# <font color='#1d4ed8'>Lecture Script: Visualising Data II: Seaborn for Relationships and Categories</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Set up Seaborn and map rows | Use Seaborn for relationship and category plots | 20 |
| 2 | Explore numeric relationships | Plot correlations with scatter and pair plots | 35 |
| 3 | Compare areas | Compare categories with bar and count plots | 35 |
| 4 | Match chart to question | Choose a chart that fits the question | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Give learners time to interpret the scatter and pair plots and distinguish counts from means.

## <font color='blue'>Scenario</font>

At a Swiggy-style food delivery app, a team compares delivery distances and times across three invented area types.

| Decision | Evidence needed |
|:--|:--|
| Investigate delivery time | Individual distance and time pairs |
| Compare areas | Numbers of orders and typical delivery time |

> <font color="red">**🎯 Instructor Note**</font> The 120 orders in [orders.csv](data/orders.csv) are invented for teaching. Swiggy is only a setting; the data makes no claim about the company. Run from the lecture directory with pandas, Seaborn and Matplotlib installed. The examples were verified with pandas 3.1.1, Seaborn 0.13.2 and Matplotlib 3.11.2; `errorbar=None` needs Seaborn 0.12 or later.

## <font color='blue'>Problem Statement</font>

A manager sees a tall bar and assumes that the area has both more orders and slower deliveries. The team sends resources to the wrong question.

> <font color='purple'>**Which charts separate the distance-time relationship, the number of orders, and the average delivery time by area?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Can one bar chart show both the number of orders and their average delivery time?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

Each CSV row is one order. Seaborn maps named columns to visual marks.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas, seaborn, matplotlib | Load rows and draw a scatter plot |
| 2 | `scatterplot`, `pairplot`, `corr` | Inspect numeric pairs and a correlation |
| 3 | `countplot`, `barplot` | Count orders and compare means |
| 4 | chart selection | Match the mark and summary to the question |

## <font color='blue'>How: Walking Through Delivery Orders</font>

```mermaid
flowchart LR
    A["Topic 1<br>Map rows"] --> B["Topic 2<br>Explore pairs"]
    B --> C["Topic 3<br>Compare areas"]
    C --> D["Topic 4<br>Choose charts"]
    D --> E["Closing<br>Answer"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

## <font color='blue'>Topic 1: Map Orders to Marks</font> `20 min`

> <font color='purple'>**How can each order become a point with a distance and a delivery time?**</font>

### <font color='green'>Example: Load the orders</font>

> <font color="red">**🎯 Instructor Note**</font> Expect 120 rows and four columns. Give learners 30 seconds to respond in chat.


**Predict before running: What will happen?**

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("data/orders.csv")
sns.set_theme(style="whitegrid")
print("Rows:", len(df))
print("Columns:", ", ".join(df.columns))
```

**Output**

```text
Rows: 120
Columns: order_id, area, distance_km, delivery_min
```

#### <font color="#c2410c">Code Explanation</font>

- Imports load the CSV and supply plotting tools.
- The final lines set the visual theme and inspect the table.

> <font color='green'>**Result**</font> The dataset has one row per order and two numeric measures to compare.

### <font color='green'>Extending it: A first relationship plot</font>

> <font color='purple'>**What does one dot represent?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each dot represents an order; overlapping dots may hide repeated values.


**Predict before running: What will happen?**

```python
fig, ax = plt.subplots(figsize=(7, 4))
sns.scatterplot(data=df, x="distance_km", y="delivery_min", ax=ax)
ax.set(title="Delivery time and distance", xlabel="Distance (km)", ylabel="Delivery time (min)")
fig.tight_layout()
fig.savefig("images/scatter.png", dpi=200)
plt.close(fig)
print("Saved scatter.png")
```

**Output**

```text
Saved scatter.png
```

#### <font color="#c2410c">Code Explanation</font>

- `scatterplot` maps each pair to a dot; labels give the units.
- The figure is saved at 200 dpi and closed.

<p align="center"><img src="images/scatter.png" alt="Scatter plot of distance and delivery time for 120 invented orders, with an upward pattern and one high-time short-distance point." width="900"></p>

> <font color='green'>**Result**</font> Longer trips generally take longer, with variation and a high-time short-distance point.

### <font color="purple">Quiz 1</font>

**Question:** What does a dot represent?

**Options:**
- A) One order with its distance and time
- B) The average time for an area
- C) The number of areas
- D) A causal effect

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the pair is taken from one row.
- **B)** Wrong: the dot is not a group mean.
- **C)** Wrong: a dot represents an order.
- **D)** Wrong: a plot does not establish causation.


## <font color='blue'>Topic 2: Explore Numeric Relationships</font> `35 min`

> <font color='purple'>**How strong is the association, and what changes when we inspect several numeric variables together?**</font>

### <font color='green'>Example: Correlation and scatter</font>

Pearson correlation describes linear association from $-1$ to $1$; it does not prove that distance causes time. Outliers and non-linear patterns can change its interpretation. Use the scatter as well as the coefficient.

> <font color="red">**🎯 Instructor Note**</font> Predict a positive association from the scatter. The coefficient summarises the rows; it does not show every point.


**Predict before running: What will happen?**

```python
r = df["distance_km"].corr(df["delivery_min"])
print(f"Pearson r: {r:.3f}")
```

**Output**

```text
Pearson r: 0.865
```

#### <font color="#c2410c">Code Explanation</font>

- `corr` computes Pearson correlation between the two numeric columns.
- The print rounds the value to three decimals.

> <font color='green'>**Result**</font> The positive coefficient agrees with the general upward pattern; it does not establish a cause.

### <font color='green'>Extending it: Compare numeric pairs</font>

A pair plot creates a grid. Off-diagonal panels show the two variables in each order; the diagonal shows each variable's distribution. Here only two measures are selected, excluding the identifier.

> <font color="red">**🎯 Instructor Note**</font> Expect a 2-by-2 grid with mirrored scatter panels and two diagonal histograms.


**Predict before running: What will happen?**

```python
g = sns.pairplot(df, vars=["distance_km", "delivery_min"],
                 diag_kind="hist", height=2.7, plot_kws={"alpha": 0.6})
g.fig.suptitle("Distance and delivery time", y=1.02)
g.savefig("images/pair.png", dpi=200, bbox_inches="tight")
plt.close(g.fig)
print("Saved pair.png")
```

**Output**

```text
Saved pair.png
```

#### <font color="#c2410c">Code Explanation</font>

- `vars` selects meaningful measures; `diag_kind` uses histograms.
- The grid is saved and closed.

<p align="center"><img src="images/pair.png" alt="Pair plot showing distributions of distance and delivery time and their mirrored scatter plots." width="900"></p>

> <font color='green'>**Result**</font> The pair grid lets us inspect both distributions and the relationship without treating order IDs as measurements.

### <font color='green'>Extending it: Reveal area groups</font>

> <font color="red">**🎯 Instructor Note**</font> Predict three colours, one per area. The Remote group is small, so interpret it cautiously.


**Predict before running: What will happen?**

```python
fig, ax = plt.subplots(figsize=(7, 4))
sns.scatterplot(data=df, x="distance_km", y="delivery_min", hue="area", ax=ax)
ax.set(title="Delivery time by distance and area", xlabel="Distance (km)", ylabel="Delivery time (min)")
fig.tight_layout()
fig.savefig("images/scatter_area.png", dpi=200)
plt.close(fig)
print("Saved scatter_area.png")
```

**Output**

```text
Saved scatter_area.png
```

#### <font color="#c2410c">Code Explanation</font>

- `hue` maps area to colour while retaining each numeric pair.
- The legend identifies the groups.

<p align="center"><img src="images/scatter_area.png" alt="Scatter plot of distance and time with points coloured by area." width="900"></p>

> <font color='green'>**Result**</font> Colour identifies areas but cannot prevent overlap or establish why a difference occurs.

### <font color="purple">Quiz 2</font>

**Question:** Which statement about correlation is justified?

**Options:**
- A) It proves distance causes delay.
- B) A positive value indicates a positive linear association.
- C) It measures the number of orders.
- D) It always reveals a curved pattern.

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: association does not establish cause.
- **B)** Correct: the sign describes linear direction.
- **C)** Wrong: correlation is not a count.
- **D)** Wrong: Pearson correlation can miss non-linear patterns.


## <font color='blue'>Topic 3: Compare Areas</font> `35 min`

> <font color='purple'>**The dots show pairs. How many orders belong to each area, and how do their average times compare?**</font>

### <font color='green'>Example: Count orders</font>

`countplot` counts rows per category. Set a shared category order to make later comparisons easy.

> <font color="red">**🎯 Instructor Note**</font> Predict which area has fewest orders. The heights are counts, not minutes.


**Predict before running: What will happen?**

```python
order = ["Metro", "Town", "Remote"]
fig, ax = plt.subplots(figsize=(7, 4))
sns.countplot(data=df, x="area", order=order, color="steelblue", ax=ax)
ax.set(title="Orders by area", xlabel="Area", ylabel="Number of orders")
fig.tight_layout()
fig.savefig("images/count.png", dpi=200)
plt.close(fig)
print(df["area"].value_counts().reindex(order).to_string())
```

**Output**

```text
area
Metro     60
Town      55
Remote     5
```

#### <font color="#c2410c">Code Explanation</font>

- `order` fixes the category order; `countplot` counts rows.
- The printed counts provide exact values for the bars.

<p align="center"><img src="images/count.png" alt="Count plot showing 60 Metro, 55 Town and 5 Remote orders." width="900"></p>

> <font color='green'>**Result**</font> Remote has only five orders, so its summary is based on fewer observations.

### <font color='green'>Extending it: Compare mean delivery time</font>

`barplot` estimates the mean of the numeric `y` values per area by default. Set `errorbar=None` to focus on the mean; the bars do not display uncertainty or individual variation.

> <font color="red">**🎯 Instructor Note**</font> Predict whether the tallest count bar must also be the tallest mean-time bar. It need not be.


**Predict before running: What will happen?**

```python
fig, ax = plt.subplots(figsize=(7, 4))
sns.barplot(data=df, x="area", y="delivery_min", order=order,
            errorbar=None, color="teal", ax=ax)
ax.set(title="Mean delivery time by area", xlabel="Area", ylabel="Mean delivery time (min)")
fig.tight_layout()
fig.savefig("images/bar.png", dpi=200)
plt.close(fig)
print(df.groupby("area")["delivery_min"].mean().reindex(order).round(2).to_string())
```

**Output**

```text
area
Metro     35.92
Town      32.80
Remote    35.00
```

#### <font color="#c2410c">Code Explanation</font>

- `barplot` computes a mean for each area; error bars are deliberately omitted.
- The group means are printed to two decimal places.

<p align="center"><img src="images/bar.png" alt="Bar plot comparing the mean delivery time in minutes for Metro, Town and Remote orders." width="900"></p>

> <font color='green'>**Result**</font> These heights are mean minutes, not counts. The small Remote group and hidden spread limit comparisons; inspect individual observations and gather more data before acting.

### <font color='green'>Extending it: Compare the denominators</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners why the mean alone cannot show how many rows produced it.


**Predict before running: What will happen?**

```python
summary = df.groupby("area")["delivery_min"].agg(["size", "mean"]).reindex(order)
print(summary.round(2).to_string())
```

**Output**

```text
        size   mean
area               
Metro     60  35.92
Town      55  32.80
Remote     5  35.00
```

#### <font color="#c2410c">Code Explanation</font>

- `size` counts rows and `mean` calculates mean minutes for the same group.
- `reindex` keeps the chart order.

> <font color='green'>**Result**</font> Reading sample size alongside the mean keeps the rare category visible.

### <font color="purple">Quiz 3</font>

**Question:** What does the height of the mean-time bar encode?

**Options:**
- A) Number of orders
- B) Total delivery minutes
- C) Mean delivery minutes per order
- D) Maximum delivery time

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: that is the count plot.
- **B)** Wrong: the estimator here is the mean.
- **C)** Correct: the bar summarises the numeric y values.
- **D)** Wrong: no maximum estimator was specified.


## <font color='blue'>Topic 4: Choose a Chart</font> `20 min`

> <font color='purple'>**Which chart answers each part of the manager's question?**</font>

### <font color='green'>Example: Choose by data and question</font>

| Question | Chart | Reason |
|:--|:--|:--|
| Do distance and time move together? | Scatter | Shows individual numeric pairs |
| Which relationships occur among numeric measures? | Pair plot | Shows a grid of pairs and distributions |
| How many orders are in each area? | Count plot | Counts rows by category |
| What is the mean time in each area? | Bar plot | Compares a numeric summary by category |

#### <font color='#c2410c'>Logic Explanation</font>

Start with the question and identify whether it asks about pairs, counts, or a summary. Check axes, units and group sizes before interpreting.

> <font color='green'>**Result**</font> One chart does not answer all three questions without changing what its marks encode.

### <font color='green'>Extending it: Test a choice</font>

A manager asks which area has more orders. Choose the count plot; a bar plot of mean time answers a different question even if both use bars. For a mean comparison, show group sizes and examine spread too.

#### <font color='#c2410c'>Logic Explanation</font>

Count plot bars count rows. Mean-time bars summarise a measured value; their units are minutes.


### <font color="purple">Quiz 4</font>

**Question:** Which chart directly shows each order’s distance-time pair?

**Options:**
- A) Count plot
- B) Mean-time bar plot
- C) A table of area names
- D) Scatter plot

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: counts discard numeric pairs.
- **B)** Wrong: group means hide individual pairs.
- **C)** Wrong: area names contain no numeric pair.
- **D)** Correct: each dot represents a pair.


## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The scatter maps each order's distance and time. The pair plot broadens the numeric view; the count plot shows how many orders each area has; and the bar plot shows mean minutes. Choose the chart according to the question.

### <font color='green'>Outcome</font>

| Question | Chart | What its height or mark means |
|:--|:--|:--|
| Distance and time | Scatter | One dot is one order |
| Order volume | Count plot | Height is order count |
| Average delivery time | Bar plot | Height is mean minutes |

> <font color='green'>**Therefore,**</font> use separate relationship, count and mean views to avoid confusing volume with time. These invented observations show association, not cause; the small Remote group needs more evidence.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: a single ordinary bar height cannot simultaneously encode both count and mean time. Compare the labelled count and mean plots.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Seaborn relationship and category plots | Map DataFrame columns to marks with named arguments. |
| Scatter and pair plots | Inspect numeric pairs and distributions alongside correlation. |
| Bar and count plots | A count plot counts rows; the bar plot here shows mean time. |
| Choose a chart | Match the chart and its units to the question. |
| **Practical value** | Compare volume, time and relationships without confusing the measures. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.

