import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')
dataAIGC = df['welfareList'].dropna()
dataIT = dt['welfarelist'].dropna()

all_benefits_aigc = [benefit for sublist in dataAIGC.str.split(',') for benefit in sublist]
all_benefits_it = [benefit for sublist in dataIT.str.split(',') for benefit in sublist]
benefit_counts_aigc = Counter(all_benefits_aigc)
benefit_counts_it = Counter(all_benefits_it)
results_aigc = pd.DataFrame(benefit_counts_aigc.items(), columns=['福利', 'dataAIGC数量'])
results_it = pd.DataFrame(benefit_counts_it.items(), columns=['福利', 'dataIT数量'])
results = pd.merge(results_aigc, results_it, on='福利', how='outer').fillna(0)

results.to_excel('allWelfareCounts.xlsx', index=False)


'''
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_csv('dataAIGC.csv', encoding='GBK')
dataAIGC = df['welfareList']
dt = pd.read_csv("dataIT.csv")
dataIT = dt['welfareList']


# 定义计算次数的函数
def count_occurrences(data, keywords):
    counts = {}
    for keyword in keywords:
        counts[keyword] = data['welfareList'].str.contains(keyword).sum()
    return counts

# 计算次数
keywords = ['年终奖', '体检','五险一金','节日福利','包吃','餐补','绩效奖金','加班补助','交通补助','零食下午茶','保险','补贴','股票期权','员工旅游','全勤奖','带薪年假']
aigc_counts = count_occurrences(df, keywords)
it_counts = count_occurrences(dt, keywords)
print(aigc_counts)
print(it_counts)
# 将缺失值替换为"保密"
df_filled = dataAIGC.fillna('未显示')
dt_filled = dataIT.fillna('未显示')

# 计算"保密"的数量
aigc_secret_count = (df_filled == '未显示').sum().sum()
it_secret_count = (dt_filled == '未显示').sum().sum()

# 创建一个新的DataFrame来存储结果
results = pd.DataFrame({
    '福利': keywords + ['未显示'],
    'dataAIGC数量': list(aigc_counts.values()) + [aigc_secret_count],
    'dataIT数量': list(it_counts.values()) + [it_secret_count]
})

# 导出到Excel文件
results.to_excel('welfare_counts.xlsx', index=False)
'''
'''
# 计算差值
diff_counts = {k: it_counts[k]-aigc_counts[k] for k in keywords}
print(diff_counts)
# 绘制条形图
plt.bar(diff_counts.keys(), diff_counts.values(), color=['red' if v > 0 else 'green' for v in diff_counts.values()])
plt.xlabel('福利')
plt.ylabel('差异')
plt.title('AIGC与IT行业福利差异')
plt.show()
'''