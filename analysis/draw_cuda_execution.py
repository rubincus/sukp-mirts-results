"""Vector execution diagram; descriptive mapping verified against the frozen kernel.
CPU only. The illustration does not encode measured runtimes or synchronization
between blocks. Its arrows describe control and data dependencies.
"""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'ps.fonttype':42})
fig,ax=plt.subplots(figsize=(7.6,6.8))
fig.subplots_adjust(left=.012,right=.988,bottom=.012,top=.988)
ax.set(xlim=(0,100),ylim=(0,100));ax.axis('off')
ink='#263445';blue='#315d86';green='#32695a';orange='#987128'
def box(x,y,w,h,body,fc='#f3f5f7',ec=ink,fontsize=9,weight='normal'):
    patch=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.30,rounding_size=0.6',facecolor=fc,edgecolor=ec,lw=.9,zorder=2)
    ax.add_patch(patch)
    if body:ax.text(x+w/2,y+h/2,body,ha='center',va='center',fontsize=fontsize,color=ink,linespacing=1.45,fontweight=weight,zorder=3)
def arrow(points,color=ink,dashed=False,ends='-|>'):
    for start,end in zip(points[:-2],points[1:-1]):
        ax.plot([start[0],end[0]],[start[1],end[1]],color=color,lw=.9,ls='--' if dashed else '-',zorder=3)
    a=FancyArrowPatch(points[-2],points[-1],arrowstyle=ends,mutation_scale=9,linewidth=.9,color=color,linestyle='--' if dashed else '-',zorder=3)
    ax.add_patch(a)
ax.text(2,98,'(a) Host control and independent CUDA blocks',fontsize=11,fontweight='bold',va='top',color=ink)
box(2,68,25,25,'HOST (CPU)\n\nSearch clock\nLaunch and synchronize\nRecord best and profiles',fc='#eaf1f8',ec=blue,fontsize=9)
box(43,65,55,29,'',fc='#f3f8f5',ec=green)
ax.text(70.5,92.3,'DEVICE (GPU): B = 128 blocks',ha='center',fontsize=9.5,fontweight='bold',color=green)
box(45,83,51,8,'Read-only instance arrays\nProfits, weights, incidence, item keys',fc='#eef1f3',fontsize=9)
for x,label in [(45,'1'),(63,'2'),(82,'B')]:
    box(x,69,14,10,'Block '+label+'\nTrajectory '+label,fc='#e4f0e9',ec=green,fontsize=8.6)
    arrow([(x+7,83),(x+7,79)],green)
ax.text(79.5,74,'...',ha='center',va='center',fontsize=14,color=green)
arrow([(27,83),(43,83)],blue)
ax.text(35,85.2,'launch k steps',ha='center',fontsize=8,color=blue)
arrow([(43,72),(27,72)],blue)
ax.text(35,74.2,'status + best',ha='center',fontsize=8,color=blue)
box(43,54,55,7,'Persistent states + private tabu tables\nOne disjoint region per trajectory',fc='#fbf5e8',ec=orange,fontsize=9)
arrow([(52,61),(52,65)],orange,ends='<->')
arrow([(89,61),(89,65)],orange,ends='<->')
ax.text(14.5,62.5,'Pack, allocate and warm up\nbefore the search clock',ha='center',va='center',fontsize=8.2,color=blue,linespacing=1.4)
ax.text(70.5,50.4,'No incumbent or history exchange between blocks',ha='center',fontsize=8.4,color=green)
ax.plot([2,98],[47.5,47.5],color='#ccd2d9',lw=.8)

ax.text(2,44.8,'(b) Within one block: 128 threads cooperate',fontsize=11,fontweight='bold',va='top',color=ink)
box(2,32.8,96,7.8,'Load current selection, incumbent and coverage into shared memory\nThe private tabu table remains in global device memory',fc='#f3f5f7',fontsize=9)
stages=[(2,21,'Check phase\nRestart if due\nRetain history','#fbf5e8',orange),
        (28,21,'Rank removal (tabu)\nBuild coverage masks\nCompute item costs','#eaf1f8',blue),
        (54,21,'Reduce candidates\nConstruction or tabu\nAt most 5 tabu moves','#e4f0e9',green),
        (80,18,'Apply accepted move\nUpdate coverage\nHistory + incumbent','#eaf1f8',blue)]
for x,w,label,color,edge in stages:box(x,15,w,13,label,fc=color,ec=edge,fontsize=8.6)
arrow([(12.5,32.8),(12.5,28)])
for start,end in [(23,28),(49,54),(75,80)]:arrow([(start,21.5),(end,21.5)])
arrow([(89,15),(89,10),(12.5,10),(12.5,15)],color=green,dashed=True)
ax.text(50,7.3,'Repeat up to k steps; synchronize threads between dependent stages',ha='center',fontsize=8.5,color=green)
ax.text(50,2,'At batch end, save trajectory state. The next launch resumes the same trajectory.',ha='center',fontsize=9,color=ink)
for ext in ('pdf','png','svg'):
    fig.savefig(ROOT/f'figures/cuda_execution.{ext}',dpi=220,bbox_inches='tight',pad_inches=.06)
plt.close(fig)
(ROOT/'data/cuda_diagram_provenance.json').write_text(json.dumps({
    'kernel_sha256':'69beec47c32cabe4550ee4cfe00c73896575bc6f0958632e642df2d9bcb443ac',
    'source_kernel':'sukp_kernel_large_reduced_bitset.cu',
    'source_host':'sukp_gpu_profiled.py',
    'verified_mapping':{'blocks':128,'threads_per_block':128,'tabu_slots_per_trajectory':65536,'maximum_tabu_moves':5,'maximum_steps_per_batch':256,'instance_data':'read-only device arrays','trajectory_state':'shared during launch, persistent device arrays between launches','tabu_history':'private per trajectory, global device memory','incumbent_exchange_between_blocks':False,'host_best_feedback_to_blocks':False},
    'interpretation':'Conceptual control/data-flow illustration, not a timeline or measured speedup.'},indent=2),encoding='utf-8')
print('Generated CUDA execution diagram in PDF, PNG, and editable SVG.')
