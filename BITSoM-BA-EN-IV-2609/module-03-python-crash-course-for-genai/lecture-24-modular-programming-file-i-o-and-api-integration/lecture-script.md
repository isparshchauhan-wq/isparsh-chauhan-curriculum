# <font color='#1d4ed8'>Lecture Script: Modular Programming, File I/O, and API Integration</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Functions and imports | Modular programming with Functions and imports | 20 |
| 2 | Text files with pathlib | File Handling: reading and writing text files using pathlib | 20 |
| 3 | GET and JSON | API Integration: sending HTTP requests (GET, POST) and handling JSON responses using the requests library | 20 |
| 4 | POST and response errors | Same objective as Topic 3 | 25 |
| — | Closing: Outcome & Summary | | 5 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on request and response handling; keep import syntax concise.

## <font color='blue'>Scenario</font>

A Flipkart-style shopping team wants a repeatable summary of orders. A small text report should travel with a request and its response.

> <font color="red">**🎯 Instructor Note**</font> All order data is invented for teaching; this is not a claim about the company. Use a disposable working directory. The supplied CSV has 120 orders; the examples use its item counts.

## <font color='blue'>Problem Statement</font>

A team member copies a number into a message by hand and sends the wrong summary. The receiving team cannot tell whether the request succeeded.

> <font color='purple'>**How can we prepare, save and exchange a consistent summary and check the response?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Does a response containing JSON always mean the request succeeded?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Functions, imports, csv | Reuse a named calculation and read records |
| 2 | pathlib | Write and read a UTF-8 text report |
| 3 | requests, JSON | Retrieve and decode a response |
| 4 | requests, exceptions | Send JSON and handle failures |

## <font color='blue'>How: Walking Through the order summary</font>

```mermaid
flowchart LR
 A["Topic 1: Functions"] --> B["Topic 2: Text file"]
 B --> C["Topic 3: GET"]
 C --> D["Topic 4: POST"]
 D --> E["Closing: Checked summary"]
```

Run blocks in order in one Python session from a disposable directory. Copy `data/orders.csv` there first, preserving the `data/` directory. The examples use `requests` and Python's standard library. Mocking replaces network calls; no external endpoint is contacted.
## <font color='blue'>Topic 1: Functions and imports</font> `20 min`

> <font color='purple'>**How can the team calculate the same count each time?**</font>

### <font color='green'>Example: Count orders</font>

A function names reusable work. Parameters receive inputs; `return` gives a value to the caller. Importing `csv` makes its reader available.

> <font color="red">**🎯 Instructor Note**</font> Expect 120; the function counts rows, not the number of items.

**Predict before running: What will happen?**

```python
import csv
from pathlib import Path
def count_orders(records):
    return len(records)
with Path("data/orders.csv").open(encoding="utf-8", newline="") as f:
    orders = list(csv.DictReader(f))
print(count_orders(orders))
```

**Output**

```text
120
```

#### <font color='#c2410c'>Code Explanation</font>

- Imports provide CSV reading and paths.
- The function returns the length of the input.
- The context manager closes the file after reading its records.

> <font color='green'>**Result**</font> The reusable function counts 120 records.

<p align="center"><img src="images/01_chart.png" alt="Number of orders for each item count from zero to five" width="900"></p>

### <font color='green'>Extending it: Count an empty selection</font>

An empty list is a useful boundary case.

**Predict before running: What will happen?**

```python
print(count_orders([]))
```

**Output**

```text
0
```

#### <font color='#c2410c'>Code Explanation</font>

- Calling the same function with an empty list returns zero.

> <font color='green'>**Result**</font> No records produces zero.

### <font color='purple'>Quiz 1</font>

**Question:** What does return do?

**Options:**
- A) Gives a value to the caller
- B) Prints automatically
- C) Imports a module
- D) Closes Python

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the caller receives the value.
- **B)** Printing is separate.
- **C)** Import is separate.
- **D)** Execution continues in the caller.

## <font color='blue'>Topic 2: pathlib text read/write</font> `20 min`

> <font color='purple'>**How can we keep the count for later?**</font>

### <font color='green'>Example: Save and read</font>

`write_text` replaces existing content, so use a disposable path. Explicit UTF-8 makes encoding consistent.

**Predict before running: What will happen?**

```python
report = Path("summary.txt")
report.write_text(f"orders={count_orders(orders)}\n", encoding="utf-8")
print(report.read_text(encoding="utf-8"), end="")
```

**Output**

```text
orders=120
```

#### <font color='#c2410c'>Code Explanation</font>

- The path names a file in the working directory.
- Write the summary, then read its text and print the existing newline.

> <font color='green'>**Result**</font> The file holds the count.

<p align="center"><img src="images/02_chart.png" alt="Counts of orders with zero and nonzero items" width="900"></p>

### <font color='green'>Extending it: Append a line</font>

Use append mode to retain existing content.

**Predict before running: What will happen?**

```python
with report.open("a", encoding="utf-8") as f:
    f.write("checked=yes\n")
print(report.read_text(encoding="utf-8"), end="")
```

**Output**

```text
orders=120
checked=yes
```

#### <font color='#c2410c'>Code Explanation</font>

- Append adds a line without replacing the first.
- Read back both lines; the context manager closes the file.

> <font color='green'>**Result**</font> The report has two lines.

### <font color='purple'>Quiz 2</font>

**Question:** What does Path.write_text do when the file already exists?

**Options:**
- A) Always appends
- B) Replaces its content
- C) Only reads
- D) Creates a directory

**Correct Answer:** B

**Explanation:**
- **A)** Use append mode to append.
- **B)** Correct: it overwrites.
- **C)** read_text reads.
- **D)** mkdir creates a directory.

## <font color='blue'>Topic 3: GET and JSON</font> `20 min`

> <font color='purple'>**How can a program retrieve a summary as structured data?**</font>

### <font color='green'>Example: Read a GET response</font>

A GET requests a representation. `response.json()` decodes JSON to Python values; `raise_for_status()` checks HTTP errors first. The mock is a stand-in for a server, so this example never contacts the network.

**Predict before running: What will happen?**

```python
import requests
from unittest.mock import patch, Mock
response = Mock(status_code=200)
response.json.return_value = {"orders": count_orders(orders)}
with patch("requests.get", return_value=response):
    reply = requests.get("https://example.test/orders", timeout=5)
    reply.raise_for_status()
    print(reply.json()["orders"])
```

**Output**

```text
120
```

#### <font color='#c2410c'>Code Explanation</font>

- Imports requests and test doubles.
- Configure a mock response using the actual count.
- Patch GET within the context; check status, decode JSON and select orders.

> <font color='green'>**Result**</font> The decoded value is 120. The URL is illustrative and is not contacted.

<p align="center"><img src="images/03_chart.png" alt="Counts of orders in three item-count groups" width="900"></p>

### <font color='green'>Extending it: Read a field safely</font>

A JSON object decodes to a dictionary; `.get` can supply a default when a key is absent.

**Predict before running: What will happen?**

```python
payload = reply.json()
print(payload.get("missing", "not supplied"))
```

**Output**

```text
not supplied
```

#### <font color='#c2410c'>Code Explanation</font>

- The default is returned because the key is absent.

> <font color='green'>**Result**</font> A missing field is reported without assuming it exists.

### <font color='purple'>Quiz 3</font>

**Question:** Which operation decodes JSON in a requests response?

**Options:**
- A) response.text()
- B) requests.decode()
- C) response.json()
- D) response.status()

**Correct Answer:** C

**Explanation:**
- **A)** text is an attribute containing text.
- **B)** This is not the requests API.
- **C)** Correct: json() decodes the body.
- **D)** Use status_code for the status.

## <font color='blue'>Topic 4: POST and response error handling</font> `25 min`

> <font color='purple'>**How can we send the saved count and recognise failure?**</font>

### <font color='green'>Example: Send JSON</font>

`json=` encodes a Python object as JSON. A timeout limits connection and read waits; it is not a total request deadline. This mock does not measure a real service.

**Predict before running: What will happen?**

```python
created = Mock(status_code=201)
created.json.return_value = {"accepted": True}
with patch("requests.post", return_value=created) as post:
    reply = requests.post("https://example.test/orders",
                          json={"orders": count_orders(orders)}, timeout=5)
    reply.raise_for_status()
    print(reply.status_code, reply.json()["accepted"])
    print(post.call_args.kwargs["json"])
```

**Output**

```text
201 True
{'orders': 120}
```

#### <font color='#c2410c'>Code Explanation</font>

- Configure a successful mocked response.
- Send the summary in the JSON argument and check the status.
- Decode the response and inspect the payload supplied to POST.

> <font color='green'>**Result**</font> The mock accepted the count and returned status 201.

<p align="center"><img src="images/04_chart.png" alt="One mocked GET and one mocked POST in the main examples" width="900"></p>

### <font color='green'>Extending it: Handle a failed response</font>

HTTP errors, connection problems, timeouts and invalid JSON need separate attention. Do not assume a JSON body means success; a real service can also return invalid JSON.

**Predict before running: What will happen?**

```python
failed = Mock()
failed.raise_for_status.side_effect = requests.HTTPError("HTTP 400")
try:
    failed.raise_for_status()
    data = failed.json()
except requests.RequestException as exc:
    print("Request failed:", exc)
```

**Output**

```text
Request failed: HTTP 400
```

#### <font color='#c2410c'>Code Explanation</font>

- The mock raises an HTTP error.
- Catch request failures before using the response; JSON decoding may instead raise ValueError and should be handled separately.

> <font color='green'>**Result**</font> The error is reported rather than treated as a successful result.

### <font color='green'>Extending it: Handle invalid JSON</font>

Even a successful status can have a body that is not valid JSON.

**Predict before running: What will happen?**

```python
bad_body = Mock()
bad_body.json.side_effect = ValueError("invalid JSON")
try:
    bad_body.raise_for_status()
    data = bad_body.json()
except ValueError as exc:
    print("Cannot decode:", exc)
```

**Output**

```text
Cannot decode: invalid JSON
```

#### <font color='#c2410c'>Code Explanation</font>

- The mock passes the status check and raises a decoding error.
- Catch the decoding error and report it instead of using missing data.

> <font color='green'>**Result**</font> A malformed body is handled separately from an HTTP failure.

### <font color='purple'>Quiz 4</font>

**Question:** What should happen before trusting a JSON response as a successful HTTP result?

**Options:**
- A) Assume JSON means success
- B) Ignore the status
- C) Always retry a POST
- D) Check the HTTP status

**Correct Answer:** D

**Explanation:**
- **A)** Error responses can contain JSON.
- **B)** Status communicates HTTP success or failure.
- **C)** Retries can duplicate an operation.
- **D)** Correct: raise_for_status checks error status codes.

## <font color='blue'>Closing: Outcome & Summary</font> `5 min`

The function returns the count, pathlib saves it, GET decodes a checked response, and POST sends the same count with status handling. The opening poll answer is no: an error response can also contain JSON.

### <font color='green'>Outcome</font>

| | Manual copying | Checked workflow |
|:--|:--|:--|
| Count | Can be mistyped | Derived from 120 records |
| Response | May be overlooked | Status checked before decoding |

> <font color='green'>**Therefore,**</font> Reuse the calculation and check each exchange; the mock makes practice repeatable but cannot establish that a real service works.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Functions and imports | Name reusable work and import tools. |
| pathlib text files | Write and read explicit UTF-8 text. |
| HTTP and JSON with requests | Send GET and POST, check status and decode JSON. |
| **Practical value** | Produce and exchange a repeatable summary. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.
