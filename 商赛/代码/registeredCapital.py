import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')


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

bins = [0,1000, 2000, 3000,4000,5000,6000,7000,8000,9000,10000,float('inf')]
lable = ['0-1000', '1000-2000', '2000-3000','3000-4000', '4000-5000', '5000-6000','6000-7000','7000-8000', '8000-9000', '9000-10000','10000+']

data = df['注册资本_x'].apply(convert_to_rmb)
df = pd.DataFrame(data)
df['range'] = pd.cut(df['注册资本_x'], bins=bins, labels=lable)
dataCount = df['range'].value_counts().sort_index()
nullCount = df['range'].isnull().sum()
dataCount['未提供'] = nullCount
AIper = (dataCount/dataCount.sum())*100
ax1 = AIper.plot(kind='bar')
plt.title('AIGC行业招聘公司的注册资本分布图(百分比)')
plt.xlabel('注册资本（万元人民币）')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()



dataIT = dt['注册资本_x'].apply(convert_to_rmb)
dt = pd.DataFrame(dataIT)
dt['range'] = pd.cut(dt['注册资本_x'], bins=bins, labels=lable)
dataCountIT = dt['range'].value_counts().sort_index()
nullCountIT = dt['range'].isnull().sum()
dataCountIT['未提供'] = nullCountIT
ITper = (dataCountIT/dataCountIT.sum())*100
ax2 = ITper.plot(kind='bar')
plt.title('IT行业招聘公司的注册资本分布图(百分比)')
plt.xlabel('注册资本（万元人民币）')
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
plt.title('AIGC与IT行业招聘公司的注册资本差异图(百分比）')
plt.xlabel('注册资本（万元人民币）')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.8
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()


'''
null_count = df['newData'].isnull().sum()
print(f'空值数据的个数：{null_count}')
max = df['newData'].max()
print(max)
min = df['newData'].min()
print(min)
'''