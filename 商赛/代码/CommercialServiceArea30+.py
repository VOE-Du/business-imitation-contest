from wordcloud import WordCloud
import matplotlib.pyplot as plt
import pandas as pd
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 指定字体以显示中文
plt.rcParams['axes.unicode_minus'] = False
data = pd.read_excel('AIGC.xlsx', sheet_name='Sheet2')

text_data = data[['position', 'salary']].dropna().iloc[30:]  # 假设'position'和'salary'是您的列名
word_freq = {row['position']: row['salary'] for index, row in text_data.iterrows()}
font_path = 'C:\\Windows\\Fonts\\simsun.ttc'
wordcloud = WordCloud(font_path=font_path, width=800, height=400, background_color='white').generate_from_frequencies(word_freq)
plt.figure(figsize=(10, 5))
#plt.title('AIGC技术在各个公司的商业化服务领域(按年薪排 前30个数据之后的数据)', fontsize=20)
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.subplots_adjust(bottom=0.1)
plt.figtext(0.5, 0.01, '招聘AIGC岗位的公司所提供的服务(年薪top31之后)', ha='center', va='bottom', fontsize=12)
plt.savefig('招聘AIGC岗位的公司所提供的服务(年薪top31之后).png',dpi=300)
plt.show()










