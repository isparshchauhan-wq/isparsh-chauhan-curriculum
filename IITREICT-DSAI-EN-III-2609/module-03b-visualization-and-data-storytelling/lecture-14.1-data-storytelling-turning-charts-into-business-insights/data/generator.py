from pathlib import Path
import csv, random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent.parent
random.seed(141)
weekly = {'Standard': [7, 8, 8, 8, 8, 9], 'Express': [8, 9, 9, 9, 9, 10]}
rows = []
for group, counts in weekly.items():
    for week, count in enumerate(counts, 1):
        flags = [1] * count + [0] * (10 - count)
        random.shuffle(flags)
        for flag in flags:
            rows.append([len(rows) + 1, group, week, flag])
with (base / 'data/orders.csv').open('w', newline='') as f:
    w = csv.writer(f); w.writerow(['order_id', 'delivery_option', 'week', 'on_time']); w.writerows(rows)
plt.rcParams.update({'font.size': 11, 'figure.dpi': 200})
colors = ['#477ca8', '#d17b40']
def save(name):
    plt.tight_layout(); plt.savefig(base / 'images' / name, dpi=220); plt.close()
# All plotted values are calculated from the written rows.
groups = ['Standard', 'Express']
totals = [sum(r[3] for r in rows if r[1] == g) for g in groups]
rates = [100 * totals[i] / sum(r[1] == g for r in rows) for i, g in enumerate(groups)]
fig, ax = plt.subplots(figsize=(7, 4)); ax.bar(groups, totals, color=colors); ax.set_ylim(0, 60)
ax.set(ylabel='On-time orders (out of 60)', title='On-time orders by delivery option')
for i, v in enumerate(totals): ax.text(i, v + 1, str(v), ha='center')
save('01_counts.png')
fig, ax = plt.subplots(figsize=(7, 4))
for g, c in zip(groups, colors):
    vals = [100 * sum(r[3] for r in rows if r[1] == g and r[2] == week) / sum(r[1] == g and r[2] == week for r in rows) for week in range(1, 7)]
    ax.plot(range(1, 7), vals, marker='o', color=c, label=g)
ax.set(ylim=(0, 105), yticks=range(0, 101, 20), xticks=range(1, 7), xlabel='Week', ylabel='On-time orders (%)', title='On-time rate by week (10 orders per option per week)'); ax.legend()
save('02_weekly.png')
fig, ax = plt.subplots(figsize=(7, 4)); ax.bar(groups, rates, color=colors); ax.set_ylim(75, 95)
ax.set(ylabel='On-time orders (%)', title='MISLEADING: truncated bar axis starts at 75%')
for i, v in enumerate(rates): ax.text(i, v + .5, f'{v:.0f}%', ha='center')
save('03_misleading.png')
fig, ax = plt.subplots(figsize=(7, 4)); ax.bar(groups, rates, color=colors); ax.set_ylim(0, 100)
ax.set(ylabel='On-time orders (%)', title='CORRECTED: on-time rate with zero baseline')
for i, v in enumerate(rates): ax.text(i, v + 2, f'{v:.0f}% (n=60)', ha='center')
save('04_corrected.png')
