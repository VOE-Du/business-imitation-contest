import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

data = df['参保人数']
df = pd.DataFrame(data)
df['参保人数'] = pd.to_numeric(df['参保人数'], errors='coerce')
bins = [-1,100, 500, 1000,10000,float('inf')]
df['range'] = pd.cut(df['参保人数'], bins=bins, labels=['0-100', '100-500', '500-1000','1000-10000', '10000以上'])
dataCountAI = df['range'].value_counts().sort_index()
nullCountAI = df['参保人数'].isnull().sum()
dataCountAI['未提供'] = nullCountAI
AIper = (dataCountAI/dataCountAI.sum())*100
ax1 = AIper.plot(kind='bar')
#plt.title('AIGC行业招聘公司参保人员数量图(百分比)')
plt.xlabel('人数')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图29. AIGC行业招聘公司参保人员数量图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图29. AIGC行业招聘公司参保人员数量图(百分比).png',dpi=300)
plt.show()



data = dt['参保人数']
dt = pd.DataFrame(data)
dt['参保人数'] = pd.to_numeric(dt['参保人数'], errors='coerce')
bins = [-1,100, 500, 1000,10000,float('inf')]
dt['range'] = pd.cut(dt['参保人数'], bins=bins, labels=['0-100', '100-500', '500-1000','1000-10000', '10000以上'])
dataCountIT = dt['range'].value_counts().sort_index()
nullCountIT = dt['参保人数'].isnull().sum()
dataCountIT['未提供'] = nullCountIT
ITper = (dataCountIT/dataCountIT.sum())*100
ax2 = ITper.plot(kind='bar')
#plt.title('IT行业招聘公司参保人员数量图(百分比)')
plt.xlabel('人数')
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
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业招聘公司参保人员差异图(百分比）')
plt.xlabel('人数')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.8
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图30. AIGC与IT行业招聘公司参保人员差异图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图30. AIGC与IT行业招聘公司参保人员差异图(百分比).png',dpi=300)
plt.show()
