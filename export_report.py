"""
Export all graphs and print summary statistics for the Pilot Study I report.
Run from the project root: python export_report.py
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests

os.makedirs('figures', exist_ok=True)

# ── Load data ────────────────────────────────────────────────────────────────
df_pre = pd.read_csv(r'data/Pilot Test I (SIGGRAPH)/Questionnaire Type I - Focus Lenses User Study - EmD Lab (Responses) - Form Responses 1.csv')
df_post = pd.read_csv(r'data/Pilot Test I (SIGGRAPH)/Questionnaire Type II - Focus Lenses User Study - EmD Lab (Responses) - Form Responses 2.csv')
df_likert = pd.read_csv(r'data/Pilot Test I (SIGGRAPH)/Questionnaire Type III - Focus Lenses User Study - EmD Lab (Responses) - Form Responses 1.csv')

df_pre = df_pre.drop(columns=['Timestamp'])
df_post = df_post.drop(columns=['Timestamp'])
df_likert = df_likert.drop(columns=['Timestamp'])

df_likert = df_likert[df_likert['Participant ID'] != 'Test']

symptom_cols = [c for c in df_pre.columns if c != 'Participant ID']
for col in symptom_cols:
    df_pre[col] = pd.to_numeric(df_pre[col], errors='coerce')
    df_post[col] = pd.to_numeric(df_post[col], errors='coerce')

question_cols = [c for c in df_likert.columns if c != 'Participant ID']
for col in question_cols:
    df_likert[col] = pd.to_numeric(df_likert[col], errors='coerce')

df_likert = df_likert.dropna(subset=['Participant ID'])

# ── SSQ merged ───────────────────────────────────────────────────────────────
merged = df_pre.merge(df_post, on='Participant ID', suffixes=('_pre', '_post'))
pre_cols = [c + '_pre' for c in symptom_cols]
post_cols = [c + '_post' for c in symptom_cols]

pre_long = merged[['Participant ID'] + pre_cols].melt(
    id_vars='Participant ID', var_name='Symptom', value_name='Score')
pre_long['Symptom'] = pre_long['Symptom'].str.replace('_pre$', '', regex=True)

post_long = merged[['Participant ID'] + post_cols].melt(
    id_vars='Participant ID', var_name='Symptom', value_name='Score')
post_long['Symptom'] = post_long['Symptom'].str.replace('_post$', '', regex=True)

# ── Figure 1: SSQ Pre/Post Box Plots ────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12), sharex=True, sharey=True)

sns.boxplot(data=pre_long, x='Symptom', y='Score', color='#2ecc71', width=0.5, ax=ax1)
sns.stripplot(data=pre_long, x='Symptom', y='Score', color='black', alpha=0.4, size=4, jitter=True, ax=ax1)
ax1.set_title('SSQ Pre-task Symptoms', fontsize=15, fontweight='bold')
ax1.set_ylabel('Severity', fontsize=12)
ax1.set_xlabel('')
ax1.set_ylim(0.5, 3.5)
ax1.set_yticks([1, 2, 3])
ax1.set_yticklabels(['1 (None)', '2 (Slight)', '3 (Moderate)'])
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.tick_params(axis='x', labelbottom=False)

sns.boxplot(data=post_long, x='Symptom', y='Score', color='#e74c3c', width=0.5, ax=ax2)
sns.stripplot(data=post_long, x='Symptom', y='Score', color='black', alpha=0.4, size=4, jitter=True, ax=ax2)
ax2.set_title('SSQ Post-task Symptoms', fontsize=15, fontweight='bold')
ax2.set_ylabel('Severity', fontsize=12)
ax2.set_xlabel('')
ax2.set_ylim(0.5, 3.5)
ax2.set_yticks([1, 2, 3])
ax2.set_yticklabels(['1 (None)', '2 (Slight)', '3 (Moderate)'])
ax2.grid(axis='y', alpha=0.3, linestyle='--')
ax2.tick_params(axis='x', rotation=45)
plt.setp(ax2.get_xticklabels(), ha='right')
plt.tight_layout()
fig.savefig('figures/ssq_boxplots.png', dpi=200, bbox_inches='tight')
plt.close(fig)
print('Saved figures/ssq_boxplots.png')

# ── Figure 2: Likert Box Plot ────────────────────────────────────────────────
short_labels = {
    'To what extent did you feel the device improved your juggling skills? ': 'Improved Skills',
    'To what extent did you feel in control of your actions while using the device?': 'Felt in Control',
    'How much effort did you have to exert while using the device?': 'Effort Required',
    'How would you rate the level of assistance provided by the device?': 'Assistance Level',
    'How comfortable were you while using the device?': 'Comfort',
    'How confident were you while using the device?': 'Confidence',
}

likert_long = df_likert.melt(id_vars='Participant ID', value_vars=question_cols,
                              var_name='Question', value_name='Score')
likert_long['Question_Short'] = likert_long['Question'].map(short_labels)
likert_long['Question_Short'] = likert_long['Question_Short'].fillna(
    likert_long['Question'].str[:30])

fig, ax = plt.subplots(figsize=(12, 7))
sns.boxplot(data=likert_long, x='Question_Short', y='Score', color='#3498db', ax=ax)
ax.set_title('Post-task Likert Responses', fontsize=16, fontweight='bold')
ax.set_ylabel('Rating (1\u20137)', fontsize=12)
ax.set_xlabel('')
ax.set_ylim(0.5, 7.5)
ax.set_yticks(range(1, 8))
ax.tick_params(axis='x', rotation=30)
plt.setp(ax.get_xticklabels(), ha='right')
ax.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
fig.savefig('figures/likert_boxplot.png', dpi=200, bbox_inches='tight')
plt.close(fig)
print('Saved figures/likert_boxplot.png')

# ── Figure 3: Likert by Condition Bar Chart ──────────────────────────────────
raw_jug = pd.read_csv(
    r'data/Pilot Test I (SIGGRAPH)/Focus Lenses_ Juggling Video Analysis - Sheet1.csv',
    header=None
)

condition_map = {}
for i in range(2, raw_jug.shape[0]):
    row = raw_jug.iloc[i]
    pid = row[0]
    cond = row[19]
    if pd.notna(pid) and str(pid).strip() != '' and pd.notna(cond) and str(cond).strip() != '':
        condition_map[str(int(float(pid)))] = str(cond).strip()

likert_long['Condition'] = likert_long['Participant ID'].astype(str).map(condition_map)
likert_cond = likert_long.dropna(subset=['Condition'])

conditions = ['AFL', 'VST', 'IFL']
cond_palette = {'AFL': '#2ecc71', 'VST': '#3498db', 'IFL': '#e74c3c'}

means = likert_cond.groupby(['Question_Short', 'Condition'])['Score'].mean().reset_index()

fig, ax = plt.subplots(figsize=(12, 7))
question_labels = list(short_labels.values())
x = np.arange(len(question_labels))
bar_width = 0.25

for i, cond in enumerate(conditions):
    cond_means = means[means['Condition'] == cond].set_index('Question_Short')
    vals = [cond_means.loc[q, 'Score'] if q in cond_means.index else 0
            for q in question_labels]
    ax.bar(x + i * bar_width, vals, bar_width, label=cond,
           color=cond_palette[cond], edgecolor='white', linewidth=0.5)

ax.set_title('Post-task Likert Responses by Condition (Mean)', fontsize=16, fontweight='bold')
ax.set_ylabel('Mean Rating (1\u20137)', fontsize=12)
ax.set_xlabel('')
ax.set_ylim(0, 7.5)
ax.set_yticks(range(1, 8))
ax.set_xticks(x + bar_width)
ax.set_xticklabels(question_labels, rotation=30, ha='right')
ax.legend(title='Condition')
ax.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
fig.savefig('figures/likert_by_condition.png', dpi=200, bbox_inches='tight')
plt.close(fig)
print('Saved figures/likert_by_condition.png')

# ── Juggling data ────────────────────────────────────────────────────────────
juggling_records = []
for i in range(2, raw_jug.shape[0]):
    row = raw_jug.iloc[i]
    pid = row[0]
    if pd.isna(pid) or str(pid).strip() == '':
        continue
    pid = int(float(pid))
    juggling_records.append({
        'Participant': pid,
        'Metric 1': pd.to_numeric(row[16], errors='coerce'),
        'Metric 2': pd.to_numeric(row[17], errors='coerce'),
        'Metric 3': pd.to_numeric(row[18], errors='coerce'),
        'Condition': str(row[19]).strip() if pd.notna(row[19]) else None,
    })

df_jug = pd.DataFrame(juggling_records)
metrics = ['Metric 1', 'Metric 2', 'Metric 3']

# ── Kruskal-Wallis ───────────────────────────────────────────────────────────
kw_results = []
for metric in metrics:
    groups = [df_jug.loc[df_jug['Condition'] == c, metric].dropna().values for c in conditions]
    H, p = stats.kruskal(*groups)
    kw_results.append({'Metric': metric, 'H': H, 'p': p})

df_kw = pd.DataFrame(kw_results)
reject, p_adj, _, _ = multipletests(df_kw['p'], method='fdr_bh')
df_kw['p_adjusted'] = p_adj
df_kw['Reject H0'] = reject

# ── Figure 4: Juggling Performance Box Plots ─────────────────────────────────
jug_long = df_jug.melt(id_vars=['Participant', 'Condition'],
                        value_vars=metrics,
                        var_name='Metric', value_name='Value')
jug_long = jug_long.dropna(subset=['Value'])

fig, axes = plt.subplots(1, 3, figsize=(14, 5), sharey=False)
for i, metric in enumerate(metrics):
    ax = axes[i]
    subset = jug_long[jug_long['Metric'] == metric]
    sns.boxplot(data=subset, x='Condition', y='Value', order=conditions,
                color='white', width=0.5, ax=ax)
    sns.stripplot(data=subset, x='Condition', y='Value', order=conditions,
                  hue='Condition', hue_order=conditions, palette=cond_palette,
                  size=8, jitter=True, ax=ax, legend=False)
    row = df_kw[df_kw['Metric'] == metric].iloc[0]
    ax.set_title(f'{metric}\nH={row["H"]:.3f}, p_adj={row["p_adjusted"]:.3f}',
                 fontsize=12, fontweight='bold')
    ax.set_ylabel('Value' if i == 0 else '')
    ax.set_xlabel('Condition')
    ax.grid(axis='y', alpha=0.3, linestyle='--')

fig.suptitle('Juggling Performance by Condition', fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
fig.savefig('figures/juggling_performance.png', dpi=200, bbox_inches='tight')
plt.close(fig)
print('Saved figures/juggling_performance.png')

# ── Print all statistics for markdown ────────────────────────────────────────
print('\n' + '=' * 70)
print('SSQ SYMPTOMS: MEAN +/- STD')
print('=' * 70)
print(f'{"Symptom":<30} {"Pre-task":>15} {"Post-task":>15}')
print('-' * 60)
for symptom in symptom_cols:
    pre_vals = merged[symptom + '_pre']
    post_vals = merged[symptom + '_post']
    print(f'{symptom:<30} {pre_vals.mean():>6.2f} +/- {pre_vals.std():>4.2f}'
          f'   {post_vals.mean():>6.2f} +/- {post_vals.std():>4.2f}')

print(f'\nMatched participants: {len(merged)}')

print(f'\n{"=" * 70}')
print('LIKERT QUESTIONS: MEAN +/- STD')
print('=' * 70)
print(f'{"Question":<30} {"Mean +/- Std":>15}  {"Median":>7}')
print('-' * 55)
for q in question_cols:
    vals = df_likert[q].dropna()
    label = short_labels.get(q, q[:30])
    print(f'{label:<30} {vals.mean():>6.2f} +/- {vals.std():>4.2f}  {vals.median():>7.1f}')

print(f'\nParticipants: {len(df_likert)}')

print(f'\n{"=" * 70}')
print('LIKERT BY CONDITION: MEAN')
print('=' * 70)
print(f'{"Question":<20} {"AFL":>8} {"VST":>8} {"IFL":>8}')
print('-' * 48)
for q_label in question_labels:
    row_str = f'{q_label:<20}'
    for cond in conditions:
        sub = likert_cond[(likert_cond['Question_Short'] == q_label) &
                          (likert_cond['Condition'] == cond)]['Score']
        row_str += f' {sub.mean():>7.2f}' if len(sub) > 0 else f' {"N/A":>7}'
    print(row_str)

print(f'\nCondition mapping: {condition_map}')

print(f'\n{"=" * 70}')
print('JUGGLING PERFORMANCE')
print('=' * 70)
print(df_jug.to_string(index=False))

print(f'\n{"=" * 70}')
print('JUGGLING DESCRIPTIVE STATS BY CONDITION')
print('=' * 70)
for metric in metrics:
    print(f'\n{metric}:')
    print(f'  {"Condition":<12} {"n":>3}  {"Mean":>8}  {"Std":>8}  {"Median":>8}')
    print(f'  {"-" * 45}')
    for cond in conditions:
        vals = df_jug.loc[df_jug['Condition'] == cond, metric].dropna()
        print(f'  {cond:<12} {len(vals):>3}  {vals.mean():>8.2f}  {vals.std():>8.2f}  {vals.median():>8.2f}')

print(f'\n{"=" * 70}')
print('KRUSKAL-WALLIS H TEST RESULTS')
print('=' * 70)
print(f'  {"Metric":<12} {"H":>8}  {"p (raw)":>10}  {"p (B-H adj)":>12}  {"Reject H0"}')
print(f'  {"-" * 58}')
for _, row in df_kw.iterrows():
    print(f'  {row["Metric"]:<12} {row["H"]:>8.4f}  {row["p"]:>10.4f}  {row["p_adjusted"]:>12.4f}  {row["Reject H0"]}')

print('\nDone.')
