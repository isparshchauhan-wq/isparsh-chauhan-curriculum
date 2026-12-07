# <font color='#1d4ed8'>Lecture Script: Feature Engineering Strategies</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Identify useful inputs | Explain why models learn from features, not raw data | 20 |
| 2 | Derive numeric features | Create new features from dates, text, and numeric columns | 30 |
| 3 | Encode categories | Encode categorical variables with one-hot and label encoding | 30 |
| 4 | Judge and prepare features | Judge which engineered features are likely to help a model<br>Prepare a feature set that the ML pipeline sessions ahead will consume | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Keep Topic 1 concise; allow time to inspect transformations and discuss the prediction-time boundary.

## <font color='blue'>Scenario</font>

A BigBasket-style grocery app wants to estimate whether an order will be returned. At checkout a mentor team has the date, item description, channel, priority, item count and basket value. The return outcome is recorded later.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; the 120 orders in `data/orders.csv` are invented for teaching and make no claim about the company.

## <font color='blue'>Problem Statement</font>

An analyst places the eventual return outcome among inputs. A model would appear to know the answer at checkout, but that information is unavailable then.

> <font color='purple'>**How can we make an informative order feature table that is available at checkout?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: Is the eventual return outcome a valid checkout feature? Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

We use Python and pandas to turn an order table into numeric inputs.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | DataFrame | Separate input values from the outcome |
| 2 | Dates, strings, arithmetic | Derive useful numeric columns |
| 3 | Indicators, mapping | Represent categories |
| 4 | Column selection | Judge and assemble inputs |

## <font color='blue'>How: Walking Through Grocery Orders</font>

```mermaid
flowchart LR
 A["Topic 1: Inputs"] --> B["Topic 2: Derive"] --> C["Topic 3: Encode"] --> D["Topic 4: Select"] --> E["Closing: Decide"]
```

## <font color='blue'>Topic 1: Feature Engineering</font> `20 min`

> <font color='purple'>**What information can a model use at the moment an order is placed?**</font>

### <font color='green'>Example: One order as inputs and outcome</font>

A feature is a measurable input supplied to a model. Raw observations can contain usable numeric values, text or dates, but a particular model needs a suitable representation; models learn patterns from the features supplied, not from inaccessible meaning in raw records. We predict return at checkout; `returned` is the later outcome (target), not an input. Run from this lecture directory.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The file has 120 rows; the first order has one item and a later return outcome of 1.

```python
import pandas as pd
df = pd.read_csv("data/orders.csv")
print("rows:", len(df))
print(df.iloc[0].to_string())
```

**Output**

```
rows: 120
order_date      2025-12-01
description           milk
channel              store
priority            medium
items                    1
basket_value           100
returned                 1
```

#### <font color="#c2410c">Code Explanation</font>

- Import pandas, load the fixed CSV and inspect one order and its later outcome.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

### <font color="green">Extending it: Identify the boundary</font>

At checkout the order date and item count exist. The return outcome arrives later. Supplying it as a feature would leak the answer. **Logic Explanation:** The availability time, not the numeric type, determines whether a value is eligible.

### <font color="purple">Quiz 1</font>

**Question:** Which value must stay outside checkout inputs?

**Options:**
- A) The eventual return outcome
- B) The checkout date
- C) The item count
- D) The order channel

**Correct Answer:** A

**Explanation:**
- **A)** It is the later target and would leak the answer.
- **B)** It is available at checkout.
- **C)** It is available at checkout.
- **D)** It is available at checkout.

## <font color='blue'>Topic 2: Feature Creation</font> `30 min`

> <font color='purple'>**How can dates, text and numbers become interpretable numeric inputs?**</font>

### <font color='green'>Example: Calendar and text features</font>

Extract weekday with Monday = 0 and Sunday = 6, and count whitespace-separated words. These weekday numbers are labels, not ranks: treating them as ordinary numeric measurements imposes distances and misses the Sunday–Monday adjacency. A word count is a simple representation; it loses the identity and context of words.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The first three weekdays are 0, 1, 2 and their word counts are 1, 3, 2.

```python
date = pd.to_datetime(df["order_date"])
df["weekday"] = date.dt.dayofweek
df["word_count"] = df["description"].str.split().str.len()
print(df[["order_date", "weekday", "description", "word_count"]].head(3).to_string(index=False))
```

**Output**

```
order_date  weekday       description  word_count
2025-12-01        0              milk           1
2025-12-02        1 whole grain bread           3
2025-12-03        2          tea bags           2
```

#### <font color="#c2410c">Code Explanation</font>

- Parse the date, create weekday and word-count columns, then inspect three rows.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

<p align="center"><img src="images/weekday.png" alt="Counts of orders by weekday" width="900"></p>

<p align="center"><img src="images/words.png" alt="Counts of orders by description word count" width="900"></p>

### <font color="green">Extending it: Value per item</font>

Divide basket value by item count. All counts in this teaching dataset are positive; in real data check zero and missing denominators first.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The first three values per item are 100, 625 and 478.

```python
df["value_per_item"] = df["basket_value"] / df["items"]
print(df[["basket_value", "items", "value_per_item"]].head(3).to_string(index=False))
```

**Output**

```
 basket_value  items  value_per_item
          100      1           100.0
         5000      8           625.0
          956      2           478.0
```

#### <font color="#c2410c">Code Explanation</font>

- Divide each basket value by its item count and inspect the derived values.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

<p align="center"><img src="images/items.png" alt="Distribution of item counts per order" width="900"></p>

### <font color="purple">Quiz 2</font>

**Question:** What does a description word count preserve?

**Options:**
- A) The complete meaning
- B) The number of whitespace-separated words
- C) The order of all words
- D) The customer outcome

**Correct Answer:** B

**Explanation:**
- **A)** The meaning is not retained.
- **B)** It counts tokens separated by whitespace.
- **C)** The count does not preserve order.
- **D)** It does not encode the outcome.

## <font color='blue'>Topic 3: Encoding Categorical Variables</font> `30 min`

> <font color='purple'>**How should category values become numbers without inventing an order?**</font>

### <font color='green'>Example: One-hot channel</font>

Channel has no natural ranking. One-hot encoding creates one indicator per category. Each order has a 1 for its channel and 0 for the others.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The first channel is store and the next two are web, so their corresponding indicators are 1.

```python
channels = pd.get_dummies(df["channel"], prefix="channel", dtype=int)
print(channels.head(3).to_string(index=False))
```

**Output**

```
 channel_app  channel_store  channel_web
           0              1            0
           0              0            1
           0              0            1
```

#### <font color="#c2410c">Code Explanation</font>

- Create numeric indicator columns for channel and display three rows.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

<p align="center"><img src="images/channel.png" alt="Counts of orders by channel" width="900"></p>

### <font color="green">Extending it: Label or ordinal encoding</font>

Priority has an intended order: low, medium, high. Map it to 0, 1, 2. This represents ranking, but the numbers also impose equal numerical gaps on models that use distances; this assumption may not fit. Label encoding unordered channels as 0, 1, 2 would invent a rank and distances; prefer one-hot for this nominal example. An integer category code is not automatically an ordinal measurement.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Medium maps to 1 and high maps to 2 for the next two rows.

```python
priority_map = {"low": 0, "medium": 1, "high": 2}
df["priority_code"] = df["priority"].map(priority_map)
print(df[["priority", "priority_code"]].head(3).to_string(index=False))
```

**Output**

```
priority  priority_code
  medium              1
    high              2
    high              2
```

#### <font color="#c2410c">Code Explanation</font>

- Apply the explicit ordered mapping and inspect the result.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

### <font color="purple">Quiz 3</font>

**Question:** Which encoding avoids an arbitrary order for channel?

**Options:**
- A) Alphabetical integer labels
- B) A return outcome
- C) One-hot indicators
- D) An item count

**Correct Answer:** C

**Explanation:**
- **A)** Integers impose numerical relationships.
- **B)** The target leaks the answer.
- **C)** Indicators represent separate nominal categories.
- **D)** Item count is a different feature.

## <font color='blue'>Topic 4: Judge and Prepare Features</font> `30 min`

> <font color='purple'>**Which candidate features are available, meaningful and ready to assemble?**</font>

### <font color='green'>Example: Judge candidate inputs</font>

Consider availability at checkout, plausible relevance, missingness and redundancy. Weekday might capture a timing pattern; word count might be weak or useful. Value per item may express basket composition, but the outlier can matter. These are hypotheses, not evidence of predictive improvement. Compare candidate sets on held-out data in a suitable later evaluation; associations and this invented sample do not prove benefit or causation. Exclude `returned` and any post-checkout information. Identifiers need a reason to be included; they can memorise records rather than generalise.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> There are no missing engineered values; items range from 1 to 8 and the largest basket is 5000.

```python
print("missing values:", df[["weekday", "word_count", "value_per_item", "priority_code"]].isna().sum().sum())
print("item range:", df["items"].min(), "to", df["items"].max())
print("largest basket:", df["basket_value"].max())
```

**Output**

```
missing values: 0
item range: 1 to 8
largest basket: 5000
```

#### <font color="#c2410c">Code Explanation</font>

- Check missing engineered values, range and the extreme basket before using the candidates.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

### <font color="green">Extending it: Assemble the feature table</font>

The declared channel and weekday categories below are the example schema, not categories learned from later data. One-hot weekday indicators avoid imposing a numeric rank; they do not explicitly capture the weekly cycle. In a real workflow determine any learned category vocabulary from training data only, preserve the same column order, and define how missing or unseen categories will be handled. Keep the target separate and align rows. No model is fitted here.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> X has 120 rows and 14 columns, with the target separate and aligned.

```python
channel_cols = ["channel_app", "channel_store", "channel_web"]
weekday_cols = [f"weekday_{day}" for day in range(7)]
weekdays = pd.get_dummies(df["weekday"], prefix="weekday", dtype=int)
X = pd.concat([df[["word_count", "items", "value_per_item", "priority_code"]], weekdays.reindex(columns=weekday_cols, fill_value=0), channels.reindex(columns=channel_cols, fill_value=0)], axis=1)
y = df["returned"].copy()
print("X shape:", X.shape, "target shape:", y.shape)
print("X columns:", ", ".join(X.columns))
print("target in X:", "returned" in X.columns)
print("aligned:", X.index.equals(y.index))
```

**Output**

```
X shape: (120, 14) target shape: (120,)
X columns: word_count, items, value_per_item, priority_code, weekday_0, weekday_1, weekday_2, weekday_3, weekday_4, weekday_5, weekday_6, channel_app, channel_store, channel_web
target in X: False
aligned: True
```

#### <font color="#c2410c">Code Explanation</font>

- Select numeric candidates, append weekday and channel indicators in a fixed schema, separate the target and check alignment.

> <font color="green">**Result**</font> The displayed values are derived from the same orders.

### <font color="purple">Quiz 4</font>

**Question:** Which action best avoids target leakage?

**Options:**
- A) Include the return outcome in X
- B) Choose a feature just because it correlates with the target
- C) Encode a post-return status as a predictor
- D) Exclude information unavailable at checkout from X

**Correct Answer:** D

**Explanation:**
- **A)** It directly reveals the target.
- **B)** Correlation alone does not establish availability.
- **C)** Post-return status is unavailable at prediction time.
- **D)** The boundary keeps later information out of inputs.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

At checkout, identify the information the model may receive (Topic 1), derive weekday, word count and value per item (Topic 2), encode nominal channel and ordered priority deliberately (Topic 3), then inspect and assemble candidate inputs with the target kept separate (Topic 4).

### <font color='green'>Outcome</font>

| Check | Candidate table | Leaky table |
|:--|:--|:--|
| Checkout information | Included | May be included |
| Later return outcome as input | Excluded | Included |
| Ready for fair evaluation | Candidate for later evaluation | No |

> <font color='green'>**Therefore,**</font> Assemble available, interpretable numeric inputs and evaluate their value later; a feature table alone does not establish predictive performance.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: the eventual outcome is not a valid checkout feature.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Features and raw data | A model receives represented inputs. |
| Dates, text, numbers | Derive weekday, word count and value per item. |
| Categorical encoding | Use indicators for nominal categories and ordered codes only when their meaning is justified. |
| Judging features | Consider availability and relevance; validate usefulness on held-out data. |
| Preparing a feature set | Keep a consistent numeric schema and separate the target. |
| **Practical value** | Prepare candidate inputs without giving away the answer. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
