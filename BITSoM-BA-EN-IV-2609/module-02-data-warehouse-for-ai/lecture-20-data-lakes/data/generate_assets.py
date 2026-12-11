from pathlib import Path
import csv
from collections import Counter, defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent.parent
rows = []
for kind, size, extension in [('image', 1, 'jpg'), ('audio', 2, 'wav'), ('video', 6, 'mp4')]:
    for i in range(1, 41):
        rows.append(dict(asset_id=f'{kind}-{i:03}', modality=kind, size_gb=size,
            zone='raw' if i <= 20 else 'curated', tier='frequent' if i % 2 else 'infrequent',
            review='approved' if i <= 30 else 'review', owner='media-team',
            location=f'example://lake/{kind}/{kind}-{i:03}.{extension}'))
path = root / 'data' / 'teaching_catalog.csv'
with path.open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
assert len(rows) == 120
size = defaultdict(int)
for r in rows: size[r['modality']] += r['size_gb']
assert dict(size) == {'image': 40, 'audio': 80, 'video': 240}
tiers = defaultdict(int)
for r in rows: tiers[r['tier']] += r['size_gb']
assert dict(tiers) == {'frequent': 180, 'infrequent': 180}
assert Counter(r['review'] for r in rows) == {'approved': 90, 'review': 30}
assert Counter(r['zone'] for r in rows) == {'raw': 60, 'curated': 60}

def chart(filename, title, names, values, ylabel, color):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(names, values, color=color)
    ax.bar_label(bars, padding=3, fmt='%g')
    ax.set(title=title, ylabel=ylabel)
    ax.set_ylim(0, max(values)*1.22)
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout(); fig.savefig(root / 'images' / filename, dpi=220); plt.close(fig)
zones = Counter(r['zone'] for r in rows)
review = Counter(r['review'] for r in rows)
all_frequent = sum(size.values()) * 2
mixed = tiers['frequent'] * 2 + tiers['infrequent'] * .5 + tiers['infrequent'] * .2 * .2
chart('01_zones.png', 'Catalog records by lake zone', ['Raw', 'Curated'], [zones['raw'], zones['curated']], 'Records', '#3b82f6')
chart('02_media_volume.png', 'Storage volume by media type', ['Image', 'Audio', 'Video'], [size[k] for k in ['image','audio','video']], 'GB', '#8b5cf6')
chart('03_review.png', 'Catalog review status', ['Approved', 'Review'], [review['approved'], review['review']], 'Records', '#0f766e')
chart('04_cost.png', 'Illustrative monthly cost', ['All frequent', 'Mixed tiers'], [all_frequent, mixed], 'Rupees per month', '#c2410c')
print('records:', len(rows), 'zone:', dict(Counter(r['zone'] for r in rows)))
print('media GB:', dict(size), 'tier GB:', dict(tiers), 'review:', dict(Counter(r['review'] for r in rows)))
print('cost check:', 360*2, 180*2 + 180*.5 + 36*.2, 'saving:', 360*2-(180*2 + 180*.5 + 36*.2))
