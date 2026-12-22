# <font color='#1d4ed8'>Lecture Script: Introduction to Data Science: NumPy and Pandas</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Shapes, creation and indexing | Introduction to NumPy: mental model (shapes, vectorization, broadcasting), array creation, indexing, and aggregation | 20 |
| 2 | Vectorization, broadcasting and aggregation | NumPy objective continued | 20 |
| 3 | Series, DataFrame and loc | Pandas for tabular data: understanding DataFrame and Series, selecting data (loc), filtering, and data assignment | 20 |
| 4 | Filtering and assignment | Pandas objective continued | 22 |
| — | Closing: Outcome & Summary | | 8 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on shape alignment and on explaining the difference between selection and assignment.

## <font color='blue'>Scenario</font>

A mentor uses a BigBasket-style grocery order desk as a familiar setting. A team wants to identify larger orders for a careful review.

> <font color="red">**🎯 Instructor Note**</font> All data is invented for teaching; no claim is made about the company. The 120 rows are in `data/orders.csv`. Run code from the lecture directory in one Python session.

## <font color='blue'>Problem Statement</font>

A team looks only at the number of items in an order and misses an order with a high total value. The wrong orders may be reviewed.

> <font color='purple'>**How can the team calculate order values and select orders worth at least 500 for review?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: Is the order with the most units necessarily the highest value? Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | NumPy array, shape, indexing | Represent and select numbers |
| 2 | Vector operations, broadcasting, sum | Compute values across arrays |
| 3 | pandas Series, DataFrame, loc | Work with labelled tables |
| 4 | Boolean masks, loc assignment | Select and label rows |

## <font color='blue'>How: Walking Through the order desk</font>

```mermaid
flowchart LR
    A["Topic 1: Arrays"] --> B["Topic 2: Calculations"]
    B --> C["Topic 3: Labels"]
    C --> D["Topic 4: Review selection"]
    D --> E["Closing: Decision"]
```

## <font color='blue'>Topic 1: NumPy shapes, creation and indexing</font> `20 min`

> <font color='purple'>**How can we keep units and prices together in a predictable shape?**</font>

### <font color='green'>Example: Four orders in an array</font>

An array stores values in an orderly grid. A shape is a tuple giving the size of each axis: rows first, columns second. Positions start at zero.

**Predict before running: What will happen?**

```python
import numpy as np
import pandas as pd
orders = pd.read_csv("data/orders.csv")
a = orders.loc[:3, ["units", "price"]].to_numpy()
print(a)
print("shape:", a.shape)
```

**Output**

```text
[[  0 100]
 [  2  50]
 [  5 100]
 [  9 150]]
shape: (4, 2)
```

#### <font color='#c2410c'>Code Explanation</font>

- Import the libraries and read the local CSV.
- Select the first four rows and two numeric columns, convert to an array, and display its shape.

> <font color='green'>**Result**</font> Four rows and two columns record units and price.

<p align="center"><img src="images/01.png" alt="Bar chart of units in the first four orders" width="900"></p>
### <font color='green'>Extending it: Index a cell and create an array</font>

A list can be converted directly; `a[1, 0]` selects row position 1 and column position 0. The slice excludes its stop position.

**Predict before running: What will happen?**

```python
small = np.array([10, 20, 30])
print("created:", small)
print("second order units:", a[1, 0])
print("first two prices:", a[:2, 1])
```

**Output**

```text
created: [10 20 30]
second order units: 2
first two prices: [100  50]
```

#### <font color='#c2410c'>Code Explanation</font>

- Create a one-dimensional array and select a cell and a column slice.

> <font color='green'>**Result**</font> The second order has two units; the first two prices are selected.

### <font color='purple'>Quiz 1</font>

**Question:** What is the shape of a four-row, two-column array?

**Options:**
- A) (4, 2)
- B) (2, 4)
- C) (4,)
- D) (8, 2)

**Correct Answer:** A

**Explanation:**
- **A)** Correct: rows then columns.
- **B)** This reverses the axes.
- **C)** This describes one axis.
- **D)** There are not eight rows.

## <font color='blue'>Topic 2: Vectorization, broadcasting and aggregation</font> `20 min`

> <font color='purple'>**How can these paired numbers become order values without a separate calculation for each row?**</font>

### <font color='green'>Example: Compute values together</font>

Vectorization applies an operation to whole arrays. Matching positions multiply together. Broadcasting lets a scalar act across all elements; compatible dimensions are compared from the right, with dimensions equal or one of them equal to 1.

**Predict before running: What will happen?**

```python
values = a[:, 0] * a[:, 1]
print("values:", values)
print("total:", values.sum())
print("average:", values.mean())
```

**Output**

```text
values: [   0  100  500 1350]
total: 1950
average: 487.5
```

#### <font color='#c2410c'>Code Explanation</font>

- Multiply corresponding units and prices, then aggregate with sum and mean.

> <font color='green'>**Result**</font> The four values total 1950 and average 487.5.

<p align="center"><img src="images/02.png" alt="Bar chart of calculated values for the first four orders" width="900"></p>
### <font color='green'>Extending it: A common adjustment</font>

Suppose each displayed value is increased by the same 10 units of currency. This is an illustrative calculation, not a change to the original data.

**Predict before running: What will happen?**

```python
adjusted = values + 10
print("adjusted:", adjusted)
print("original:", values)
```

**Output**

```text
adjusted: [  10  110  510 1360]
original: [   0  100  500 1350]
```

#### <font color='#c2410c'>Code Explanation</font>

- Broadcast a scalar across the vector; the original vector remains unchanged.

> <font color='green'>**Result**</font> Each value increases by 10 in the new array.

### <font color='purple'>Quiz 2</font>

**Question:** What does adding a scalar to a NumPy array do?

**Options:**
- A) Adds only to the first item
- B) Adds it to every element
- C) Adds a new row
- D) Changes the array shape

**Correct Answer:** B

**Explanation:**
- **A)** A scalar is not restricted to the first item.
- **B)** Correct: the scalar broadcasts.
- **C)** No row is added.
- **D)** The shape is unchanged.

## <font color='blue'>Topic 3: Series, DataFrame and loc selection</font> `20 min`

> <font color='purple'>**How can labels make the same orders easier to find and interpret?**</font>

### <font color='green'>Example: Name the rows and columns</font>

A DataFrame is a two-dimensional labelled table. A Series is a one-dimensional labelled sequence, such as one column. `loc` selects by labels, not integer position; a label slice includes both endpoints when present.

**Predict before running: What will happen?**

```python
table = orders.set_index("order_id")
units = table["units"]
print("types:", type(table).__name__, type(units).__name__)
print(table.loc[101:103, ["city", "units"]].to_string())
```

**Output**

```text
types: DataFrame Series
            city  units
order_id               
101         Pune      0
102        Delhi      2
103       Mumbai      5
```

#### <font color='#c2410c'>Code Explanation</font>

- Set order IDs as labels and select one column as a Series.
- Select labels 101 through 103 and two named columns with loc.

> <font color='green'>**Result**</font> The labelled selection includes all three endpoint labels.

<p align="center"><img src="images/03.png" alt="Bar chart of total units by city across all orders" width="900"></p>
### <font color='green'>Extending it: One labelled value</font>

**Predict before running: What will happen?**

```python
print("order 102 price:", table.loc[102, "price"])
print("series label 102:", units.loc[102])
```

**Output**

```text
order 102 price: 50
series label 102: 2
```

#### <font color='#c2410c'>Code Explanation</font>

- Select one value from the DataFrame and one from the Series using the same label.

> <font color='green'>**Result**</font> Order 102 has price 50 and two units.

### <font color='purple'>Quiz 3</font>

**Question:** What does table.loc[102, "price"] use to find a cell?

**Options:**
- A) Second row position and second column
- B) A Boolean mask only
- C) Row and column labels
- D) The array shape

**Correct Answer:** C

**Explanation:**
- **A)** 102 is a label, not necessarily a position.
- **B)** A mask is optional, not required.
- **C)** Correct: loc selects labels.
- **D)** Shape does not identify this cell.

## <font color='blue'>Topic 4: Filtering and assignment</font> `22 min`

> <font color='purple'>**How can we find and mark the orders that need review?**</font>

### <font color='green'>Example: Calculate and filter</font>

A Boolean mask contains one True or False per row. Assign a new column on the original table, then use `loc` with the mask and named columns.

**Predict before running: What will happen?**

```python
table["value"] = table["units"] * table["price"]
mask = table["value"] >= 500
print(table.loc[101:104, ["units", "price", "value"]].to_string())
print("orders for review:", int(mask.sum()))
```

**Output**

```text
          units  price  value
order_id                     
101           0    100      0
102           2     50    100
103           5    100    500
104           9    150   1350
orders for review: 50
```

#### <font color='#c2410c'>Code Explanation</font>

- Multiply aligned columns and assign the result.
- Build the threshold mask, inspect four labelled rows, and count True values.

> <font color='green'>**Result**</font> The mask selects orders with values of at least 500.

<p align="center"><img src="images/04.png" alt="Bar chart of total order value by city" width="900"></p>
### <font color='green'>Extending it: Assign a review label</font>

Use `loc` to update matching rows in the original table. Avoid assigning to a temporary filtered slice: it may not update the original table as intended.

**Predict before running: What will happen?**

```python
table["review"] = "no"
table.loc[mask, "review"] = "yes"
print(table.loc[101:104, ["value", "review"]].to_string())
```

**Output**

```text
          value review
order_id              
101           0     no
102         100     no
103         500    yes
104        1350    yes
```

#### <font color='#c2410c'>Code Explanation</font>

- Set a default and update the matching rows directly on the table.

> <font color='green'>**Result**</font> The threshold includes the order valued exactly 500.

### <font color='purple'>Quiz 4</font>

**Question:** Which assignment marks matching rows in table itself?

**Options:**
- A) table[mask] = "yes"
- B) mask = "yes"
- C) table.loc[:, "review"] = mask.sum()
- D) table.loc[mask, "review"] = "yes"

**Correct Answer:** D

**Explanation:**
- **A)** This overwrites every column of selected rows.
- **B)** This replaces the mask variable.
- **C)** This assigns a count to all rows.
- **D)** Correct: loc targets selected rows and the review column.

## <font color='blue'>Closing: Outcome & Summary</font> `8 min`

The first four rows form a two-column NumPy array. Multiply its columns to calculate values; use labelled pandas rows to inspect and filter; assign a review flag to the matching rows.

**Predict before running: What will happen?**

```python
print(table.loc[[102, 104], ["units", "price", "value", "review"]].to_string())
```

**Output**

```text
          units  price  value review
order_id                            
102           2     50    100     no
104           9    150   1350    yes
```

#### <font color='#c2410c'>Code Explanation</font>

- Compare two labelled orders, using the vectorized value and the assigned review flag.
### <font color='green'>Outcome</font>

| Measure | Order 102 | Order 104 |
|:--|--:|--:|
| Units | 2 | 9 |
| Value | 100 | 1350 |
| Review | no | yes |

> <font color='green'>**Therefore,**</font> Calculate value from both units and price, then select and label values of at least 500; a threshold supports a consistent review list.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, most units alone does not guarantee highest value; prices differ. In the first four rows, the zero-unit order has a price but zero value.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| NumPy | Create and index arrays, check shapes, calculate with vectorization and broadcasting, and aggregate. |
| Pandas | Use Series and DataFrames, select with loc, filter with a mask, and assign on the original table. |
| **Practical value** | Create a repeatable review list from tabular records. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
