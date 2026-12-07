from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt
p=Path(__file__).resolve().parent.parent
rng=np.random.default_rng(143)
x=np.clip(np.rint(rng.normal(30,5,118)),15,45).astype(int)
x=np.r_[x,75,90]
df=pd.DataFrame({'order_id':range(1,121),'delivery_minutes':x})
df.to_csv(p/'data/delivery_times.csv',index=False)
s=df['delivery_minutes']; q1,q3=s.quantile([.25,.75],interpolation='linear'); low=q1-1.5*(q3-q1); high=q3+1.5*(q3-q1)
print('count',len(s),'mean',s.mean(),'median',s.median(),'modes',s.mode().tolist(),'min',s.min(),'max',s.max(),'range',s.max()-s.min(),'var0',s.var(ddof=0),'var1',s.var(ddof=1),'std0',s.std(ddof=0),'std1',s.std(ddof=1),'q1',q1,'q3',q3,'iqr',q3-q1,'fences',low,high,'flags',s[(s<low)|(s>high)].tolist(),'skew',s.skew())
fig,ax=plt.subplots(figsize=(8,4)); ax.hist(s,bins=[10,15,20,25,30,35,40,45,50,60,70,80,90,100],color='#4c78a8',edgecolor='white'); ax.axvline(s.mean(),color='#e45756',label=f'Mean {s.mean():.2f}'); ax.axvline(s.median(),color='#2e7d32',label=f'Median {s.median():.2f}'); ax.set(xlabel='Delivery time (minutes)',ylabel='Orders',title='Delivery times: centre and tail'); ax.legend(); fig.tight_layout(); fig.savefig(p/'images/01_histogram.png',dpi=220); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,3)); ax.boxplot(s,orientation='horizontal'); ax.set(xlabel='Delivery time (minutes)',title='Delivery time: quartiles and flagged points',yticks=[]); fig.tight_layout(); fig.savefig(p/'images/02_boxplot.png',dpi=220); plt.close(fig)
counts=s.value_counts().sort_index(); fig,ax=plt.subplots(figsize=(8,4)); ax.bar(counts.index,counts.values,color='#72b7b2'); ax.set(xlabel='Delivery time (minutes)',ylabel='Orders',title='Frequency of each observed time'); fig.tight_layout(); fig.savefig(p/'images/03_frequency.png',dpi=220); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4)); ax.hist(s,bins=range(15,101,5),color='#b279a2',edgecolor='white'); ax.axvline(high,color='#e45756',ls='--',label=f'Upper fence {high:.2f}'); ax.set(xlabel='Delivery time (minutes)',ylabel='Orders',title='Outlier fence and right tail'); ax.legend(); fig.tight_layout(); fig.savefig(p/'images/04_fence.png',dpi=220); plt.close(fig)
