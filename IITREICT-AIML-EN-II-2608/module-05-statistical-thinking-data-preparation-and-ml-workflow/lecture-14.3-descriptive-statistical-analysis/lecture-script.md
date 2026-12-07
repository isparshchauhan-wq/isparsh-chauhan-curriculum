# <font color='#1d4ed8'>Lecture Script: Descriptive Statistical Analysis</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Descriptive Statistics and Central Tendency | Summarise a dataset with measures of central tendency: mean, median, and mode | 25 |
| 2 | Variance and spread | Measure spread with range, variance, standard deviation, and IQR | 30 |
| 3 | Distributions | Read a distribution: skew, outliers, and what they mean for analysis | 25 |
| 4 | Select a statistic and connect visuals | Choose the right summary statistic for a business question<br>Connect these summaries to the visual patterns seen in the EDA module | 25 |
| — | Closing: Outcome & Summary | | 15 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend extra time on variance and quartiles; reserve the final 15 minutes for the decision.

## <font color='blue'>Scenario</font>

An analyst for a Flipkart-style shopping app has 120 recorded delivery times, in whole minutes. A planning manager wants a useful typical time and a way to see unusual waits.

> <font color="red">**🎯 Instructor Note**</font> The company is framing only; all observations are invented for teaching, with no claim about the company. Run the code from this lecture's directory; the file is `data/delivery_times.csv`.

## <font color='blue'>Problem Statement</font>

A report uses just one average time. A customer sees a much longer wait and the manager cannot tell whether it is common or unusual.

> <font color='purple'>**How can we describe a typical wait, the variation and unusual values without hiding the distribution?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “For a typical order, should we report only the mean?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | pandas mean, median, mode | Describe the centre. |
| 2 | Range, variance, standard deviation, quartiles | Describe spread. |
| 3 | Histogram, boxplot and IQR fences | Inspect shape and flag unusual values. |
| 4 | Statistics and plots | Choose a summary for a question. |

## <font color='blue'>How: Walking Through Delivery Times</font>

```mermaid
flowchart TD
 A["Topic 1: Centre"] --> B["Topic 2: Spread"]
 B --> C["Topic 3: Distribution"]
 C --> D["Topic 4: Choice and visuals"]
 D --> E["Closing: Report"]
```

## <font color='blue'>Topic 1: Descriptive Statistics and Central Tendency</font> `25 min`

> <font color='purple'>**What single value could represent the 120 waits?**</font>

### <font color='green'>Example: Three centres</font>

Descriptive statistics summarise the observed data. The mean divides the total by the count; the median is the middle value after sorting (average the middle two for an even count); the mode is the most frequent value. There may be more than one mode.

$$\boxed{\bar{x}=\frac{\sum_{i=1}^{n}x_i}{n}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> A few long waits can pull the mean upwards; ask learners whether mean and median must match.

```python
import pandas as pd
df = pd.read_csv('data/delivery_times.csv')
s = df['delivery_minutes']
print(f'n={len(s)}, mean={s.mean():.2f}, median={s.median():.2f}')
print(f'modes={s.mode().tolist()}')
```

**Output**

```
n=120, mean=31.06, median=31.00
modes=[32]
```

#### <font color='#c2410c'>Code Explanation</font>

- Import pandas and load one row per order.
- Select delivery time, then print the sample size and centre measures. `mode()` returns every tied mode.

> <font color='green'>**Result**</font> The mean is 31.06 minutes, median 31 minutes and mode 32 minutes.

<p align="center"><img src="images/01_histogram.png" alt="Histogram of 120 delivery times with mean and median lines and a long right tail" width="900"></p>

### <font color='green'>Extending it: Frequencies</font>

The frequency chart shows how mode reflects repeated values, while mean uses their magnitudes. If all values occurred equally often, there would be no uniquely most frequent value; tied highest counts produce multiple modes.

<p align="center"><img src="images/03_frequency.png" alt="Bar chart of observed delivery times and their frequencies" width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

- The tallest bar identifies the most common observed time. The mode alone does not describe the tail.

### <font color='purple'>Quiz 1</font>

**Question:** Which statistic is the most frequent observed value?

**Options:**
- A) Mode
- B) Mean
- C) Range
- D) Median

**Correct Answer:** A

**Explanation:**
- **A)** Correct: mode identifies the highest frequency.
- **B)** Mean divides the sum by the number of values.
- **C)** Range measures the distance between extremes.
- **D)** Median is the middle of sorted values.

## <font color='blue'>Topic 2: Variance and Spread</font> `30 min`

> <font color='purple'>**Can two sets with the same centre have different spread?**</font>

### <font color='green'>Example: Range and variance</font>

Range is maximum minus minimum. Treat these 120 recorded orders as the complete population of interest for a descriptive report. Population variance uses denominator $n$; sample variance uses $n-1$ when estimating population variance from a sample. The standard deviation is the square root of variance and returns to minutes. Sample and population standard deviations have the same respective denominator choices; the sample standard deviation itself is not generally an unbiased estimator of population standard deviation.

$$\boxed{\sigma^2=\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n},\qquad s^2=\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> With the same squared deviations, dividing by 119 produces the larger variance.

```python
print(f'min={s.min()}, max={s.max()}, range={s.max()-s.min()}')
print(f'population variance={s.var(ddof=0):.2f}, SD={s.std(ddof=0):.2f}')
print(f'sample variance={s.var(ddof=1):.2f}, SD={s.std(ddof=1):.2f}')
```

**Output**

```
min=15, max=90, range=75
population variance=74.67, SD=8.64
sample variance=75.30, SD=8.68
```

#### <font color='#c2410c'>Code Explanation</font>

- Calculate the extreme values and their difference, in minutes.
- `ddof=0` divides by $n$; `ddof=1` divides by $n-1$. Variance is in minutes squared; SD is in minutes.

> <font color='green'>**Result**</font> The range is 75 minutes and population SD is 8.64 minutes; neither measure says every wait differs by exactly that amount.

### <font color='green'>Extending it: The middle half</font>

The interquartile range is $Q_3-Q_1$. Use pandas' linear interpolation: sort the $n$ observations and locate percentile $p$ at zero-based position $(n-1)p$, interpolating between adjacent values as needed. Other quartile conventions can give different results.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> IQR is based on the middle of the data and is less sensitive to extreme values than range.

```python
q1 = s.quantile(.25, interpolation='linear')
q3 = s.quantile(.75, interpolation='linear')
iqr = q3 - q1
print(f'Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f} minutes')
```

**Output**

```
Q1=27.00, Q3=34.00, IQR=7.00 minutes
```

#### <font color='#c2410c'>Code Explanation</font>

- Compute the 25th and 75th percentiles with the stated convention, then subtract.

> <font color='green'>**Result**</font> The middle half lies between 27 and 34 minutes by these quartiles, a span of 7 minutes.

<p align="center"><img src="images/02_boxplot.png" alt="Horizontal boxplot showing quartiles, whiskers and flagged extreme waits" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** For these observations, $Q_1=27$ and $Q_3=34$. What is the IQR?

**Options:**
- A) 61 minutes
- B) 7 minutes
- C) 75 minutes
- D) 3.5 minutes

**Correct Answer:** B

**Explanation:**
- **A)** This adds the quartiles.
- **B)** Correct: $34-27=7$.
- **C)** This is the range, not the IQR.
- **D)** This is half the IQR.

## <font color='blue'>Topic 3: Distributions</font> `25 min`

> <font color='purple'>**What does the spread conceal about the shape of the waits?**</font>

### <font color='green'>Example: Outlier fences</font>

A right-skewed distribution has a longer tail to the right; a few large values may pull the mean above the median. Inspect the plot as well as the summaries: their ordering alone does not prove skew. The $1.5\times IQR$ rule flags values strictly below $Q_1-1.5IQR$ or above $Q_3+1.5IQR$ for investigation, not automatic deletion.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The upper fence is 44.5 minutes; also check the lower fence.

```python
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
flagged = s[(s < lower) | (s > upper)].sort_values().tolist()
print(f'fences=({lower:.2f}, {upper:.2f})')
print(f'flagged={flagged}')
print(f'sample skewness={s.skew():.2f}')
```

**Output**

```
fences=(16.50, 44.50)
flagged=[15, 45, 75, 90]
sample skewness=3.65
```

#### <font color='#c2410c'>Code Explanation</font>

- Compute both fences, select values beyond them, and show the adjusted sample skewness used by pandas.

> <font color='green'>**Result**</font> Values 15, 45, 75 and 90 minutes are flagged; the positive skew and histogram agree with the long right tail. A flag is not evidence of error.

<p align="center"><img src="images/04_fence.png" alt="Histogram of delivery times with upper outlier fence at 44.5 minutes" width="900"></p>

### <font color='green'>Extending it: Investigate a flag</font>

#### <font color='#c2410c'>Logic Explanation</font>

- Check the recorded unit, entry and relevant context for each flagged order. Keep a valid long wait in a report about all orders; excluding it changes the population described.
- A boxplot shows the quartiles and points outside whiskers; it does not explain why any wait happened.

### <font color='purple'>Quiz 3</font>

**Question:** What does a value outside the 1.5 IQR fence mean?

**Options:**
- A) It must be deleted.
- B) It proves an entry error.
- C) It is a flag for investigation.
- D) It establishes the cause of the delay.

**Correct Answer:** C

**Explanation:**
- **A)** Valid extreme values can be important.
- **B)** The rule does not determine correctness.
- **C)** Correct: the fence is a screening rule.
- **D)** A descriptive flag cannot establish a cause.

## <font color='blue'>Topic 4: Choose a Statistic and Connect Visuals</font> `25 min`

> <font color='purple'>**Which measures answer the manager's different questions?**</font>

### <font color='green'>Example: Typical wait or total workload</font>

For the typical order in a distribution with long waits, report median with IQR; the median is less affected by a change in an extreme observation. For total time or average per order across all recorded orders, use the sum or mean, which includes every value. Neither choice alone is a service guarantee.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Both summaries are valid, but they answer different questions.

```python
print(f'total={s.sum()} minutes across {len(s)} orders')
print(f'mean={s.mean():.2f}, median={s.median():.2f}, IQR={iqr:.2f}')
```

**Output**

```
total=3727 minutes across 120 orders
mean=31.06, median=31.00, IQR=7.00
```

#### <font color='#c2410c'>Code Explanation</font>

- Sum observed minutes and report centre and middle spread from the same records.

> <font color='green'>**Result**</font> The total captures all recorded waits; the median and IQR describe the centre and middle spread.

### <font color='green'>Extending it: Match plot to question</font>

#### <font color='#c2410c'>Logic Explanation</font>

- The histogram shows the long right tail; the mean and median lines show its centre.
- The boxplot connects quartiles and IQR with the flagged points; the frequency bars show the mode. Chart bin widths affect a histogram's appearance, so inspect the raw values too.

### <font color='purple'>Quiz 4</font>

**Question:** Which pair best reports a typical wait and middle spread when long waits are present?

**Options:**
- A) Total and count
- B) Maximum and minimum
- C) Mean and maximum
- D) Median and IQR

**Correct Answer:** D

**Explanation:**
- **A)** These describe total volume, not the middle spread.
- **B)** These describe only the extremes.
- **C)** Both are sensitive to large values and neither is middle spread.
- **D)** Correct: median and IQR summarise the centre and middle spread.

## <font color='blue'>Closing: Outcome & Summary</font> `15 min`

The median is 31 minutes (Topic 1), with an IQR of 7 minutes (Topic 2). The distribution has a long right tail and four flagged waits (Topic 3). Report median and IQR for a typical wait, plus mean and a histogram for the full pattern (Topic 4).

### <font color='green'>Outcome</font>

| Question | Summary | Observed result |
|:--|:--|:--|
| Typical order | Median and IQR | 31 minutes; 7 minutes |
| All recorded orders | Mean and total | 31.06 minutes; 3,727 minutes |
| Unusual values | IQR fences | 15, 45, 75, 90 minutes flagged |

> <font color='green'>**Therefore,**</font> Use more than one measure: report the typical wait and middle spread alongside the full distribution and investigate flagged observations.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the mean alone hides the spread and tail. These data describe only the invented records and cannot establish causes or represent other orders without evidence.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Central tendency | Mean, median and mode describe different notions of centre. |
| Spread | Range, variance, SD and IQR capture different aspects of variation. |
| Distribution | Skew and IQR flags highlight shape and values to investigate. |
| Business choice | Match the statistic to the question and intended population. |
| Visual patterns | Histograms, frequency bars and boxplots connect shape to summaries. |
| **Practical value** | A report combining centre, spread and shape is more informative. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
