import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')
name = '排查结果'

bins = [0, 1,100,200,300,400, 500, 1000, float('inf')]
labels = ['0', '1-100', '100-200','200-300','300-400','400-500','500-1000', '1000+']

nullCountAI = df[name].isnull().sum()
df['裁判文书范围'] = pd.cut(df[name].fillna(-1), bins=bins, labels=labels, right=False)
dataCountAI = df['裁判文书范围'].value_counts().sort_index()
dataCountAI['未提供'] = nullCountAI
AIper = (dataCountAI/dataCountAI.sum())*100
plt.figure(figsize=(9,7))
ax1 = AIper.plot(kind='bar')
#plt.title('AIGC行业招聘公司风险排查统计图(百分比)')
plt.xlabel('风险存在数量')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.12)
plt.figtext(0.5, 0.01, '图25. AIGC行业招聘公司风险排查统计图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图25. AIGC行业招聘公司风险排查统计图(百分比).png',dpi=300)
plt.show()


nullCountIT = dt[name].isnull().sum()
dt['裁判文书范围'] = pd.cut(dt[name].fillna(-1), bins=bins, labels=labels, right=False)
dataCountIT = dt['裁判文书范围'].value_counts().sort_index()
dataCountIT['未提供'] = nullCountIT
ITper = (dataCountIT/dataCountIT.sum())*100
ax2 = ITper.plot(kind='bar')
plt.title('IT行业招聘公司风险排查统计图(百分比)')
plt.xlabel('风险存在数量')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()


ITper = ITper.reindex(AIper.index, fill_value=0)
difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
plt.figure(figsize=(9,7))
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业招聘公司风险排查差异图(百分比）')
plt.xlabel('风险存在数量')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.8
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.12)
plt.figtext(0.5, 0.01, '图26. AIGC与IT行业招聘公司风险排查差异图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图26. AIGC与IT行业招聘公司风险排查差异图(百分比).png',dpi=300)
plt.show()