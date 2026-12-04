# <font color='#1d4ed8'>Lecture Script: Data Warehouses</font>

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Design an analytical architecture | Data warehouse architecture and design principles for AI | 20 |
| 2 | Model orders for analysis | Dimensional modeling: facts, dimensions, and star/snowflake schemas | 25 |
| 3 | Prepare and analyze data | ETL/ELT processes for AI data preparation<br>OLAP operations and analytical processing for AI insights | 20 |
| 4 | Choose storage and cloud options | Data warehouse vs data lake vs database trade-offs for AI<br>Modern cloud data warehouses: Snowflake, BigQuery, Redshift (theoretical) | 20 |
| — | Closing: Outcome & Summary | | 5 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on grain and join risks in Topic 2; keep the product comparison theoretical.

---

## <font color='blue'>Scenario</font>

A BigBasket-style grocery service wants to predict demand by product and city. Its planning team receives order records from several systems, while product names and order statuses can change.

> <font color="red">**🎯 Instructor Note**</font> BigBasket is framing only; the records and situation are invented for teaching and make no claim about the company. The example is conceptual and needs no software setup.

## <font color='blue'>Problem Statement</font>

A planner combines yesterday's orders with a newer product list and counts a cancelled order as a sale. The resulting demand estimate could lead to too much stock in one city.

> <font color='purple'>**How can the team create a reliable view of demand for analysis and AI?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is copying all orders into one table enough to make a reliable demand view?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

We will reason with four order lines invented for teaching. The source rows for the charts are in `data/order_lines.csv`; no software setup is needed for the discussion.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Warehouse layers | Organize sources, preparation, storage and use. |
| 2 | Facts and dimensions | Define a consistent unit of measurement and its context. |
| 3 | ETL, ELT and OLAP | Prepare records and inspect measures at different levels. |
| 4 | Storage and cloud choices | Match a workload to suitable capabilities. |

## <font color='blue'>How: Walking Through the demand view</font>

```mermaid
flowchart LR
    A["Topic 1<br>Architecture"] --> B["Topic 2<br>Dimensional model"]
    B --> C["Topic 3<br>Preparation and analysis"]
    C --> D["Topic 4<br>Storage choices"]
    D --> E["Closing<br>Reliable demand view"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Architecture for a reliable view</font> `20 min`

> <font color='purple'>**Where should the team put checks between order entry and an AI demand estimate?**</font>

### <font color='green'>Example: Trace an order</font>

An operational order system records a purchase. A warehouse brings together historical data from sources in a form designed for analytical queries. A typical logical path is source systems → landing or staging → cleaned, integrated warehouse tables → reporting or training datasets. These are logical layers, not a required vendor topology.

| Layer | Action in this example | Design question |
|:--|:--|:--|
| Source | Capture an order and later status changes. | Which system owns the status? |
| Staging | Receive source records with arrival time and source ID. | Can the load be traced and replayed? |
| Warehouse | Standardize product and city keys and retain agreed history. | What does each row mean? |
| Consumption | Publish a demand dataset with an as-of cutoff. | Was every feature available at prediction time? |

#### <font color='#c2410c'>Logic Explanation</font>

Agree definitions, validate completeness and duplicates, protect access to sensitive data, and record lineage from source to output. For training, retain the time at which data became available: a later cancellation or correction must not be used as if it were known at prediction time. The appropriate freshness depends on the decision; a daily batch may be too stale for an hourly decision.

> <font color='green'>**Result**</font> The team has a traceable path and explicit checks, rather than assuming that copied data is trustworthy.

### <font color='green'>Extending it: A late cancellation</font>

> <font color='purple'>**What if a cancellation arrives after the prediction cutoff?**</font>

Keep its event and arrival times. Rebuild a historical feature using only information available by the cutoff; a later outcome can be used as a label if the task defines it that way. Retain revisions so the team can explain a changed report.

> <font color='green'>**Result**</font> The historical example avoids future information leaking into its features.

### <font color='purple'>Quiz 1</font>

**Question:** Which design best supports a reproducible training dataset?

**Options:**
- A) Record lineage and use only information available at the prediction cutoff.
- B) Replace all historical values with today's values.
- C) Include later outcomes as inputs to every prediction.
- D) Omit source identifiers after ingestion.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: lineage and a cutoff make the dataset traceable and time-consistent.
- **B)** Overwriting history can change the meaning of past examples.
- **C)** Later outcomes can leak future information.
- **D)** Removing identifiers makes tracing records harder.

---

## <font color='blue'>Topic 2: Facts, dimensions and schemas</font> `25 min`

> <font color='purple'>**How can the warehouse give every demand measure a consistent meaning?**</font>

### <font color='green'>Example: Define the grain</font>

Define the grain as one row per order line, including its status as known at the reporting cutoff. A fact table holds measurable events and keys to descriptive dimensions. Here the measure is units; dimensions describe the date, product and city. The keys below are illustrative. All four lines were available at the cutoff.

| Line | Date | Product | City | Status | Units |
|:--|:--|:--|:--|:--|--:|
| L1 | Day 1 | Apples | Pune | Completed | 2 |
| L2 | Day 1 | Rice | Pune | Completed | 1 |
| L3 | Day 2 | Apples | Delhi | Completed | 3 |
| L4 | Day 2 | Rice | Delhi | Cancelled | 1 |

<p align="center"><img src="images/01_line_units.png" alt="Units by line before filtering: L1 2, L2 1, L3 3, L4 1; L4 is cancelled." width="900"></p>

For completed demand, include L1–L3, giving $2+1+3=6$ units. L4 is excluded by the agreed definition. The fact can carry date, product and city keys; separate dimension rows provide readable attributes. An order with two products has two lines, not one arbitrarily aggregated row.

#### <font color='#c2410c'>Logic Explanation</font>

In a star schema the central fact links directly to dimensions such as Product and City. A snowflake schema normalizes a dimension into related tables: Product could link to Category instead of repeating the category description in each product row. A star is often easier to query; normalization can reduce repeated descriptive data but introduces joins. Neither guarantees faster queries in every engine.

> <font color='green'>**Result**</font> A declared grain and a status rule make the six-unit measure interpretable.

### <font color='green'>Extending it: A changing category</font>

> <font color='purple'>**If apples change category later, which category should an old report use?**</font>

Choose and document the business rule. For historical classification, retain versioned dimension rows with valid periods and link the fact to the appropriate version. For current classification, use the current category deliberately. Check that each fact matches exactly one intended dimension version; overlapping periods can duplicate measures.

> <font color='green'>**Result**</font> The chosen history policy determines whether an old report remains stable or is restated.

### <font color='green'>Extending it: Two lines in one order</font>

If an order has an apple line and a rice line, count two fact rows but one distinct order. Summing an order-level delivery fee on both lines would double count it unless the fee is allocated or stored at its own grain.

> <font color='green'>**Result**</font> The order count and line count differ, so an order-level fee needs its own grain or an allocation rule.

### <font color='purple'>Quiz 2</font>

**Question:** In this model, what does one fact row represent?

**Options:**
- A) One product category.
- B) One order line at the stated cutoff.
- C) One city for all time.
- D) One dimension attribute.

**Correct Answer:** B

**Explanation:**
- **A)** Category describes a product; it is not the fact grain.
- **B)** Correct: the grain is one order line at the cutoff.
- **C)** A city can contain many order lines.
- **D)** Attributes describe dimensions; they are not the event grain.

---

## <font color='blue'>Topic 3: Prepare and explore demand</font> `20 min`

> <font color='purple'>**How do the order lines become a dependable analytical view?**</font>

### <font color='green'>Example: ETL and ELT</font>

Extract the order and product records, validate their keys and status, and publish completed units at the declared grain. In ETL, transformation occurs before loading into the target analytical store; in ELT, raw or lightly prepared data is loaded first and transformed in the target. Both need validation, access controls, lineage and a failure/retry policy. The distinction is where transformation occurs, not whether it occurs.

#### <font color='#c2410c'>Logic Explanation</font>

For this example, reject or quarantine a line with an unknown product key for investigation; do not silently turn it into a valid product. Check for duplicate line IDs and reconcile source counts with accepted, rejected and excluded records. Apply the cutoff and completed-status definition before publishing. For AI, document the label, feature availability and train/test time boundaries as well as the transformation version.

> <font color='green'>**Result**</font> The published view has three completed lines and six units, with the cancelled line accounted for separately.

<p align="center"><img src="images/02_status_units.png" alt="Units by status: completed 6 and cancelled 1; only completed units enter the demand view." width="900"></p>

### <font color='green'>Extending it: OLAP views</font>

> <font color='purple'>**What can the planner see by changing the level of analysis?**</font>

| Operation | Application to the completed lines | Result |
|:--|:--|:--|
| Slice | Select Pune. | $3$ units. |
| Dice | Select apples and Day 2. | $3$ units in Delhi. |
| Roll-up | Aggregate city totals to the overall total. | Pune $3$, Delhi $3$, total $6$. |
| Drill-down | Move from total to city, then product. | Pune: apples $2$, rice $1$; Delhi: apples $3$. |

<p align="center"><img src="images/03_city_units.png" alt="Completed units by city: Pune 3 and Delhi 3." width="900"></p>

<p align="center"><img src="images/04_product_units.png" alt="Completed units by product: apples 5 and rice 1." width="900"></p>

Across cities, apples account for $5$ completed units and rice for $1$. These views summarize historical demand and can suggest where to investigate. They do not establish a cause or guarantee a forecast. Excluding cancelled orders is a business definition, not an automatic property of OLAP.

> <font color='green'>**Result**</font> The same filtered facts support consistent views at different levels.

### <font color='purple'>Quiz 3</font>

**Question:** What distinguishes ELT from ETL in this example?

**Options:**
- A) ELT eliminates the need for quality checks.
- B) ETL never extracts data.
- C) ELT loads before transforming in the target; ETL transforms before loading into the target.
- D) ETL can only handle cancelled orders.

**Correct Answer:** C

**Explanation:**
- **A)** Both approaches need quality checks.
- **B)** Extraction is part of ETL.
- **C)** Correct: the ordering and location of transformation differ.
- **D)** Neither approach is limited to a status.

---

## <font color='blue'>Topic 4: Choose storage and cloud options</font> `20 min`

> <font color='purple'>**Where should the team keep operational records, raw material and the curated demand view?**</font>

### <font color='green'>Example: Match the workload</font>

| Option | Typical strength | Trade-off for this decision |
|:--|:--|:--|
| Operational database | Frequent individual transactions and current application state. | Broad historical aggregates may compete with operational work; design and workload matter. |
| Data lake | Stores raw or varied data, often in object storage, for multiple uses. | Raw data still needs governance and preparation before reliable analysis. |
| Data warehouse | Integrates curated data for analytical queries and shared definitions. | Modeling, ingestion, compute and storage require effort and cost. |

These categories can overlap: a warehouse can ingest from a lake, and database technology can support analytical workloads. Choose based on latency, history, data types, governance, concurrency and cost rather than a name alone.

#### <font color='#c2410c'>Logic Explanation</font>

Keep order entry in an operational system; retain suitable raw source history in a governed landing area; publish the agreed demand facts in a warehouse. The warehouse view can support analytics and training exports, subject to cutoff and access rules. This is a design choice, not a claim that every team needs three separate products.

> <font color='green'>**Result**</font> Each workload gets a suitable role, while the curated view carries shared definitions.

### <font color='green'>Extending it: Cloud warehouses</font>

Snowflake, Google BigQuery and Amazon Redshift are cloud analytical warehouse offerings. At a theoretical level, compare their integration with existing sources, compute and storage choices, security controls, workload management, portability and pricing for the expected usage. Their architectures and pricing models differ, and capabilities change; evaluate current documentation and test a representative workload before selecting one. A product name alone does not resolve data quality or leakage.

> <font color='green'>**Result**</font> The team can evaluate services against its requirements without assuming a universal winner.

### <font color='purple'>Quiz 4</font>

**Question:** Which choice best describes the proposed roles?

**Options:**
- A) A lake automatically guarantees clean, consistent facts.
- B) An operational database must never support any analytics.
- C) A warehouse removes the need to define grain.
- D) An operational system handles orders and a curated warehouse view supports shared analysis.

**Correct Answer:** D

**Explanation:**
- **A)** Raw storage alone does not guarantee quality.
- **B)** Databases can support analytics; suitability depends on workload.
- **C)** A warehouse still needs an explicit grain and definitions.
- **D)** Correct: these roles match the scenario's different workloads.

---

## <font color='blue'>Closing: Outcome & Summary</font> `5 min`

The team can create a reliable demand view by tracing records through controlled layers, defining one row per order line, applying the completed-status and cutoff rules, and publishing a curated analytical view in an appropriate store.

> <font color='purple'>**1. What protects the training view from later information?**</font>

Record availability times and use only information available by the prediction cutoff.

> <font color='purple'>**2. What does the model and preparation rule produce?**</font>

The three completed lines total $6$ units. OLAP can show $3$ for Pune and $3$ for Delhi without counting the cancelled line.

> <font color='purple'>**3. Where does the view belong?**</font>

An analytical warehouse is a suitable candidate for the curated view; evaluate cloud offerings against the actual workload and constraints.

### <font color='green'>Outcome</font>

| | Unchecked copy | Curated demand view |
|:--|:--|:--|
| Status rule | Unspecified | Completed lines only |
| Completed units in example | Not established | $6$ |
| Historical availability | Unspecified | Cutoff recorded and enforced |

> <font color='green'>**Therefore,**</font> The team should use a governed, time-consistent warehouse view for demand analysis; achieving it requires modeling, checks and operating effort.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: No, copying alone does not establish the status rule, grain, history or quality checks.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Warehouse architecture and design for AI | Trace layers, govern access and respect availability times. |
| Dimensional modeling | Declare grain; facts hold measures and keys, dimensions provide context. |
| ETL/ELT | Both transform and validate; their transformation location differs. |
| OLAP | Slice, dice, roll up and drill down through consistent facts. |
| Warehouse, lake and database trade-offs | Match the workload and governance needs to each role. |
| Cloud warehouses | Compare Snowflake, BigQuery and Redshift against actual requirements. |
| **Practical value** | Explain and audit the demand numbers used in a decision. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
