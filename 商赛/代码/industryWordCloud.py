import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

textAIGC = ' '.join(df['brandIndustry'].dropna()).replace('，', ' ').replace('/', ' ')
textIT = ' '.join(dt['brandindustry'].dropna()).replace('，', ' ').replace('/', ' ')

font_path = 'C:\\Windows\\Fonts\\simsun.ttc'

wordcloudAIGC = WordCloud(font_path=font_path, width=800, height=400, background_color='white').generate(textAIGC)
wordcloudIT = WordCloud(font_path=font_path, width=800, height=400, background_color='white').generate(textIT)


plt.figure(figsize=(10, 5))
#plt.title('AIGC行业招聘公司所属领域', fontsize=20)
plt.imshow(wordcloudAIGC, interpolation='bilinear')
plt.axis('off')
plt.subplots_adjust(bottom=0.1)
plt.figtext(0.5, 0.01, '图31. 招聘AIGC岗位的公司所属领域词云图', ha='center', va='bottom', fontsize=12)
plt.savefig('图31. 招聘AIGC岗位的公司所属领域词云图.png',dpi=300)
plt.show()



plt.figure(figsize=(10, 5))
#plt.title('IT行业招聘公司所属领域', fontsize=20)
plt.imshow(wordcloudIT, interpolation='bilinear')
plt.axis('off')
plt.subplots_adjust(bottom=0.1)
plt.figtext(0.5, 0.01, '图32. 招聘IT岗位的公司所属领域词云图', ha='center', va='bottom', fontsize=12)
plt.savefig('图32. 招聘IT岗位的公司所属领域词云图.png',dpi=300)
plt.show()

