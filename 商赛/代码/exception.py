import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')


abnormalCountsAI = df['经营异常'].value_counts(dropna=False)
nullCount = df['经营异常'].isnull().sum()
abnormalCountsAI['未提供'] = nullCount

plt.figure(figsize=(8, 5))
abnormalCountsAI.plot(kind='bar')
plt.xlabel('经营异常状态')
plt.ylabel('数量')
plt.title('AIGC行业公司经营异常分布')
plt.xticks(ticks=[0, 1, 2,3], labels=['正常 (0)','未知 (NaN)', '异常 (1)','未提供'], rotation=0)
plt.show()



abnormalCountsIT = dt['经营异常'].value_counts(dropna=False)
nullCount = dt['经营异常'].isnull().sum()
abnormalCountsIT['未提供'] = nullCount

plt.figure(figsize=(8, 5))
abnormalCountsIT.plot(kind='bar')
plt.xlabel('经营异常状态')
plt.ylabel('数量')
plt.title('IT行业公司经营异常分布')
plt.xticks(ticks=[0, 1, 2,3], labels=['正常 (0)','未知 (NaN)', '异常 (1)','未提供'], rotation=0)
plt.show()