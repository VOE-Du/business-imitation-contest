import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

bins = [0, 1,100,200,300,400, 500, 1000, float('inf')]
labels = ['0', '1-100', '100-200','200-300','300-400','400-500','500-1000', '1000+']

nullCountAI = df['裁判文书'].isnull().sum()
df['裁判文书范围'] = pd.cut(df['裁判文书'].fillna(-1), bins=bins, labels=labels, right=False)
dataCountAI = df['裁判文书范围'].value_counts().sort_index()
dataCountAI['未提供'] = nullCountAI
dataCountAI.plot(kind='bar')
plt.title('AIGC行业招聘公司的裁判文书分布图')
plt.xlabel('裁判文书数量')
plt.ylabel('公司数量')
plt.xticks(rotation=0)
plt.show()


nullCount = dt['裁判文书'].isnull().sum()
dt['裁判文书范围'] = pd.cut(dt['裁判文书'].fillna(-1), bins=bins, labels=labels, right=False)
dataCountIT = dt['裁判文书范围'].value_counts().sort_index()
dataCountIT['未提供'] = nullCount
dataCountIT.plot(kind='bar')
plt.title('IT行业招聘公司的裁判文书分布图')
plt.xlabel('裁判文书数量')
plt.ylabel('公司数量')
plt.xticks(rotation=0)
plt.show()
