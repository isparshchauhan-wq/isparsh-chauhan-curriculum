# <font color='#1d4ed8'>Lecture Script: Introduction to Python: Syntax, Strings, and Control Flow</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Meet Python and run a file | Introduction to Python programming (using presentation)<br>Setting up the environment and IDE workflow | 20 |
| 2 | Store order values | Basic syntax, variables, and data types (numbers, strings) | 18 |
| 3 | Make city text usable | String operations: slicing, transformation, cleaning, searching, and formatting | 27 |
| 4 | Keep orders together | Introduction to Lists | 17 |
| — | Closing: Outcome & Summary | | 8 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on the live run and the string exercises. Reserve the final eight minutes for the outcome and questions.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping app has an order desk. A colleague is preparing a small order summary for three customers; city names arrive with inconsistent spacing and capitalisation.

> <font color="red">**🎯 Instructor Note**</font> All records are invented for teaching; they do not describe Flipkart's data or practices. `data/orders.csv` contains 120 invented orders; the first three are used below. The charts show these worked examples.

## <font color='blue'>Problem Statement</font>

A colleague copies `  muMbai  ` into a customer message. The extra spaces and odd capitalisation make the message look careless. The colleague also has to calculate an order total and keep three item counts in order.

> <font color='purple'>**How can we use Python to prepare a clear order message and keep the counts together?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Will changing the appearance of a city require changing the original text in place?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Python, editor, terminal | Write and run instructions. |
| 2 | Variables, numbers, text | Name and display order values. |
| 3 | String operations | Select, clean, find and format text. |
| 4 | Lists | Keep values in a chosen order. |

## <font color='blue'>How: Walking Through the Order Desk</font>

```mermaid
flowchart LR
    A["Topic 1: Run"] --> B["Topic 2: Values"]
    B --> C["Topic 3: Text"]
    C --> D["Topic 4: Lists"]
    D --> E["Closing: Message"]
```

## <font color='blue'>Topic 1: Meet Python and Run a File</font> `20 min`

> <font color='purple'>**How does a written instruction become an output we can check?**</font>

### <font color='green'>Example: a presentation of the workflow</font>

Show these presentation panels in sequence. Python is a programming language: we write instructions as text, and a Python interpreter executes them. A program can calculate values or prepare messages. It follows the instructions given, so a clear input and a check of the result matter.

| Panel | On screen | Say |
|:--|:--|:--|
| 1. Input | Order F001: 2 items at 125.50 rupees each | These values are the input. |
| 2. Instructions | `print(2 * 125.5)` | The code says to multiply, then display. |
| 3. Output | `251.0` | The displayed result is the output. |

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `251.0`. Explain that `print` displays the value and `*` multiplies.

```python
print(2 * 125.5)
```
**Output**
```
251.0
```

#### <font color='#c2410c'>Code Explanation</font>
- **Line 1** multiplies the count by the unit price and prints the result.

> <font color='green'>**Result**</font> The three panels show the path from order values to a checked output.

<p align="center"><img src="images/01_items.png" alt="Bar chart: example orders F001, F002 and F003 have 2, 1 and 3 items respectively" width="900"></p>

### <font color='green'>Extending it: set up and run</font>

An IDE is an application for writing and running code; an editor and a terminal can provide the same basic workflow. Use an installed Python 3 interpreter and a code editor such as VS Code. On a computer without Python or an editor, obtain them through the organisation's approved installation process. No specific download address is assumed.

1. Open a terminal and enter `python3 --version`. On Windows, try `py --version` instead. A version beginning with 3 confirms that command can find Python 3. If neither works, ask for installation or PATH support; do not continue as though the check passed.
2. Open a working folder in the editor. Create and save a plain-text file named `order_demo.py`. Type the example above exactly, including parentheses, and save it.
3. Open the editor's terminal in that folder. Run `python3 order_demo.py` (or `py order_demo.py` on Windows). The result should be `251.0`. The terminal runs a shell command; it is not itself the Python program.
4. Change `2` to `1`, save, and run again; expect `125.5`. If the file cannot be found, check the terminal folder and file name. If Python reports a syntax error, check the parentheses and spelling, save, and rerun. When using an IDE run button, select the installed Python 3 interpreter if prompted.

#### <font color='#c2410c'>Logic Explanation</font>

The editor saves the instructions; the terminal starts the interpreter on the saved file; the output is checked against a hand calculation. The examples below share one Python session: run them in order in a Python console, or place them in order in a file and run it from the beginning after each addition.

### <font color='purple'>Quiz 1</font>

**Question:** What executes the Python instructions in the saved file?

**Options:**
- A) The Python interpreter
- B) The file name alone
- C) The chart
- D) The order number

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the interpreter runs the code.
- **B)** A file name identifies a file but does not execute it.
- **C)** A chart displays information.
- **D)** An order number identifies an order.

## <font color='blue'>Topic 2: Store Order Values</font> `18 min`

> <font color='purple'>**How can we name the values behind the result so the calculation is readable?**</font>

### <font color='green'>Example: variables and types</font>

A variable is a name bound to a value. Python is case-sensitive: `items` and `Items` are different names. `=` assigns a value; quoted text is a string. An integer (`int`) represents a whole number; a float (`float`) represents a floating-point number, such as `125.5`. A string (`str`) stores text.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `2 125.5 F001`, then the three type names.

```python
items = 2
unit_price = 125.5
order_id = "F001"
print(items, unit_price, order_id)
print(type(items).__name__, type(unit_price).__name__, type(order_id).__name__)
```
**Output**
```
2 125.5 F001
int float str
```

#### <font color='#c2410c'>Code Explanation</font>
- **Lines 1–3** assign an integer, a float and a string to descriptive names. Quotes mark the string; they are not displayed by `print`.
- **Lines 4–5** display the values and the names of their types; `type` identifies each value's type.

> <font color='green'>**Result**</font> The count is numeric and the order ID is text, even though the ID contains digits.

### <font color='green'>Extending it: calculate the order value</font>

**Predict before running: What will happen?**

```python
total = items * unit_price
print(total)
print("2" + "2", 2 + 2)
```
**Output**
```
251.0
22 4
```

#### <font color='#c2410c'>Code Explanation</font>
- **Lines 1–2** store and print the product. Multiplying the count by the price gives 251.0 rupees for this example.
- **Line 3** joins two strings with `+` and adds two integers with `+`. Quotes change the meaning of the values.

> <font color='green'>**Result**</font> Text `"2"` joined to `"2"` produces `22`; numeric `2 + 2` produces `4`.

<p align="center"><img src="images/02_value.png" alt="Bar chart comparing the 125.5 rupee unit price with the 251 rupee total for order F001" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> `=` assigns; it does not print. A float can introduce rounding effects in some decimal calculations; use an appropriate money representation for production work.

### <font color='purple'>Quiz 2</font>

**Question:** What value and type result from the expression `"3" + "2"`?

**Options:**
- A) `5`
- B) The string `"32"`
- C) `3 2`
- D) An integer `32`

**Correct Answer:** B

**Explanation:**
- **A)** Numeric addition would give 5, but these values are strings.
- **B)** Correct: `+` joins the two strings.
- **C)** No space is inserted between the strings.
- **D)** The displayed characters are `32`, but the expression is text, not an integer.

## <font color='blue'>Topic 3: Make City Text Usable</font> `27 min`

> <font color='purple'>**How can the order message use consistent city text without losing the original?**</font>

### <font color='green'>Example: clean and transform</font>

The first record in the file contains the city text below, including two spaces on each side. Strings are immutable: methods return a new string; they do not alter the original. `strip()` removes whitespace at both ends, not inside the text; `title()` changes capitalisation for display.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: brackets expose the spaces around the raw text, while the cleaned value reads `Mumbai`.

```python
raw_city = "  muMbai  "
city = raw_city.strip().title()
print("[" + raw_city + "]")
print("[" + city + "]")
print(len(raw_city), len(city))
```
**Output**
```
[  muMbai  ]
[Mumbai]
10 6
```

#### <font color='#c2410c'>Code Explanation</font>
- **Lines 1–2** store the original then assign the cleaned result to a new name. The dot calls a string method; chained methods act from left to right.
- **Lines 3–4** put brackets around each text value so spaces are visible.
- **Line 5** uses `len` to count characters, including spaces.

> <font color='green'>**Result**</font> The original remains available and the display value has six characters.

<p align="center"><img src="images/03_lengths.png" alt="Bar chart showing 10 characters in the raw city text and 6 in the cleaned city" width="900"></p>

### <font color='green'>Extending it: slicing and searching</font>

Positions start at zero. A slice `text[start:stop]` includes the start and excludes the stop; an omitted start means the beginning. A negative index counts from the end. `find` returns the first position or `-1` when absent, and is case-sensitive.

**Predict before running: What will happen?**

```python
print(city[0], city[-1], city[0:3], city[:2])
print(city.find("b"), city.find("z"))
print(city.lower(), city.upper())
```
**Output**
```
M i Mum Mu
3 -1
mumbai MUMBAI
```

#### <font color='#c2410c'>Code Explanation</font>
- **Line 1** selects the first and last characters, then slices positions 0–2 and 0–1.
- **Line 2** finds lowercase `b` at position 3 and reports `-1` for absent `z`.
- **Line 3** produces lowercase and uppercase versions without changing `city`.

> <font color='green'>**Result**</font> We can select and search text precisely, accounting for zero-based positions.

### <font color='green'>Extending it: replace and format</font>

**Predict before running: What will happen?**

```python
label = "mumbai-west".replace("-", " ").title()
message = f"Order {order_id}: {city}, Rs {total:.2f}"
print(label)
print(message)
```
**Output**
```
Mumbai West
Order F001: Mumbai, Rs 251.00
```

#### <font color='#c2410c'>Code Explanation</font>
- **Line 1** replaces the hyphen with a space and changes the display case.
- **Lines 2–3** place existing values inside an f-string; `:.2f` displays the number with two decimal places. Formatting is a display choice, not a correction to the stored value.

> <font color='green'>**Result**</font> The message combines the order ID, cleaned city and total. Check names against the intended spelling: automatic case changes cannot establish the correct spelling of every place.

### <font color='purple'>Quiz 3</font>

**Question:** With `city = "Mumbai"`, what does `city[1:4]` return?

**Options:**
- A) `Mum`
- B) `umba`
- C) `umb`
- D) `bai`

**Correct Answer:** C

**Explanation:**
- **A)** This is positions 0 through 2.
- **B)** This includes the excluded position 4.
- **C)** Correct: positions 1, 2 and 3 are `u`, `m` and `b`.
- **D)** This starts at position 3, not 1.

## <font color='blue'>Topic 4: Keep Orders Together</font> `17 min`

> <font color='purple'>**How can the desk hold the three item counts in the same order as the order IDs?**</font>

### <font color='green'>Example: an ordered list</font>

A list holds an ordered collection of values in square brackets. Its positions start at zero, just like string positions. The counts below come from the first three records in `data/orders.csv`.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: the first count is 2 and the list contains three counts.

```python
counts = [2, 1, 3]
print(counts)
print(counts[0], len(counts))
```
**Output**
```
[2, 1, 3]
2 3
```

#### <font color='#c2410c'>Code Explanation</font>
- **Line 1** creates a list in the order F001, F002, F003.
- **Line 2** displays the complete list.
- **Line 3** selects the first value at index 0 and counts the three elements.

> <font color='green'>**Result**</font> The list keeps the three counts in their given order.

<p align="center"><img src="images/04_list.png" alt="Bar chart of item counts at list indices 0, 1 and 2: 2, 1 and 3" width="900"></p>

### <font color='green'>Extending it: add one count</font>

`append` adds one value to the end of the same list. Unlike strings, lists can be changed in place. The added value is a separate practice example, not a fourth CSV record.

**Predict before running: What will happen?**

```python
counts.append(4)
print(counts)
print(counts[-1])
```
**Output**
```
[2, 1, 3, 4]
4
```

#### <font color='#c2410c'>Code Explanation</font>
- **Line 1** adds the practice count to the existing list.
- **Lines 2–3** display the changed list and its last element using index `-1`.

> <font color='green'>**Result**</font> There are now four values; the new count is last. The list alone does not record which order each count belongs to, so keep the order mapping clear.

### <font color='purple'>Quiz 4</font>

**Question:** For `counts = [2, 1, 3]`, which expression returns `3`?

**Options:**
- A) `counts[3]`
- B) `counts[1]`
- C) `counts[0]`
- D) `counts[2]`

**Correct Answer:** D

**Explanation:**
- **A)** Index 3 is outside this three-element list.
- **B)** Index 1 returns 1.
- **C)** Index 0 returns 2.
- **D)** Correct: index 2 selects the third value, 3.

## <font color='blue'>Closing: Outcome & Summary</font> `8 min`

The presentation linked input, instructions and checked output. The saved file and interpreter let the desk repeat that workflow. Named numeric and text values create the message, and a list retains counts in order.

**Predict before running: What will happen?**

```python
print(message)
print(counts[:3])
```
**Output**
```
Order F001: Mumbai, Rs 251.00
[2, 1, 3]
```

#### <font color='#c2410c'>Code Explanation</font>
- **Line 1** displays the formatted message using values from Topics 2 and 3.
- **Line 2** displays the first three list elements from Topic 4; the stop index is excluded.

### <font color='green'>Outcome</font>

| Check | Original or input | Prepared result |
|:--|:--|:--|
| F001 city | `  muMbai  ` | `Mumbai` |
| F001 order | 2 items × Rs 125.50 | Rs 251.00 |
| First three counts | F001, F002, F003 | `[2, 1, 3]` |

> <font color='green'>**Therefore,**</font> the desk can write and run a small Python file, clean a display value, calculate the total and retain counts in order. It should check the source and spelling before sending a real message.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the original string need not change; `strip().title()` returns a new string assigned to `city`. Give learners 30 seconds to respond in chat about one check they would make before sending.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Python introduction | Instructions turn inputs into outputs that can be checked. |
| Environment and IDE | Save a `.py` file, run it with Python 3, and inspect its output. |
| Syntax, variables and types | Names can hold numbers or strings; quotes and operators matter. |
| String operations | Slice, search, clean, change case and format without changing the original string. |
| Lists | An ordered list stores multiple values and supports indexed access and append. |
| **Practical value** | Produce a readable order message and preserve the order of counts. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
