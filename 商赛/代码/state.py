import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
#导入数据
df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

#aigc
CountsAIGC = df['登记状态_x'].value_counts()
CountsAIGC.plot(kind='bar')
plt.title('AIGC行业部分公司状态统计图')
plt.xlabel('登记状态')
plt.ylabel('数量')
plt.xticks(rotation=0)
plt.show()

#it
dt.loc[dt['登记状态_x'].str.contains('注销', na=False), '登记状态_x'] = '注销'
CountsIT = dt['登记状态_x'].value_counts()
CountsIT.plot(kind='bar')
plt.title('IT行业部分公司状态统计图')
plt.xlabel('登记状态')
plt.ylabel('数量')
plt.xticks(rotation=0)
plt.show()
