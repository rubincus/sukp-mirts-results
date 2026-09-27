"""One landscape comparison per SUKP set, with Best, Avg and t per method.

Missing source measurements remain missing. MSBTS evaluations from 2021 and
2026 are separate records: never attach an old timing to a newer quality value.
"""
from pathlib import Path
import csv,json,statistics
ROOT=Path(__file__).resolve().parents[1]
rows=json.loads((ROOT/'data/audited_132.json').read_text(encoding='utf-8'))['instances']
def read(name):
    with (ROOT/'data'/name).open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
legacy={(p['algorithm'],p['instance']):p for p in read('published_shared_instances.csv')}
extended={(p['algorithm'],p['instance_uid']):p for p in read('published_extended_instances.csv')}
groups={g:sorted([r for r in rows if r['dataset_id']=='SUKP_Set_'+g],key=lambda r:tuple(map(float,r['instance'].split('_')[1:]))) for g in ('I','II','III')}
methods={'I':('KBTS','MSBTS','SWAP','CuPLS','ANRMA','GPU-RNTS'),
         'II':('MSBTS','PSO-B','AES-BM','ANRMA','GPU-RNTS'),
         'III':('I2PLS','ATS-DLA','MSBTS','ANRMA','GPU-RNTS')}
def average(x):return statistics.mean(x)
def value(row,method):
    if method in ('ANRMA','GPU-RNTS'):
        prefix='anrma' if method=='ANRMA' else 'gpu'
        field='anrma_avg_time_to_fbest_seconds' if method=='ANRMA' else 'gpu_own_best_mean_seconds'
        return [row[prefix+'_best'],row[prefix+'_mean'],row[field]]
    source=legacy.get((method,row['instance'])) if row['dataset_id']=='SUKP_Set_I' else extended.get((method,row['instance_uid']))
    if source is None:return [None]*3
    return [None if source[k]=='' else float(source[k]) for k in ('best','mean','published_time')]
def fmt(x,n=2):return '--' if x is None else f'{x:.{n}f}'
def bold(text,yes):return r'\textbf{'+text+'}' if yes else text
def line(x):return ' & '.join(map(str,x))+r' \\'+'\n'
def wtl(values):
    vv=list(values);return [sum(x>1e-7 for x in vv),sum(abs(x)<=1e-7 for x in vv),sum(x< -1e-7 for x in vv)]
def cells(vv,fields,aggregate=False):
    best=max(v[0] for v in vv if v[0] is not None);mean=max(v[1] for v in vv if v[1] is not None)
    out=[]
    for (bb,aa,tt),available in zip(vv,fields):
        values=[bold(fmt(bb,2 if aggregate else 0),bb is not None and abs(bb-best)<1e-7),bold(fmt(aa),aa is not None and abs(aa-mean)<1e-7),fmt(tt,3)]
        out.extend(values[k] for k in available)
    return out
summary={}
for g,rr in groups.items():
    algos=methods[g]
    fields=[[k for k in range(3) if any(value(r,a)[k] is not None for r in rr)] for a in algos]
    ncol=2+sum(map(len,fields))
    if g=='I':
        caption=(r'Set I: 60 instances; GPU-RNTS uses ten runs. KBTS and MSBTS follow Wei and Hao~\cite{Wei2021MSBTS}; SWAP and CuPLS follow Garcia et al.~\cite{Garcia2026Operators}; ANRMA follows Wei et al.~\cite{Wei2026ANRMA}. SWAP $t$ measures a complete run; other times measure search to best (seconds). CuPLS reports Best only on the 30 larger instances. A dash denotes an unavailable entry; entirely unavailable columns are omitted. Bold marks the highest Best and Avg in each row, including ties.')
    else:
        caption=('Set '+g+': '+str(len(rr))+r' instances. Published quality values and ANRMA times follow Wei et al.~\cite{Wei2026ANRMA}, '+('Table A.2' if g=='II' else 'Table 4')+r'. GPU-RNTS uses ten runs; $t$ is in seconds. Time columns are included only when per-instance times are reported. Bold marks the highest Best and Avg in each row, including ties.')
        if g=='III':
            caption+=r' ATS-DLA values are transcribed from that comparative table, which reproduces the results of Zhou et al.~\cite{Zhou2021ATSDLA}.'
    heads=line(['Instance','BKV',*[r'\multicolumn{'+str(len(ff))+r'}{c}{'+('CuPLS (GPU)' if a=='CuPLS' else a)+'}' for a,ff in zip(algos,fields)]])
    pos=3
    for ff in fields:
        heads+=r'\cmidrule(lr){'+str(pos)+'-'+str(pos+len(ff)-1)+'}';pos+=len(ff)
    heads+='\n'+line(['','',*[['Best','Avg','$t$'][k] for ff in fields for k in ff]])+r'\midrule'+'\n'
    size='7.5' if g=='I' else '8.5'
    sep='1.5' if g=='I' else '3'
    s=r'\begingroup\fontsize{'+size+r'}{11}\selectfont\setlength{\tabcolsep}{'+sep+r'pt}\setlength{\LTleft}{\fill}\setlength{\LTright}{\fill}\setlength{\LTcapwidth}{\linewidth}'+'\n'
    s+=r'\begin{longtable}{@{}lr'+''.join('r'*len(ff)+r'@{\hspace{3pt}}' for ff in fields)+r'@{}}'+'\n'
    s+=r'\caption{'+caption+r'}\label{tab:full'+g+r'}\\\toprule'+'\n'+heads+r'\endfirsthead'+'\n'
    s+=r'\multicolumn{'+str(ncol)+r'}{l}{Table \thetable{} continued: Set '+g+r'}\\\toprule'+'\n'+heads+r'\endhead'+'\n'
    s+=r'\midrule\multicolumn{'+str(ncol)+r'}{r}{Continued on next page}\\\endfoot'+'\n'+r'\bottomrule\endlastfoot'+'\n'
    for r in rr:
        s+=line([r['instance'].replace('sukp_','').replace('_',r'\_'),r['anrma_best'],*cells([value(r,a) for a in algos],fields)])
    aggregates=[('Average (all)',rr)]
    if g=='I':aggregates=[('Average: 30 smaller',[r for r in rr if r['items']<=500]),('Average: 30 larger',[r for r in rr if r['items']>500]),('Average: all 60',rr)]
    for title,subset in aggregates:
        vals=[]
        for a in algos:
            vv=[value(r,a) for r in subset]
            vals.append([average(v[k] for v in vv) if all(v[k] is not None for v in vv) else None for k in range(3)])
        s+=r'\midrule'+'\n'+line([title,fmt(average(r['anrma_best'] for r in subset)),*cells(vals,fields,True)])
    s+=r'\end{longtable}\endgroup'+'\n'
    (ROOT/f'tables/full_{g}.tex').write_text(s,encoding='utf-8')
    summary[g]={}
    for a in algos:
        subset=[r for r in rr if value(r,a)[0] is not None];vv=[value(r,a) for r in subset]
        summary[g][a]=dict(n=len(subset),best=average(v[0] for v in vv),mean=average(v[1] for v in vv) if all(v[1] is not None for v in vv) else None,
            time=average(v[2] for v in vv) if all(v[2] is not None for v in vv) else None,
            best_wtl=wtl(r['gpu_best']-v[0] for r,v in zip(subset,vv)),
            mean_wtl=wtl(r['gpu_mean']-v[1] for r,v in zip(subset,vv)) if all(v[1] is not None for v in vv) else None)
(ROOT/'data/group_comparison_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
s=r'\begin{table}[!htbp]\centering\small'+'\n'+r'\caption{Mean search time on instances where both methods consistently attain BKV. Each column averages per-instance times equally; $t$ is in seconds.}\label{tab:times}'+'\n'+r'\begin{tabular}{lrrrr}\toprule'+'\n'+line(['Set','Instances','ANRMA $t$','GPU-RNTS $t$','Lower GPU time'])+r'\midrule'+'\n'
for g,rr in list(groups.items())+[('All',rows)]:
    subset=[r for r in rr if r['same_target_reported_reliability_subset']]
    s+=line([g,len(subset),fmt(average(r['anrma_avg_time_to_fbest_seconds'] for r in subset),3),fmt(average(r['gpu_own_best_mean_seconds'] for r in subset),3),sum(r['gpu_own_best_mean_seconds']<r['anrma_avg_time_to_fbest_seconds'] for r in subset)])
s+=r'\bottomrule\end{tabular}\end{table}'
(ROOT/'tables/times.tex').write_text(s,encoding='utf-8')
print('Generated three per-instance comparison tables and the constant-quality timing summary; empty columns omitted.')
