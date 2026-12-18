# <font color='#1d4ed8'>Lecture Script: Control Flow and Data Structures</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Decide with conditions | Boolean expressions and conditional logic (if, elif, else) | 20 |
| 2 | Visit orders | Loops and iteration: for loops, while loops, range(), and enumerate | 25 |
| 3 | Skip or stop | Control flow with break and continue | 15 |
| 4 | Edit a list | Deep dive into Lists: mutability, slicing, and essential list methods | 25 |
| — | Closing: Outcome & Summary | | 5 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time tracing loops and list changes; keep the skip-or-stop comparison concise.

---

## <font color='blue'>Scenario</font>

A Flipkart-style shopping app has an invented for teaching list of order item counts. A mentor checks a small sample: `[0, 2, 5, 8]`. Zero means an empty order; larger numbers represent more items.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; these are not its data. The accompanying CSV contains 120 invented rows, shuffled with seed 22. Examples use the stated sample in memory.

## <font color='blue'>Problem Statement</font>

An empty order is sent to packing. A packer wastes time looking for items that are not there.

> <font color='purple'>**How can we inspect the orders and make a useful packing list?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should an empty order be packed?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | comparisons, `if`, `elif`, `else` | Choose a branch |
| 2 | `for`, `while`, `range`, `enumerate` | Visit values and positions |
| 3 | `break`, `continue` | Stop a loop or skip an iteration |
| 4 | list operations | Select and change values |

## <font color='blue'>How: Walking Through the orders</font>

```mermaid
flowchart LR
    A["Topic 1: Decide"] --> B["Topic 2: Visit"]
    B --> C["Topic 3: Skip or stop"]
    C --> D["Topic 4: Edit list"]
    D --> E["Closing: Packing list"]
```

## <font color='blue'>Topic 1: Decide with conditions</font> `20 min`

> <font color='purple'>**How can we identify an empty order?**</font>

### <font color='green'>Example: Choose one label</font>

A comparison produces `True` or `False`. Python checks branches in order, running only the first matching branch. Indentation marks the statements belonging to a branch.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Zero is labelled empty; it does not reach the other branches.

```python
orders = [0, 2, 5, 8]
items = orders[0]
if items == 0:
    print('empty')
elif items >= 5:
    print('large')
else:
    print('small')
```

**Output**
```
empty
```

#### <font color='#c2410c'>Code Explanation</font>
- The first two lines set the sample and select its first value; indexing starts at zero.
- The branches test equality and then the large-order threshold; `else` handles the rest.

> <font color='green'>**Result**</font> The empty order is identified.

<p align="center"><img src="images/01_items.png" alt="Sample order item counts: 0, 2, 5 and 8 from left to right" width="900"></p>

Bars follow the listed left-to-right order; each bar unit represents one item.

### <font color='green'>Extending it: Combine conditions</font>

`and` requires both comparisons to be true; `or` requires at least one, and `not` reverses a Boolean value.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Five meets both boundaries.

```python
items = orders[2]
print(items >= 2 and items <= 5)
print(items == 0 or items > 5)
print(not (items == 0))
```

**Output**
```
True
False
True
```

#### <font color='#c2410c'>Code Explanation</font>
- Select five and evaluate the three Boolean expressions independently.

> <font color='green'>**Result**</font> Five is within the inclusive range and is not empty.

> <font color='#b45309'>**Common mistake**</font> Use `==` to compare values; `=` assigns a value.

### <font color='purple'>Quiz 1</font>

**Question:** For `items = 5`, which branch runs in `if items == 0: ... elif items >= 5: ... else: ...`?

**Options:**
- A) The `elif` branch
- B) The `if` branch
- C) The `else` branch
- D) All branches

**Correct Answer:** A

**Explanation:**
- **A)** Five meets the second test.
- **B)** Five is not zero.
- **C)** A preceding test matched.
- **D)** Only the first matching branch runs.

## <font color='blue'>Topic 2: Visit orders</font> `25 min`

> <font color='purple'>**How can we apply the check to each order?**</font>

### <font color='green'>Example: Visit values and positions</font>

A `for` loop visits each item in an iterable. `enumerate` supplies a zero-based position along with each value.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The loop prints all four positions and values.

```python
for position, count in enumerate(orders):
    print(position, count)
```

**Output**
```
0 0
1 2
2 5
3 8
```

#### <font color='#c2410c'>Code Explanation</font>
- `enumerate` provides each position and count; `print` displays the pair.

> <font color='green'>**Result**</font> Every order has a position that can be traced.

<p align="center"><img src="images/02_indices.png" alt="Nonempty sample counts 2, 5 and 8 from left to right" width="900"></p>

Bars follow the listed left-to-right order; each bar unit represents one item.

### <font color='green'>Extending it: Count with range</font>

`range(1, 4)` starts at one and stops before four.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Positions one through three are visited.

```python
for position in range(1, 4):
    print(orders[position])
```

**Output**
```
2
5
8
```

#### <font color='#c2410c'>Code Explanation</font>
- The loop uses positions one, two and three to select the nonempty counts.

> <font color='green'>**Result**</font> The three nonempty values are visited.

### <font color='green'>Extending it: Use a while loop</font>

A `while` loop repeats while its condition is true. Update the counter so the condition eventually becomes false.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The counter prints zero and one, then stops.

```python
position = 0
while position < 2:
    print(orders[position])
    position += 1
```

**Output**
```
0
2
```

#### <font color='#c2410c'>Code Explanation</font>
- Start at zero, print while the position is below two, and increase it after each visit.

> <font color='green'>**Result**</font> The first two values are visited without an endless loop.

### <font color='purple'>Quiz 2</font>

**Question:** What positions does `range(1, 4)` produce?

**Options:**
- A) 1, 2, 3, 4
- B) 1, 2, 3
- C) 0, 1, 2, 3
- D) 4 only

**Correct Answer:** B

**Explanation:**
- **A)** The stop value is excluded.
- **B)** The start is included and the stop is excluded.
- **C)** The start is one, not zero.
- **D)** Four is excluded.

## <font color='blue'>Topic 3: Skip or stop</font> `15 min`

> <font color='purple'>**How can we skip empty orders and stop at a large one?**</font>

### <font color='green'>Example: Build a short packing list</font>

`continue` skips the rest of the current iteration. `break` exits the nearest loop entirely.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Zero is skipped; eight stops the loop; two and five are retained.

```python
packing = []
for count in orders:
    if count == 0:
        continue
    if count >= 8:
        break
    packing.append(count)
print(packing)
```

**Output**
```
[2, 5]
```

#### <font color='#c2410c'>Code Explanation</font>
- Start an empty list and visit each order.
- Skip zero; stop at eight or more; append other counts and display them.

> <font color='green'>**Result**</font> The packing list contains two and five; later values would not be checked after the stop.

<p align="center"><img src="images/03_selected.png" alt="Selected item counts 2 and 5 from left to right" width="900"></p>

Bars follow the listed left-to-right order; each bar unit represents one item.

### <font color='green'>Extending it: Skip only</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Eight is included because this loop does not stop at it.

```python
for count in orders:
    if count == 0:
        continue
    print(count)
```

**Output**
```
2
5
8
```

#### <font color='#c2410c'>Code Explanation</font>
- Skip the zero iteration and print every other value.

> <font color='green'>**Result**</font> All nonempty orders are visited.

### <font color='purple'>Quiz 3</font>

**Question:** What does `break` do inside a loop?

**Options:**
- A) Skips only the current value
- B) Restarts the loop
- C) Exits the nearest loop
- D) Deletes the list

**Correct Answer:** C

**Explanation:**
- **A)** That describes `continue`.
- **B)** It does not restart the loop.
- **C)** Execution continues after the nearest loop.
- **D)** The list remains intact.

## <font color='blue'>Topic 4: Edit a list</font> `25 min`

> <font color='purple'>**How can we adjust and inspect the packing list?**</font>

### <font color='green'>Example: Mutate and slice</font>

Lists are mutable: assigning to an index changes that list. A slice creates a new list containing the selected elements; its stop position is excluded.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The original list becomes `[2, 5, 8, 3]`; the slice contains five and eight.

```python
packing.append(8)
packing.append(3)
print(packing)
print(packing[1:3])
```

**Output**
```
[2, 5, 8, 3]
[5, 8]
```

#### <font color='#c2410c'>Code Explanation</font>
- `append` adds each count at the end of the existing list.
- The slice selects positions one and two; the stop position three is excluded.

> <font color='green'>**Result**</font> The list now includes a held order and a newly added count.

<p align="center"><img src="images/04_edited.png" alt="Edited packing list counts 2, 5, 8 and 3 from left to right" width="900"></p>

Bars follow the listed left-to-right order; each bar unit represents one item.

### <font color='green'>Extending it: Change and remove</font>

`insert` adds at a position, `remove` removes the first matching value, and `pop` removes and returns an item by position; without an argument it removes the last item.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The list ends as `[4, 5, 8]` and the removed last value is three.

```python
packing[0] = 4
packing.insert(1, 2)
packing.remove(2)
print(packing.pop())
print(packing)
```

**Output**
```
3
[4, 5, 8]
```

#### <font color='#c2410c'>Code Explanation</font>
- Replace the first count, insert and then remove two, and print the last removed value and resulting list.

> <font color='green'>**Result**</font> The same list object has changed; any other name referring to it sees those changes.

> <font color='#b45309'>**Common mistake**</font> A slice excludes its stop position; `remove` takes a value, while `pop` takes an index.

### <font color='purple'>Quiz 4</font>

**Question:** If `a = [2, 5, 8]`, what is `a[1:3]`?

**Options:**
- A) `[2, 5, 8]`
- B) `[2, 5]`
- C) `[5]`
- D) `[5, 8]`

**Correct Answer:** D

**Explanation:**
- **A)** Position zero is excluded.
- **B)** The slice starts at position one.
- **C)** Position two is also included.
- **D)** Positions one and two are selected; three is excluded.

## <font color='blue'>Closing: Outcome & Summary</font> `5 min`

> <font color='purple'>**1. What should happen to an empty order?**</font>

The condition identifies zero as empty; do not send it to packing.

> <font color='purple'>**2. How do we trace and select the sample?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Positions one and two are kept; the loop stops at position three.

```python
selected = []
for position, count in enumerate(orders):
    if count == 0:
        continue
    if count >= 8:
        break
    selected.append(count)
print(selected[:])
```

**Output**
```
[2, 5]
```

#### <font color='#c2410c'>Code Explanation</font>
- Topic 1 checks each count, Topic 2 visits positions and counts, Topic 3 skips and stops, and Topic 4 appends and slices the list.

### <font color='green'>Outcome</font>

| | Original sample | Selected before stop |
|:--|:-:|:-:|
| Counts | 0, 2, 5, 8 | 2, 5 |
| Number of orders | 4 | 2 |

> <font color='green'>**Therefore,**</font> Skip empty orders and retain the eligible counts; stopping at a large order leaves later orders for separate review.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: an empty order should not be packed.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Boolean expressions and conditional logic | Comparisons guide one matching branch. |
| Loops and iteration | `for`, `while`, `range` and `enumerate` visit values or positions. |
| Control flow with break and continue | Stop a loop or skip its current iteration. |
| Lists | Change items, select slices and use list methods. |
| **Practical value** | Trace a packing decision and keep a manageable list. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.
