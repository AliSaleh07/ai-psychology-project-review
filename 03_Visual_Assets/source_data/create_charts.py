from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'statistical_infographics'
DATA = ROOT / 'source_data'
OUT.mkdir(exist_ok=True)
DATA.mkdir(exist_ok=True)

NAVY = '#102A43'
INK = '#243B53'
TEAL = '#2A9D8F'
AMBER = '#D99A2B'
BURG = '#9B3A4A'
OFF = '#F7F3EA'
GRID = '#D9E2EC'
MUTED = '#627D98'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.titleweight':'bold','axes.labelcolor':INK,'text.color':INK,'axes.edgecolor':GRID,'figure.facecolor':OFF,'axes.facecolor':OFF,'savefig.facecolor':OFF})

def save(fig, name):
    fig.savefig(OUT/name, dpi=300, bbox_inches='tight', facecolor=OFF)
    plt.close(fig)

# Chart 1: Li et al. 2023
li = pd.DataFrame({
    'outcome':['Depression','Psychological distress','Psychological well-being'],
    'effect':[0.644,0.70,0.32], 'low':[0.17,0.18,-0.13], 'high':[1.12,1.22,0.78],
    'studies':[None,13,8], 'i2':[None,95.3,91.3]
})
li.to_csv(DATA/'chart1_li_2023.csv', index=False)
fig, ax = plt.subplots(figsize=(9,5.2))
y = np.arange(len(li))[::-1]
for yi, (_, r) in zip(y, li.iterrows()):
    color = TEAL if r['low'] > 0 else BURG
    ax.plot([r['low'], r['high']], [yi, yi], color=color, lw=4, solid_capstyle='round')
    ax.scatter(r['effect'], yi, s=90, color=color, edgecolor='white', linewidth=1.5, zorder=3)
    ax.text(r['high']+0.06, yi, f"g={r['effect']:.2f}  [{r['low']:.2f}, {r['high']:.2f}]", va='center', fontsize=10, color=INK)
ax.axvline(0, color=MUTED, lw=1.2)
ax.set_yticks(y, li['outcome'])
ax.set_xlim(-0.35,1.8)
ax.set_xlabel("Hedges' g (positive values favor AI conversational agents)")
ax.set_title('AI conversational agents: pooled effects across mental-health outcomes', loc='left', fontsize=14, color=NAVY)
ax.text(0, -0.27, '15 studies · 1,744 participants · distress I²=95.3% · well-being I²=91.3%', transform=ax.transAxes, fontsize=9.5, color=MUTED)
ax.grid(axis='x', color=GRID, lw=.8); ax.spines[['top','right','left']].set_visible(False)
save(fig,'chart1_ai_conversational_agents_forest.png')

# Chart 2: Sha et al. 2024
sha = pd.DataFrame({'estimate':[-0.552], 'low':[-0.877], 'high':[-0.226], 'studies':[14], 'participants':[286], 'i2':[71], 'range_min':[4], 'range_max':[42]})
sha.to_csv(DATA/'chart2_sha_2024.csv', index=False)
fig, ax = plt.subplots(figsize=(9,4.6))
ax.axvline(0, color=MUTED, lw=1.2)
r=sha.iloc[0]
ax.plot([r.low,r.high],[0,0], color=TEAL, lw=6, solid_capstyle='round')
ax.scatter(r.estimate,0,s=130,color=TEAL,edgecolor='white',linewidth=1.5,zorder=3)
ax.text(r.high+0.08,0,f"g={r.estimate:.3f}  [{r.low:.3f}, {r.high:.3f}]",va='center',fontsize=11)
ax.set_xlim(-1.35,0.45); ax.set_ylim(-0.7,0.7); ax.set_yticks([0],['14 included studies'])
ax.set_xlabel("Hedges' g (negative values indicate less loneliness)")
ax.set_title('Relational agents and loneliness', loc='left', fontsize=14, color=NAVY)
ax.text(0,-0.32,'286 participants · I²=71% · individual study n=4–42 · 95% Knapp–Hartung CI',transform=ax.transAxes,fontsize=9.5,color=MUTED)
ax.grid(axis='x',color=GRID,lw=.8); ax.spines[['top','right','left']].set_visible(False)
save(fig,'chart2_relational_agents_loneliness.png')

# Chart 3: OECD 2026
worker = pd.DataFrame({'category':['Extremely/very worried','Moderately/slightly worried','Not worried','Know AI-related job losses'], 'value':[16,39,43,8]})
employer = pd.DataFrame({'category':['Increased headcount','Decreased headcount','AI major factor in reduction'], 'value':[39,11,1]})
worker.to_csv(DATA/'chart3_oecd_workers.csv', index=False); employer.to_csv(DATA/'chart3_oecd_employers.csv', index=False)
fig, (ax1,ax2)=plt.subplots(1,2,figsize=(11,5),gridspec_kw={'width_ratios':[1.15,1]})
colors=[BURG,AMBER,TEAL,MUTED]
ax1.barh(worker.category[::-1], worker.value[::-1], color=colors[::-1])
for i,v in enumerate(worker.value[::-1]): ax1.text(v+1,i,f'{v}%',va='center',fontsize=10)
ax1.set_xlim(0,50); ax1.set_title('Workers: perceived job-security risk',loc='left',fontsize=13,color=NAVY)
ax1.set_xlabel('% of workers'); ax1.grid(axis='x',color=GRID,lw=.8); ax1.spines[['top','right','left']].set_visible(False)
cols2=[TEAL,BURG,BURG]
ax2.barh(employer.category[::-1], employer.value[::-1], color=cols2[::-1])
for i,v in enumerate(employer.value[::-1]): ax2.text(v+1,i,f'{v}%',va='center',fontsize=10)
ax2.set_xlim(0,48); ax2.set_title('AI-adopting employers: headcount',loc='left',fontsize=13,color=NAVY)
ax2.set_xlabel('% of employers'); ax2.grid(axis='x',color=GRID,lw=.8); ax2.spines[['top','right','left']].set_visible(False)
fig.suptitle('AI at work: concern is more common than reported AI-linked job loss',x=.06,ha='left',fontsize=15,fontweight='bold',color=NAVY)
fig.text(.06,.01,'OECD 2026 surveys: >22,000 workers and >8,000 employers across 13 OECD countries plus Japan. Denominators differ by question.',fontsize=9,color=MUTED)
fig.tight_layout(rect=[0,0.06,1,0.92]); save(fig,'chart3_oecd_ai_job_anxiety.png')

# Chart 4: Lee et al. 2025 CHI
lee = pd.DataFrame({'task':['Creation','Information','Advice'], 'examples':[374,303,259], 'pct':[39.96,32.37,27.67]})
lee.to_csv(DATA/'chart4_lee_2025_task_examples.csv', index=False)
fig, (ax1,ax2)=plt.subplots(1,2,figsize=(10,4.8),subplot_kw={'aspect':'equal'})
ax1.pie(lee.examples, labels=lee.task, autopct='%1.1f%%', startangle=90, colors=[TEAL,AMBER,BURG], wedgeprops={'width':0.38,'edgecolor':OFF}, textprops={'color':INK,'fontsize':10})
ax1.set_title('936 real-world GenAI use examples',fontsize=13,color=NAVY,loc='left')
crit=[555,381]
ax2.pie(crit, labels=['Reported critical-thinking activity','Other'], autopct='%1.1f%%', startangle=90, colors=[NAVY,GRID], wedgeprops={'width':0.38,'edgecolor':OFF}, textprops={'color':INK,'fontsize':10})
ax2.set_title('Self-reported critical thinking',fontsize=13,color=NAVY,loc='left')
fig.suptitle('How knowledge workers report using GenAI at work',x=.06,ha='left',fontsize=15,fontweight='bold',color=NAVY)
fig.text(.06,.01,'319 knowledge workers · 936 retained examples. Percentages describe task examples, not all workers; critical thinking was self-reported.',fontsize=9,color=MUTED)
fig.tight_layout(rect=[0,0.07,1,0.9]); save(fig,'chart4_genai_critical_thinking.png')

# Chart 5: De Freitas et al. 2025/2026 qualitative evidence timeline
stages = ['Study 1','Study 2','Study 3','Study 4','Study 5']
labels = ['User reviews\ncorrelational evidence','Experimental comparison\npar with human interaction','One-week longitudinal\nmomentary reductions','Feeling heard\nexplains reductions','Robustness check\nself-disclosure/distraction']
fig, ax = plt.subplots(figsize=(11,4.4))
ax.set_xlim(0.5,5.5); ax.set_ylim(-1,1); ax.axis('off')
ax.plot(range(1,6),[0]*5,color=TEAL,lw=3,zorder=1)
for i,(s,l) in enumerate(zip(stages,labels),1):
    ax.scatter(i,0,s=300,color=[NAVY,TEAL,AMBER,BURG,MUTED][i-1],edgecolor='white',linewidth=2,zorder=2)
    ax.text(i,0.26,s,ha='center',va='bottom',fontweight='bold',color=NAVY,fontsize=11)
    ax.text(i,-0.28,l,ha='center',va='top',color=INK,fontsize=9.5,linespacing=1.4)
ax.text(.03,.95,'AI companions and loneliness: five-study evidence map',transform=ax.transAxes,fontsize=15,fontweight='bold',color=NAVY)
ax.text(.03,.05,'De Freitas et al. report qualitative and comparative findings here; no effect sizes are added because the verified source does not provide them in the abstract.',transform=ax.transAxes,fontsize=9,color=MUTED)
save(fig,'chart5_ai_companions_five_studies.png')

print('Created charts and CSVs in', OUT)
