# <font color='#1d4ed8'>Lecture Script: Advanced Data Structures and Error Handling</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Sort and copy lists | Advanced List operations (sorting, copying) | 20 |
| 2 | Create and access dictionaries | Dictionaries: creation, accessing values, methods, nested dictionaries, and merging | 20 |
| 3 | Nest and merge dictionaries | Continuation of the dictionary objective | 20 |
| 4 | Handle and raise errors | Error Handling & Exception Management: try, except, finally blocks, and raising custom errors | 25 |
| — | Closing: Outcome & Summary | | 5 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend extra time on handling errors; use the dictionary objective across Topics 2 and 3.

## <font color='blue'>Scenario</font>

An imagined Flipkart-style shopping team reviews an order-count report. A copied list protects its original order; dictionaries hold a small region summary. The file contains 120 invented records, including repeated values and zero counts.

> <font color="red">**🎯 Instructor Note**</font> Data is invented for teaching; no claim is made about the company. Run from this document's directory with the supplied CSV.

## <font color='blue'>Problem Statement</font>

A report is reordered and a bad count interrupts the review. A teammate cannot tell which values were originally recorded.

> <font color='purple'>**How can the team keep the original values, organize the summary, and respond to invalid counts?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does sorting a copy change the original?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | sorted, sort, copy | Order and preserve lists |
| 2 | dict, get, update, pop | Store and retrieve values |
| 3 | nested dict, union | Organize and merge records |
| 4 | try, except, finally, raise | Manage invalid input |

## <font color='blue'>How: Walking Through the report</font>

```mermaid
flowchart LR
 A["Topic 1: Lists"] --> B["Topic 2: Dictionaries"]
 B --> C["Topic 3: Nested summaries"]
 C --> D["Topic 4: Errors"]
 D --> E["Closing: Reliable report"]
```

---

## <font color='blue'>Topic 1: Sort and copy lists</font> `20 min`

> <font color='purple'>**How can we order the counts without losing their original sequence?**</font>

### <font color='green'>Example: Sort the first five counts</font>

> <font color='purple'>**Does sorted change the source?**</font>

**Predict before running: What will happen?**

```python
import csv
with open('data/orders.csv', newline='') as f:
    rows = list(csv.DictReader(f))
counts = [int(row['orders']) for row in rows[:5]]
ranked = sorted(counts)
print(counts)
print(ranked)
```

**Output**

```
[4, 0, 0, 8, 4]
[0, 0, 4, 4, 8]
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements load and order the first five counts.

> <font color='green'>**Result**</font> The output shows the original and sorted orders.

<p align="center"><img src="images/01.png" alt="Original order counts for first five records" width="900"></p>

### <font color='green'>Extending it: Sort a copy in place</font>

> <font color='purple'>**What remains in the backup?**</font>

**Predict before running: What will happen?**

```python
backup = counts.copy()
counts.sort(reverse=True)
print(counts)
print(backup)
```

**Output**

```
[8, 4, 4, 0, 0]
[4, 0, 0, 8, 4]
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements copy the list before sorting it in place.

> <font color='green'>**Result**</font> The output shows the independent backup.

### <font color='purple'>Quiz 1</font>

**Question:** What does sorted(counts) do?

**Options:**
- A) Returns a new sorted list
- B) Sorts counts in place and returns None
- C) Deletes duplicates
- D) Copies only the first item

**Correct Answer:** A

**Explanation:**
- **A)** Correct: sorted returns a new list.
- **B)** That describes list.sort.
- **C)** Duplicates remain.
- **D)** All items are included.

---

## <font color='blue'>Topic 2: Create, access and use dictionaries</font> `20 min`

> <font color='purple'>**How can we give a count a meaningful label?**</font>

### <font color='green'>Example: Create a report</font>

> <font color='purple'>**What happens when an optional key is absent?**</font>

**Predict before running: What will happen?**

```python
report = {'region': rows[0]['region'], 'orders': int(rows[0]['orders'])}
print(report['region'], report.get('returns', 0))
print(list(report.keys()))
```

**Output**

```
South 0
['region', 'orders']
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements create a mapping and access its entries.

> <font color='green'>**Result**</font> The output shows the region and fallback value.

<p align="center"><img src="images/02.png" alt="Sorted order counts for first five records" width="900"></p>

### <font color='green'>Extending it: Update and remove a value</font>

> <font color='purple'>**What does pop return?**</font>

**Predict before running: What will happen?**

```python
report.update({'returns': 1})
print(report.items())
print(report.pop('returns'))
```

**Output**

```
dict_items([('region', 'South'), ('orders', 4), ('returns', 1)])
1
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements update the mapping and remove a key.

> <font color='green'>**Result**</font> The output shows the changed mapping and removed value.

### <font color='purple'>Quiz 2</font>

**Question:** What does report.get("missing", 0) return if the key is absent?

**Options:**
- A) An exception
- B) 0
- C) None always
- D) The whole dictionary

**Correct Answer:** B

**Explanation:**
- **A)** get uses the default here.
- **B)** Correct: the default is 0.
- **C)** None is the default only if omitted.
- **D)** It returns one value.

---

## <font color='blue'>Topic 3: Nested dictionaries and merging</font> `20 min`

> <font color='purple'>**How can we keep several region reports together?**</font>

### <font color='green'>Example: Read a nested value</font>

> <font color='purple'>**How do we access the South count?**</font>

**Predict before running: What will happen?**

```python
nested = {'North': {'orders': 4}, 'South': {'orders': 8}}
print(nested['South']['orders'])
print(list(nested))
```

**Output**

```
8
['North', 'South']
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements access the inner mapping using two keys.

> <font color='green'>**Result**</font> The output shows the nested value and outer keys.

<p align="center"><img src="images/03.png" alt="North and South nested counts" width="900"></p>

### <font color='green'>Extending it: Merge summaries</font>

> <font color='purple'>**Which value wins when keys overlap?**</font>

**Predict before running: What will happen?**

```python
merged = nested | {'West': {'orders': 2}, 'North': {'orders': 12}}
print(merged['North'], nested['North'])
print(merged['West'])
```

**Output**

```
{'orders': 12} {'orders': 4}
{'orders': 2}
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements combine mappings, with the right side winning.

> <font color='green'>**Result**</font> The output shows the right-hand replacement and added key.

A merge is shallow: nested values remain shared references unless copied separately.

### <font color='purple'>Quiz 3</font>

**Question:** In a | b, which value wins for a shared key?

**Options:**
- A) The value from a
- B) Both values are appended
- C) The value from b
- D) A random value

**Correct Answer:** C

**Explanation:**
- **A)** The right side takes precedence.
- **B)** Values are not appended.
- **C)** Correct: b wins.
- **D)** The rule is deterministic.

---

## <font color='blue'>Topic 4: Handle and raise errors</font> `25 min`

> <font color='purple'>**How can the report respond to invalid input?**</font>

### <font color='green'>Example: Catch an invalid conversion</font>

> <font color='purple'>**Does finally run after the error is caught?**</font>

**Predict before running: What will happen?**

```python
try:
    value = int('bad')
except ValueError:
    print('Invalid order count')
finally:
    print('Validation finished')
```

**Output**

```
Invalid order count
Validation finished
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements catch a conversion error and run the cleanup clause.

> <font color='green'>**Result**</font> The output shows the handled error and cleanup.

<p align="center"><img src="images/04.png" alt="North South and West merged counts" width="900"></p>

### <font color='green'>Extending it: Raise a custom error</font>

> <font color='purple'>**How can a negative count be rejected?**</font>

**Predict before running: What will happen?**

```python
class InvalidCountError(ValueError):
    pass
try:
    value = -1
    if value < 0:
        raise InvalidCountError('count must be nonnegative')
except InvalidCountError as error:
    print(error)
```

**Output**

```
count must be nonnegative
```

#### <font color='#c2410c'>Code Explanation</font>

- The statements define and raise a specific error, then handle it.

> <font color='green'>**Result**</font> The output shows the custom validation message.

### <font color='purple'>Quiz 4</font>

**Question:** What does finally do after a handled exception?

**Options:**
- A) Runs only on success
- B) Replaces the exception automatically
- C) Never runs
- D) Runs during cleanup after the try/except

**Correct Answer:** D

**Explanation:**
- **A)** It also runs after errors.
- **B)** It does not automatically replace errors.
- **C)** It does run.
- **D)** Correct: finally runs as control leaves the construct.

---

## <font color='blue'>Closing: Outcome & Summary</font> `5 min`

The team can sort a separate list, retrieve dictionary values with defaults, combine region summaries, and handle invalid counts before reporting.

### <font color='green'>Outcome</font>

| Choice | Original order | Invalid input |
|:--|:--|:--|
| Copy and validate | Preserved | Handled explicitly |
| Sort in place without validation | Changed | May interrupt the report |

> <font color='green'>**Therefore,**</font> Keep a copy when the original order matters and validate counts before using them; copies use additional memory.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: sorting a separate copy does not reorder the original list. A shallow copy still shares nested mutable objects.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| List sorting and copying | `sorted` returns a new list; `sort` changes the list. |
| Dictionaries | Access keys, use methods, nest mappings and merge with right-side precedence. |
| Error handling | Catch specific exceptions, use `finally` for cleanup, and raise a custom error for invalid data. |
| **Practical value** | Produce a report without silently losing its original order. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.
