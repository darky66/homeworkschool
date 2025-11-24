import pandas as pd

df = pd.read_csv('titanic.csv')
pd.set_option('display.max_columns', None)
#print(df.info()) №1
#print(df.groupby('Pclass')['Survived'].mean()) №4
#print(df['Age'].median()) №5
'''df['FamilySize'] = df['Parch'] + df['SibSp'] + 1
print(df['FamilySize'][15:16]) №6'''
#print(df.groupby('Survived')['Age'].mean()) №7
'''print(len(df[(df['Sex'] == 'female') & (df['Survived'] == 1) & (df['Pclass'] == 1)]))
print(len(df[(df['Age'] < 18) & (df['Parch'] == 0)])) №8'''
