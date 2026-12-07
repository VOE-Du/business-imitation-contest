import pandas as pd

'''
df = pd.read_excel('companyData.xlsx')
df = df.drop_duplicates()
df.to_excel('companyDataNew.xlsx', index=False)
'''

'''
df1 = pd.read_excel('dataAIGCnew.xlsx')
df2 = pd.read_excel('companyDataNew.xlsx')
df3 = pd.read_excel('risk.xlsx')

dfAIGCCompany = pd.merge(df1, df2, on='companyName', how='left')
#dfAIGCCompany.to_excel('dataAIGCCompany.xlsx', index=False)
dfAIGCAll = pd.merge(dfAIGCCompany, df3, on='companyName', how='left')
dfAIGCAll.to_excel('dataAIGCAll.xlsx', index=False)
'''


df1 = pd.read_excel('dataITnew.xlsx')
df2 = pd.read_excel('companyDataNew.xlsx')
df3 = pd.read_excel('risk.xlsx')

dfITCompany = pd.merge(df1, df2, on='companyName', how='left')
dfITCompany.to_excel('dataITCompany.xlsx', index=False)
dfITAll = pd.merge(dfITCompany, df3, on='companyName', how='left')
dfITAll.to_excel('dataITAll.xlsx', index=False)
