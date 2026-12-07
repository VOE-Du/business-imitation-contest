import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')


df['brandScaleName'] = df['brandScaleName'].replace(['0-20人', '20-99人'], '0-99人')
scaleCountAI = df['brandScaleName'].value_counts()
order = ['0-99人', '100-499人', '500-999人', '1000-9999人', '10000人以上']
scaleCountAI = scaleCountAI.reindex(order)
nullCountAI = df['brandScaleName'].isnull().sum()
scaleCountAI['未提供'] = nullCountAI
AIper = (scaleCountAI/scaleCountAI.sum())*100
plt.figure(figsize=(8,6))
ax1 = AIper.plot(kind='bar')
plt.xlabel('人数')
plt.ylabel('公司数量(百分比)')
#plt.title('AIGC行业公司员工人数(规模)(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图27. AIGC行业公司员工人数(规模)(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图27. AIGC行业公司员工人数(规模)(百分比).png',dpi=300)
plt.show()

dt['brandscalename'] = dt['brandscalename'].replace(['0-20人', '20-99人','1-49人','50-99人'], '0-99人')
dt['brandscalename'] = dt['brandscalename'].replace(['1000-2000人','2000-5000人','5000-10000人'], '1000-9999人')
scaleCountIT = dt['brandscalename'].value_counts()
order = ['0-99人', '100-499人', '500-999人', '1000-9999人', '10000人以上']
scaleCountIT = scaleCountIT.reindex(order)
nullCountIT = dt['brandscalename'].isnull().sum()
scaleCountIT['未提供'] = nullCountIT
ITper = (scaleCountIT/scaleCountIT.sum())*100
ax2 = ITper.plot(kind='bar')
plt.xlabel('人数')
plt.ylabel('公司数量(百分比)')
plt.title('IT行业公司员工人数(规模)(百分比)')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()


difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
plt.figure(figsize=(8,6))
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业行业公司员工人数差异图(规模)(百分比)')
plt.xlabel('人数')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.5
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图28. AIGC与IT行业行业公司员工人数差异图(规模)(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图28. AIGC与IT行业行业公司员工人数差异图(规模)(百分比).png',dpi=300)
plt.show()