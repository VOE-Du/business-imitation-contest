import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
#导入数据
df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

df.replace('-', np.nan, inplace=True)
dt.replace('-', np.nan, inplace=True)

df['成立年份'] = df['成立日期'].astype(str).str.extract(r'(\d{4})').astype(float)
df['成立时间'] = 2024 - df['成立年份']
dataAI = df['成立时间']
df['成立时间'] = pd.to_numeric(df['成立时间'], errors='coerce')
bins = [-1,5,10,15,20,25,30,35,40,float('inf')]
label = ['0-5', '5-10', '10-15','15-20', '20-25','25-30','30-35','35-40','40以上']
df['range'] = pd.cut(df['成立时间'], bins=bins, labels=label)
dataAI = df['range'].value_counts().sort_index()
nullCount = df['成立日期'].isnull().sum()
dataAI['未提供'] = nullCount
AIper = (dataAI/dataAI.sum())*100
plt.figure(figsize=(9,7))
ax1 = AIper.plot(kind='bar')
plt.xlabel('成立时间（年）')
plt.ylabel('数量(百分比)')
#plt.title('AIGC行业公司成立时间分布(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height+0.5
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.1)
plt.figtext(0.5, 0.01, '图21. AIGC行业公司成立时间分布(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图21. AIGC行业公司成立时间分布(百分比).png',dpi=300)
plt.show()





dt['成立年份'] = dt['成立日期'].astype(str).str.extract(r'(\d{4})').astype(float)
dt['成立时间'] = 2024 - dt['成立年份']
dataIT = dt['成立时间']
dt['成立时间'] = pd.to_numeric(dt['成立时间'], errors='coerce')
dt['range'] = pd.cut(dt['成立时间'], bins=bins, labels=label)
dataIT = dt['range'].value_counts().sort_index()
nullCount = dt['成立时间'].isnull().sum()
dataIT['未提供'] = nullCount
ITper = (dataIT/dataIT.sum())*100
difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业招聘公司成立时间差异图(百分比）')
plt.xlabel('成立时间')
plt.ylabel('公司数量(百分比）')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.95
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图22. AIGC与IT行业招聘公司成立时间差异图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图22. AIGC与IT行业招聘公司成立时间差异图(百分比).png',dpi=300)
plt.show()

'''
ax2 = ITper.plot(kind='bar')
plt.xlabel('成立时间（年）')
plt.ylabel('数量(百分比)')
plt.title('IT行业公司成立时间分布(百分比)')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height+0.5
    else:
        label_position = height
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()
'''

