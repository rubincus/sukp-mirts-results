"""Recompute the separate 60-run temperature table; standard library, CPU only."""
from pathlib import Path
import json,statistics
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'data/temperature_800'
d=json.loads((SOURCE/'ANALISIS_FINAL_DINAMICA.json').read_text(encoding='utf-8'))
audit=json.loads((SOURCE/'auditoria_independiente_final.json').read_text(encoding='utf-8'))
assert d['complete'] and d['completed_runs']==d['planned_runs']==60
assert audit['all_valid'] and audit['validated_runs']==60
seeds=list(range(2026091801,2026091811));by={};rows=[]
for c in d['metrics']['configurations']:
    assert c['config_id'] in ('fixed_003','reactive_all')
    for r in c['per_instance']:
        obs=r['observations'];assert r['n']==len(obs)==10
        assert sorted(x['seed'] for x in obs)==seeds
        assert all(x['nominal_profit']==x['final_profit'] for x in obs)
        profits=[x['nominal_profit'] for x in obs]
        hits=[x['nominal_profit']==r['reference_best'] for x in obs]
        restricted=[x['first_hit_seconds'] if h else 800 for x,h in zip(obs,hits)]
        assert all(0<=t<=800 for t in restricted)
        assert all(h==x['nominal_hit'] for x,h in zip(obs,hits))
        assert all(abs(t-x['t_budget_seconds'])<1e-8 for x,t in zip(obs,restricted))
        q=dict(instance=r['instance_uid'].split(':sukp_')[1],policy=c['config_id'],n=10,best=max(profits),mean=statistics.mean(profits),std=statistics.stdev(profits),bkv=sum(hits),t_best=statistics.mean(x['own_best_seconds'] for x in obs),t_800=statistics.mean(restricted))
        assert abs(q['mean']-r['nominal_mean'])<1e-8
        assert abs(q['std']-r['nominal_sd'])<1e-8
        assert abs(q['t_800']-r['t_budget_mean'])<1e-8
        by[q['instance'],q['policy']]=(q,obs);rows.append(q)
closure=json.loads((SOURCE/'CIERRE_TEMPERATURA_800S_20260924.json').read_text(encoding='utf-8'))
for q in rows:
    old=next(x for x in closure['rows'] if (x['instance'],x['policy'])==(q['instance'],q['policy']))
    for k in ('n','best','mean','std','bkv','t_best','t_800'):assert abs(q[k]-old[k])<1e-8
paired=[]
order=['4850_5000_0.15_0.85','5000_4850_0.10_0.75','3000_3000_0.15_0.85']
for inst in order:
    f,fo=by[inst,'fixed_003'];d,do=by[inst,'reactive_all']
    fm={x['seed']:x for x in fo};dm={x['seed']:x for x in do}
    dif=[dm[s]['nominal_profit']-fm[s]['nominal_profit'] for s in seeds]
    tdif=[dm[s]['t_budget_seconds']-fm[s]['t_budget_seconds'] for s in seeds]
    paired.append(dict(instance=inst,higher=sum(x>0 for x in dif),equal=sum(x==0 for x in dif),lower=sum(x<0 for x in dif),mean_profit_difference=statistics.mean(dif),mean_restricted_time_difference=statistics.mean(tdif),dynamic_faster=sum(x<0 for x in tdif)))
lines=[r'\begin{table}[!htbp]\centering\footnotesize',r'\caption{Separate temperature comparison: ten paired seeds per policy and instance, 800 seconds per run. Attainment is the percentage reaching the BKV; std is the sample profit deviation. Both $t$ and the restricted mean $t_{\mathrm r}$ are in seconds and include all ten runs. Bold marks the highest Best and Avg within each instance.}\label{tab:temperature}',r'\setlength{\tabcolsep}{3.5pt}',r'\begin{tabular}{@{}lrrrrrr@{}}\toprule',r'Policy & Best & Avg & std & Attainment (\%) & $t$ & $t_{\mathrm r}$\\\midrule']
def bold(value,yes):return r'\textbf{'+value+'}' if yes else value
for n,inst in enumerate(order):
    if n:lines.append(r'\addlinespace')
    lines.append(r'\multicolumn{7}{@{}l}{\texttt{'+inst.replace('_',r'\_')+r'}}\\')
    rr=[by[inst,c][0] for c in ('fixed_003','reactive_all')]
    for q in rr:
        vals=[r'Fixed $T=0.03$' if q['policy']=='fixed_003' else 'Dynamic',bold(str(q['best']),q['best']==max(x['best'] for x in rr)),bold(f"{q['mean']:.2f}",q['mean']==max(x['mean'] for x in rr)),f"{q['std']:.2f}",str(q['bkv']*10),f"{q['t_best']:.2f}",f"{q['t_800']:.2f}"]
        lines.append(' & '.join(vals)+r' \\')
lines += [r'\bottomrule\end{tabular}',r'\end{table}']
(ROOT/'tables/temperature.tex').write_text('\n'.join(lines)+'\n',encoding='utf-8')
(SOURCE/'recomputed_statistics.json').write_text(json.dumps(dict(runs=60,rows=rows,paired=paired),indent=2),encoding='utf-8')
print('Temperature table: 60 observations, six complete ten-run cells, and 30 pairs verified.')
