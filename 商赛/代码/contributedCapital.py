import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

#同一单位
def convert_to_rmb(capital):
    if pd.isnull(capital):
        return None
    if '万美元' in capital:
        digital = re.findall(r'\d+', capital)
        newDig = (int(digital[0]) * 7.2)
        return  newDig
    if '万元人民币' in capital:
        digital = re.findall(r'\d+', capital)
        newDig = (int(digital[0]))
        return newDig
    if '万港元' in capital:
        digital = re.findall(r'\d+', capital)
        newDig = (int(digital[0])* 0.92)
        return newDig
    return None

dataAI = df['实缴资本'].apply(convert_to_rmb)
df = pd.DataFrame(dataAI)
bins = [0,1000, 2000, 3000,4000,5000,6000,7000,8000,9000,10000,float('inf')]
df['range'] = pd.cut(df['实缴资本'], bins=bins, labels=['0-1000', '1000-2000', '2000-3000','3000-4000', '4000-5000', '5000-6000','6000-7000','7000-8000', '8000-9000', '9000-10000','10000+'])
dataCount = df['range'].value_counts().sort_index()
nullCount = df['range'].isnull().sum()
dataCount['未提供'] = nullCount
AIper = (dataCount/dataCount.sum())*100
plt.figure(figsize=(13,6))
ax1 = AIper.plot(kind='bar')
AIper.plot(kind='bar')
#plt.title('AIGC行业招聘公司的实缴资本分布图(百分比)')
plt.xlabel('实缴资本（万元人民币）')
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
plt.figtext(0.5, 0.01, '图23. AIGC行业招聘公司的实缴资本分布图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图23. AIGC行业招聘公司的实缴资本分布图(百分比).png',dpi=300)
plt.show()

dataIT = dt['实缴资本'].apply(convert_to_rmb)
dt = pd.DataFrame(dataIT)
dt['range'] = pd.cut(dt['实缴资本'], bins=bins, labels=['0-1000', '1000-2000', '2000-3000','3000-4000', '4000-5000', '5000-6000','6000-7000','7000-8000', '8000-9000', '9000-10000','10000+'])
dataCountIT = dt['range'].value_counts().sort_index()
nullCountIT = dt['range'].isnull().sum()
dataCountIT['未提供'] = nullCountIT
ITper = (dataCountIT/dataCountIT.sum())*100
ax2 = ITper.plot(kind='bar')
plt.title('IT行业招聘公司的实缴资本分布图(百分比)')
plt.xlabel('实缴资本（万元人民币）')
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
plt.figure(figsize=(13,6))
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业公司的实缴资本差异图(百分比）')
plt.xlabel('实缴资本（万元人民币）')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height  # 正值的标签稍微下移以放在柱内
    else:
        label_position = height-0.3  # 负值的标签稍微上移以放在柱内
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图24. AIGC与IT行业公司的实缴资本差异图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图24. AIGC与IT行业公司的实缴资本差异图(百分比).png',dpi=300)
plt.show()

'''
null_count = df['newData'].isnull().sum()
print(f'空值数据的个数：{null_count}')
max = df['newData'].max()
print(max)
min = df['newData'].min()
print(min)
'''
