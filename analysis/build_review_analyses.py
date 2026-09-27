"""CPU-only: budget sensitivity, structural diversity, and paired uncertainty."""
from pathlib import Path
import json,statistics
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
e=json.loads((ROOT/'data/review_evidence_v6.json').read_text(encoding='utf-8'))
cases=json.loads((ROOT/'data/audited_132.json').read_text(encoding='utf-8'))['instances']
byuid={r['instance_uid']:r for r in cases}
records=e['checkpoints'];assert len(records)==1320
def line(x):return ' & '.join(map(str,x))+r' \\'
summary={};rows=[]
for g in ('I','II','III','All'):
    rr=[r for r in records if g=='All' or r['instance_uid'].startswith('SUKP_Set_'+g+':')]
    uids={r['instance_uid'] for r in rr};assert len(rr)==10*len(uids)
    q=dict(instances=len(uids),runs=len(rr))
    for field,key in [('profit_200','200'),('final_profit','assigned')]:
        q['attainments_'+key]=sum(r[field]==r['bkv'] for r in rr)
        q['attainment_percent_'+key]=100*q['attainments_'+key]/len(rr)
        q['gap_percent_'+key]=statistics.mean(100*(r['bkv']-r[field])/r['bkv'] for r in rr)
        q['best_matches_'+key]=sum(max(r[field] for r in rr if r['instance_uid']==u)==byuid[u]['anrma_best'] for u in uids)
    summary[g]=q
    rows.append(line([g,q['instances'],f"{q['attainment_percent_200']:.2f}",f"{q['gap_percent_200']:.4f}",f"{q['attainment_percent_assigned']:.2f}",f"{q['gap_percent_assigned']:.4f}"]))
s=[r'\begin{table}[!htbp]\centering\small',r'\caption{Collection-level quality at a common 200-second observation limit and at the assigned 200/500-second budgets. Attainment is the percentage of runs reaching BKV; Gap is the mean relative profit gap in percent, with equal weight per instance. Each instance contributes ten runs. The 200-second values are reconstructed from incumbent traces.}\label{tab:budget}',r'\setlength{\tabcolsep}{5pt}',r'\begin{tabular}{@{}lrrrrr@{}}\toprule',r'Set & Instances & \multicolumn{2}{c}{At 200 s} & \multicolumn{2}{c}{Assigned budget}\\',r'\cmidrule(lr){3-4}\cmidrule(lr){5-6}',r' & & Attainment & Gap & Attainment & Gap\\\midrule',*rows,r'\bottomrule\end{tabular}\end{table}']
(ROOT/'tables/budget_summary.tex').write_text('\n'.join(s)+'\n',encoding='utf-8')

# Resample seed pairs, preserving the six/four allocation to collection sessions.
d=json.loads((ROOT/'data/temperature_800/ANALISIS_FINAL_DINAMICA.json').read_text(encoding='utf-8'))
lookup={(c['config_id'],r['instance_uid']):r for c in d['metrics']['configurations'] for r in c['per_instance']}
order=['4850_5000_0.15_0.85','5000_4850_0.10_0.75','3000_3000_0.15_0.85']
paired=[];rng=np.random.default_rng(20260924);nboot=50000
indices=np.hstack([rng.integers(0,6,(nboot,6)),rng.integers(6,10,(nboot,4))])
for name in order:
    uid='SUKP_Set_III:sukp_'+name
    f={r['seed']:r for r in lookup['fixed_003',uid]['observations']};a={r['seed']:r for r in lookup['reactive_all',uid]['observations']}
    seeds=sorted(f);assert seeds==sorted(a) and len(seeds)==10
    p=np.array([a[k]['nominal_profit']-f[k]['nominal_profit'] for k in seeds],dtype=float)
    t=np.array([a[k]['t_budget_seconds']-f[k]['t_budget_seconds'] for k in seeds],dtype=float)
    q=dict(instance=name,seeds=seeds,profit_differences=p.tolist(),restricted_time_differences=t.tolist())
    for name2,values in [('profit',p),('restricted_time',t)]:
        q[name2+'_mean']=float(np.mean(values));q[name2+'_interval']=np.quantile(values[indices].mean(axis=1),[.025,.975]).tolist()
    paired.append(q)
def ci(q,key):
    lo,hi=q[key+'_interval'];return f"${q[key+'_mean']:.2f}\\;[{lo:.2f},\\,{hi:.2f}]$"
s=[r'\begin{table}[!htbp]\centering\footnotesize',r'\caption{Dynamic minus fixed temperature: mean paired differences and pointwise 95\% bootstrap intervals. Positive profit differences favor the dynamic policy; negative restricted-time differences favor it. Resampling preserves the two collection sessions.}\label{tab:paired}',r'\setlength{\tabcolsep}{3pt}',r'\begin{tabular}{@{}lcc@{}}\toprule',r'Instance & Profit difference & $t_{\mathrm r}$ difference (s)\\\midrule']
for q in paired:s.append(line([r'\texttt{'+q['instance'].replace('_',r'\_')+'}',ci(q,'profit'),ci(q,'restricted_time')]))
s += [r'\bottomrule\end{tabular}\end{table}']
(ROOT/'tables/temperature_paired.tex').write_text('\n'.join(s)+'\n',encoding='utf-8')

# Distinct counts and structural distance answer separate questions on one figure.
diag=json.loads((ROOT/'data/graybox_diagnostic.json').read_text(encoding='utf-8'))
uids=[r['instance_uid'] for r in diag['per_instance']]
distance=[]
for uid in uids:
    rr=[r for r in e['distances'] if r['instance_uid']==uid];assert len(rr)==10
    q=dict(instance_uid=uid)
    for pop in ('current','best'):
        q[pop+'_unique']=statistics.mean(r[pop+'_unique_solutions'] for r in rr)
        q[pop+'_percent']=100*statistics.mean(r[pop+'_mean_pairwise_hamming_fraction'] for r in rr)
        for outcome in (True,False):
            subgroup=[r for r in rr if r['reference_hit']==outcome]
            q[pop+('_success' if outcome else '_failure')]=dict(n=len(subgroup),mean_hamming_percent=100*statistics.mean(r[pop+'_mean_pairwise_hamming_fraction'] for r in subgroup))
    distance.append(q)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'ps.fonttype':42,'axes.unicode_minus':False})
fig,axes=plt.subplots(2,1,figsize=(7.3,5.2),layout='constrained')
y=np.arange(len(uids));labels=[u.replace('SUKP_Set_','').replace(':sukp_',': ') for u in uids]
for ax,field,title,xlabel in [(axes[0],'unique','(a) How many different selections?','Distinct selections among 128 trajectories'),(axes[1],'percent','(b) How far apart are the selections?','Mean pairwise Hamming distance (% of items)')]:
    bx=[r['best_'+field] for r in distance];x=[r['current_'+field] for r in distance]
    ax.hlines(y,bx,x,color='#b0b0b0',lw=1.3)
    ax.scatter(bx,y,s=36,color='#2166ac',label='Stored incumbents',zorder=3)
    ax.scatter(x,y,s=32,marker='s',color='#b35806',label='Current selections',zorder=3)
    ax.set_yticks(y,labels,fontsize=8);ax.invert_yaxis();ax.set_xlabel(xlabel);ax.set_title(title,loc='left',fontsize=10,pad=9)
    ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
axes[0].set_xlim(0,134);axes[0].legend(loc='upper left',bbox_to_anchor=(0,1.29),ncol=2,frameon=False,fontsize=8)
axes[1].set_xlim(0,6)
fig.savefig(ROOT/'figures/memory_diversity.pdf',bbox_inches='tight');fig.savefig(ROOT/'figures/memory_diversity.png',dpi=180,bbox_inches='tight');plt.close(fig)
result=dict(budget_summary=summary,temperature_paired=paired,bootstrap=dict(seed=20260924,resamples=nboot,interval='pointwise percentile 95%',strata_sizes=[6,4],unit='paired run seed within each instance',simultaneous_coverage_claim=False),distance_summary=distance,gpu_executed=False)
(ROOT/'data/review_analyses_v6.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'budget':summary,'paired':[{k:v for k,v in q.items() if k not in ('seeds','profit_differences','restricted_time_differences')} for q in paired]},indent=2))
