from pathlib import Path
import csv
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent.parent
random.seed(21)
rows = [['F001', '  muMbai  ', 2, 125.5], ['F002', 'PUNE', 1, 80.0], ['F003', '  Delhi ', 3, 90.0]]
for i in range(4, 121):
    rows.append([f'F{i:03}', random.choice([' Mumbai ', 'PUNE', 'delhi', '', ' Bengaluru ']), random.choice([0, 1, 2, 2, 3, 10]), random.choice([0, 80, 90, 125.5, 500])])
with (root / 'data' / 'orders.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['order_id', 'city', 'items', 'unit_price']); w.writerows(rows)
charts = [
    ('01_items.png', ['F001', 'F002', 'F003'], [2, 1, 3], 'Items in three example orders', 'Items'),
    ('02_value.png', ['F001: unit price', 'F001: total'], [125.5, 251], 'Order F001: price and total', 'Rupees'),
    ('03_lengths.png', ['Raw city', 'Clean city'], [10, 6], 'F001 city text: character counts', 'Characters'),
    ('04_list.png', ['Index 0', 'Index 1', 'Index 2'], [2, 1, 3], 'Items in the ordered list', 'Items'),
]
for filename, labels, values, title, ylabel in charts:
    fig, ax = plt.subplots(figsize=(7, 3.8))
    bars = ax.bar(labels, values, color=['#2563eb', '#16a34a', '#f59e0b'][:len(values)])
    ax.bar_label(bars, padding=3); ax.set_title(title); ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(values) * 1.25); fig.tight_layout()
    fig.savefig(root / 'images' / filename, dpi=220); plt.close(fig)
print(f'Created {len(rows)} rows and {len(charts)} charts')
