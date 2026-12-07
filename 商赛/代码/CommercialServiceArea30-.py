from wordcloud import WordCloud
import matplotlib.pyplot as plt
import pandas as pd

# 设置字体和图表样式
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 指定字体以显示中文
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
data = pd.read_excel('AIGC.xlsx', sheet_name='Sheet2')
# 确保'position'列是职位名称，'salary'列是薪资
text_data = data[['position', 'salary']].dropna().head(30)  # 假设'position'和'salary'是您的列名

# 创建词频字典
word_freq = {row['position']: row['salary'] for index, row in text_data.iterrows()}

# 字体路径
font_path = 'C:\\Windows\\Fonts\\simsun.ttc'

# 生成词云
wordcloud = WordCloud(font_path=font_path, width=800, height=400, background_color='white').generate_from_frequencies(word_freq)

# 展示词云
plt.figure(figsize=(10, 5))
#plt.title('AIGC技术在各个公司的商业化服务领域(按年薪排 前30个数据)', fontsize=20)
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.subplots_adjust(bottom=0.1)
plt.figtext(0.5, 0.01, '招聘AIGC岗位的公司所提供的服务(年薪top30)', ha='center', va='bottom', fontsize=12)
plt.savefig('招聘AIGC岗位的公司所提供的服务(年薪top30).png',dpi=300)
plt.show()


