# <font color='#1d4ed8'>Lecture Script: Relational Database Management Systems</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Choose relational storage | When to use relational databases for AI applications | 18 |
| 2 | Design training and feature records | Database design patterns for AI training data and features | 22 |
| 3 | Reason about MySQL performance | MySQL optimization for AI workloads and analytics<br>Indexing strategies for AI query performance | 25 |
| 4 | Separate operational and analytical work | Introduction to data warehousing concepts for AI workloads<br>OLAP vs OLTP considerations for AI system | 18 |
| — | Closing: Outcome & Summary | | 7 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Give feature timing and index trade-offs the most discussion; keep the warehouse vocabulary concise.

---

## <font color='blue'>Scenario</font>

Imagine a BigBasket-style grocery app preparing a model to anticipate order demand. The app records orders throughout the day, while an analyst needs trustworthy historical features for training.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; all records below are invented for teaching and make no claim about its systems. This is a paper exercise; no database connection is required.

## <font color='blue'>Problem Statement</font>

A model team combines an order with a customer's latest feature value, even when that value was recorded after the order. The model appears useful in a test but uses information unavailable at prediction time.

> <font color='purple'>**How can the team keep records trustworthy and make both daily lookups and historical analysis useful?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should the team use the latest feature value regardless of its time?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

Use the small tables below for paper reasoning. MySQL terms describe possible approaches, not measured performance.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Tables, keys, transactions | Keep related operational records consistent. |
| 2 | Grain, timestamps, feature snapshots | Construct training rows without looking into the future. |
| 3 | Indexes, MySQL EXPLAIN | Reason about candidate access paths and their costs. |
| 4 | Warehouse, OLTP, OLAP | Match storage and workloads to their purpose. |

## <font color='blue'>How: Walking Through the grocery app</font>

```mermaid
flowchart LR
    A["Topic 1<br>Relational choice"] --> B["Topic 2<br>Training records"]
    B --> C["Topic 3<br>MySQL access"]
    C --> D["Topic 4<br>Warehouse choice"]
    D --> E["Closing<br>Decision"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

## <font color='blue'>Topic 1: Choose relational storage</font> `18 min`

> <font color='purple'>**What kind of records help the team connect orders to customers reliably?**</font>

### <font color='green'>Example: Link customers and orders</font>

A relational database organizes data in tables. A primary key identifies a row; a foreign key can enforce that an order references an existing customer. A transaction groups changes so that they succeed or fail together.

**Customers**

| customer_id | city |
|:--|:--|
| C1 | Pune |
| C2 | Delhi |

**Orders**

| order_id | customer_id | order_time | amount |
|:--|:--|:--|--:|
| O1 | C1 | 10:00 | 300 |
| O2 | C1 | 12:00 | 500 |
| O3 | C2 | 12:00 | 200 |

All times in the exercise are on the same day. Give learners 30 seconds to respond in chat: which city belongs to O3?

#### <font color='#c2410c'>Logic Explanation</font>

Match O3's customer C2 to the customer table; its city is Delhi. Each order has one matching customer in this fixture. An enforced foreign key would reject a new order referencing an absent customer, subject to the schema's nullability and transaction rules.

> <font color='green'>**Result**</font> Related records and constraints make relational storage a strong choice when consistent updates, structured fields, and joins matter.

### <font color='green'>Extending it: Choose by need</font>

A team must record an order and payment together. A transaction protects the combined change. Large raw images or rapidly changing nested records may call for other storage alongside relational metadata; choose by access patterns and constraints, not by the word AI alone.

### <font color='purple'>Quiz 1</font>

**Question:** Which requirement most directly supports choosing a relational database for orders?

**Options:**
- A) Enforced relationships and transactional updates
- B) Every item must be an image
- C) No records have identifiers
- D) All queries must avoid joins

**Correct Answer:** A

**Explanation:**
- **A)** Keys and transactions address the stated requirement.
- **B)** Image storage alone does not establish this need.
- **C)** Keys rely on identifiable records.
- **D)** Joins are a useful relational operation.

## <font color='blue'>Topic 2: Design training and feature records</font> `22 min`

> <font color='purple'>**How can linked records become training examples without future information?**</font>

### <font color='green'>Example: Select a feature as of an order</font>

The training row grain is one order. Feature snapshots have grain one customer at one effective time. For this exercise, assume each snapshot was available at its effective time and times are unique per customer.

| customer_id | effective_time | prior_orders |
|:--|:--|--:|
| C1 | 09:00 | 2 |
| C1 | 11:00 | 3 |
| C1 | 13:00 | 4 |
| C2 | 11:00 | 1 |

For each order, select the same customer's most recent snapshot at or before the order time. Use the order table from Topic 1.

| order_id | order_time | selected effective_time | prior_orders |
|:--|:--|:--|--:|
| O1 | 10:00 | 09:00 | 2 |
| O2 | 12:00 | 11:00 | 3 |
| O3 | 12:00 | 11:00 | 1 |

#### <font color='#c2410c'>Logic Explanation</font>

For O1, C1's 11:00 and 13:00 snapshots are later than 10:00 and are excluded. O2 uses 11:00, not 13:00. O3 matches C2. In a real system track when a value became available as well as its effective time; a late-arriving value may otherwise leak into training.

> <font color='green'>**Result**</font> The point-in-time join yields three order-level examples without using later snapshots under the stated availability assumption.

### <font color='green'>Extending it: Missing and duplicate snapshots</font>

If a customer has no eligible snapshot, retain the order with a missing feature or apply a documented training-time default; do not silently borrow a future value. Enforce a unique key on customer and effective time, or define a deterministic tie-breaker and an availability rule. Version the feature definition and training extract so a model can be reproduced.

### <font color='green'>Extending it: Prevent duplicated training rows</font>

An order may have several line items. Aggregate line items to one row per order before joining them to the order-level training table, or deliberately change the grain. Joining raw lines without this decision can duplicate labels and overweight some orders.

### <font color='purple'>Quiz 2</font>

**Question:** Which C1 snapshot is eligible for O2 at 12:00?

**Options:**
- A) 13:00, because it is the latest overall
- B) 11:00, because it is the latest no later than the order
- C) C2 at 11:00, because the time matches
- D) Both 11:00 and 13:00, as separate training rows

**Correct Answer:** B

**Explanation:**
- **A)** 13:00 is future information.
- **B)** 11:00 is the latest eligible C1 snapshot.
- **C)** C2 is a different customer.
- **D)** The future snapshot is ineligible and the grain is one order.

## <font color='blue'>Topic 3: Reason about MySQL access</font> `25 min`

> <font color='purple'>**How could MySQL find the eligible snapshots efficiently as the table grows?**</font>

### <font color='green'>Example: Choose a composite index</font>

The access pattern fixes `customer_id`, restricts `effective_time` to no later than the order time, and seeks the latest eligible time. A candidate MySQL index on `(customer_id, effective_time)` groups each customer's entries by time. A query can filter the customer and time, order time descending and request one row. A unique constraint or a tie-breaker is still needed when times can repeat.

For O2 the logical candidates are C1 at 09:00 and 11:00; the selected row is 11:00 with value 3. This is a paper result, not a query execution or timing measurement.

#### <font color='#c2410c'>Logic Explanation</font>

Equality on the leading customer column narrows the relevant key range, and the time column supports a range and ordering within that customer. Whether the optimizer uses the index depends on the actual query, statistics, table size and data distribution. An index on time alone may still be useful for a different cross-customer time query.

> <font color='green'>**Result**</font> The composite index is a testable candidate for the specified lookup, not a guarantee of a faster plan.

### <font color='green'>Extending it: Interpret a plan</font>

For a real query, prefix it with `EXPLAIN` in MySQL and inspect `possible_keys`, `key`, `type`, `rows`, and `Extra`. `possible_keys` lists candidates; `key` identifies the selected index, if any; `rows` is an estimate, not the measured number examined. A full scan can be appropriate for a small table or a query returning much of it. Compare plans and actual workload timings on representative data before and after changes.

Suppose a plan for the customer-and-time lookup reports the following illustrative values. These are invented for teaching, not output from MySQL:

| possible_keys | key | type | rows | Extra |
|:--|:--|:--|--:|:--|
| idx_customer_time | idx_customer_time | range | 2 | Using index condition |

#### <font color='#c2410c'>Logic Explanation</font>

The selected key is `idx_customer_time`, and `range` describes the reported access type. The estimated two rows are not a measured count or a guarantee of speed; `Using index condition` indicates an index condition is checked during access. For the O2 paper fixture, the two eligible C1 snapshots are 09:00 and 11:00, but that coincidence does not validate the hypothetical estimate.

> <font color='green'>**Result**</font> The example plan suggests a candidate access path to investigate, while actual performance still needs measurement.

### <font color='green'>Extending it: Optimize with trade-offs</font>

Select only needed columns, filter early where semantics allow, and avoid repeated unnecessary work. Refresh optimizer statistics as appropriate and check representative reads and writes. Extra indexes consume storage and add work to inserts and updates; a wide covering index may reduce table lookups but increases those costs. Avoid wrapping an indexed column in a function when an equivalent range predicate can preserve useful access; confirm with the plan.

### <font color='purple'>Quiz 3</font>

**Question:** What does `rows` in a traditional MySQL EXPLAIN plan represent?

**Options:**
- A) A guaranteed elapsed time
- B) The exact count returned to the client
- C) An optimizer estimate of rows examined for that plan access
- D) The number of indexes in the table

**Correct Answer:** C

**Explanation:**
- **A)** It is not a time measurement.
- **B)** It is an estimate, not the returned count.
- **C)** It estimates rows examined for the access.
- **D)** It does not count indexes.

## <font color='blue'>Topic 4: Separate operational and analytical work</font> `18 min`

> <font color='purple'>**Where should the team analyze history while orders continue to arrive?**</font>

### <font color='green'>Example: Summarize orders for analysis</font>

A warehouse integrates historical data from sources for analytical queries. An illustrative order fact has one row per order with amount and customer and time keys; dimensions provide descriptive context such as city and date. A pipeline extracts, transforms and loads records, with explicit freshness and quality checks.

Using the three orders above, a city summary is:

| city | orders | total amount |
|:--|--:|--:|
| Pune | 2 | 800 |
| Delhi | 1 | 200 |

#### <font color='#c2410c'>Logic Explanation</font>

O1 and O2 belong to C1 in Pune: $300 + 500 = 800$. O3 belongs to C2 in Delhi: $200$. This simple exercise assumes city does not change; production history needs a policy for tracking changes in dimensions.

> <font color='green'>**Result**</font> A consistent historical view can support analytics and training without making the operational order table the only analytical surface.

### <font color='green'>Extending it: OLTP and OLAP</font>

OLTP typically handles many short, selective transactions such as placing an order. OLAP typically scans and aggregates larger histories, such as orders by city over months. These are workload patterns, not mutually exclusive database brands. A warehouse copy can reduce contention but introduces pipeline cost and freshness delay; a model requiring current data must account for that delay.

### <font color='purple'>Quiz 4</font>

**Question:** Which workload is most characteristic of OLAP?

**Options:**
- A) Atomically recording one order and its payment
- B) Updating a single order's status
- C) Looking up one order by its identifier
- D) Aggregating historical order amounts across cities and months

**Correct Answer:** D

**Explanation:**
- **A)** This is a short transactional operation.
- **B)** This is a selective operational update.
- **C)** This is a selective operational lookup.
- **D)** A broad historical aggregation is typical of analytics.

## <font color='blue'>Closing: Outcome & Summary</font> `7 min`

Use related tables and transactions for orders; construct one training row per order using features available at that time. Test a composite index against the actual MySQL workload and use a historical analytical store when the workload and freshness needs justify it.

### <font color='green'>Outcome</font>

| Decision | Operational store | Analytical warehouse |
|:--|:--|:--|
| Typical task | Record or retrieve one order | Aggregate historical orders and prepare training data |
| Main trade-off | Short consistent transactions; broad scans may contend | Historical analysis; pipeline and freshness costs |

> <font color='green'>**Therefore,**</font> Keep trustworthy order records and time-aware features, then choose and test access paths and analytical storage for each workload.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the latest value overall may be from the future; select a value available by prediction time.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| When to use relational databases for AI applications | Choose them for structured relationships and consistent transactions. |
| MySQL optimization for AI workloads and analytics | Measure representative queries and inspect plans before choosing changes. |
| Database design patterns for AI training data and features | Define grain, keys, versions and point-in-time availability. |
| Indexing strategies for AI query performance | Match index column order to access patterns and account for write costs. |
| Introduction to data warehousing concepts for AI workloads | Integrate historical facts and dimensions with a managed pipeline. |
| OLAP vs OLTP considerations for AI system | Balance analytical scans and short transactions with freshness and contention. |
| **Practical value** | Produce more trustworthy training data while supporting operational and analytical needs. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
