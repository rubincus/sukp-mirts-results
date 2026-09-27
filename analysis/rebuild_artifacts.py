"""CPU-only: reproduce every generated manuscript table and figure from evidence.
Run from any directory with Python 3, numpy, and matplotlib. No solver imports.
"""
from pathlib import Path
import csv, json, statistics
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/'data/audited_132.json').read_text(encoding='utf-8'))
rows=d['instances']
def wtl(vals):
    vals=list(vals)
    return dict(win=sum(v>1e-7 for v in vals),tie=sum(abs(v)<=1e-7 for v in vals),loss=sum(v< -1e-7 for v in vals))
s={}
assert len(rows)==132 and len({r['instance_uid'] for r in rows})==132
for r in rows:
    assert sorted(q['seed'] for q in r['runs'])==list(range(11,111,11))
    assert r['gpu_best']==max(q['profit'] for q in r['runs'])==r['anrma_best']
    assert abs(statistics.mean(q['profit'] for q in r['runs'])-r['gpu_mean'])<1e-9
    assert abs(statistics.stdev(q['profit'] for q in r['runs'])-r['gpu_sample_std'])<1e-8
for g in ('I','II','III'):
    rr=[r for r in rows if r['dataset_id']=='SUKP_Set_'+g]
    subset=[r for r in rr if r['same_target_reported_reliability_subset']]
    s[g]=dict(n=len(rr),mean_wtl=wtl(r['gpu_mean']-r['anrma_mean'] for r in rr),gap=statistics.mean(100*(r['anrma_best']-r['gpu_mean'])/r['anrma_best'] for r in rr),hits=sum(r['reference_hits'] for r in rr),timing_subset=len(subset),gpu_t=statistics.mean(r['gpu_reference_mean_seconds_conditional'] for r in subset),anrma_t=statistics.mean(r['anrma_avg_time_to_fbest_seconds'] for r in subset),lower_t=sum(r['gpu_reference_mean_seconds_conditional']<r['anrma_avg_time_to_fbest_seconds'] for r in subset))
with (ROOT/'data/published_shared_instances.csv').open(encoding='utf-8',newline='') as f:
    literature=list(csv.DictReader(f))
byname={r['instance']:r for r in rows if r['dataset_id']=='SUKP_Set_I'}
s['historical']=[]
for algo in ('MSBTS','RLABC','SWAP'):
    rr=[r for r in literature if r['algorithm']==algo]
    s['historical'].append(dict(algorithm=algo,n=len(rr),best_wtl=wtl(byname[r['instance']]['gpu_best']-float(r['best']) for r in rr),mean_wtl=wtl(byname[r['instance']]['gpu_mean']-float(r['mean']) for r in rr),reference_mean_gap=statistics.mean(100*(byname[r['instance']]['anrma_best']-float(r['mean']))/byname[r['instance']]['anrma_best'] for r in rr),gpu_mean_gap=statistics.mean(100*(byname[r['instance']]['anrma_best']-byname[r['instance']]['gpu_mean'])/byname[r['instance']]['anrma_best'] for r in rr)))
dg=json.loads((ROOT/'data/graybox_diagnostic.json').read_text(encoding='utf-8'))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':9,'axes.titlesize':10,'pdf.fonttype':42,'ps.fonttype':42,'axes.unicode_minus':False})
COLORS={'I':'#2166ac','II':'#b35806','III':'#527d3e'}
def save(fig,name):
    fig.savefig(ROOT/f'figures/{name}.pdf',bbox_inches='tight')
    fig.savefig(ROOT/f'figures/{name}.png',dpi=180,bbox_inches='tight')
    plt.close(fig)
def write(name,txt): (ROOT/'tables'/name).write_text(txt,encoding='utf-8')
def line(vals):return ' & '.join(map(str,vals))+r' \\'+'\n'
def triple(q):return '/'.join(str(q[k]) for k in ('win','tie','loss'))
def bold(v,yes):return r'\textbf{'+v+'}' if yes else v
def instance(r):return r['instance'].replace('sukp_','').replace('_',r'\_')
def key(r):
    p=r['instance'].split('_')[1:]
    return tuple(map(float,p))

fig,axes=plt.subplots(1,2,figsize=(7.25,3.35),layout='constrained')
for g in ('I','II','III'):
    rr=[q for r in rows if r['dataset_id']=='SUKP_Set_'+g for q in r['runs']]
    times=sorted(q['time_to_reference_observed_seconds'] for q in rr if q['reference_hit'] and q['time_to_reference_observed_seconds']<=200)
    axes[0].step([.001]+times+[200],[0]+[100*(k+1)/len(rr) for k in range(len(times))]+[100*len(times)/len(rr)],where='post',label=f'Set {g} (n={len(rr)})',color=COLORS[g],lw=1.5)
axes[0].set(xscale='log',xlim=(.001,200),ylim=(0,102),xlabel='Observed search time (s)',ylabel='Runs attaining the BKV (%)',title='(a) Common first 200 s')
axes[0].set_xticks([.001,.01,.1,1,10,100],['0.001','0.01','0.1','1','10','100'])
axes[0].tick_params(axis='x',labelsize=7)
axes[0].legend(loc='lower right',frameon=False,fontsize=8)
hard=[r for r in rows if r['assigned_seconds']==500]
for r,c,style in zip(hard,('#7650a1','#a55a22'),('-','--')):
    times=sorted(q['time_to_reference_observed_seconds'] for q in r['runs'] if q['reference_hit'])
    label=r['instance'].replace('sukp_','').replace('_0.',' / .')
    axes[1].step([0]+times+[500],[0]+[10*(k+1) for k in range(len(times))]+[10*len(times)],where='post',label=label,color=c,ls=style,lw=1.7)
axes[1].set(xlim=(0,500),ylim=(0,102),xlabel='Observed search time (s)',title='(b) The two 500 s cases')
axes[1].legend(loc='upper left',frameon=False,fontsize=7.4)
for ax in axes:ax.grid(alpha=.2);ax.set_axisbelow(True)
save(fig,'reference_attainment')

fig,ax=plt.subplots(figsize=(7.25,3.2),layout='constrained')
rr=dg['per_instance'];y=np.arange(len(rr))
current=[r['all']['metrics']['last_current_unique']['mean'] for r in rr]
best=[r['all']['metrics']['last_best_unique']['mean'] for r in rr]
ax.hlines(y,best,current,color='#aaa',lw=1.5)
ax.scatter(best,y,s=40,color='#2166ac',label='Stored best selections',zorder=3)
ax.scatter(current,y,s=38,color='#b35806',marker='s',label='Current selections',zorder=3)
labels=[r['instance_uid'].replace('SUKP_Set_','').replace(':sukp_',': ') for r in rr]
ax.set_yticks(y,labels,fontsize=8);ax.invert_yaxis();ax.set_xlim(0,134)
ax.set_xlabel('Distinct selections among 128 trajectories (mean over 10 runs)')
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.22),ncol=2,frameon=False,fontsize=8)
ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
save(fig,'memory_diversity')


# Use the shared table builder to keep all published comparisons reproducible.
import runpy
runpy.run_path(str(ROOT/"analysis/build_group_tables.py"),run_name="__main__")
runpy.run_path(str(ROOT/"analysis/draw_cuda_execution.py"),run_name="__main__")
runpy.run_path(str(ROOT/"analysis/build_temperature_table.py"),run_name="__main__")
runpy.run_path(str(ROOT/"analysis/build_review_analyses.py"),run_name="__main__")
print("Generated 3 figures and 7 numerical tables; CPU only.")
