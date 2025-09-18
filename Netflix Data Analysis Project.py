#!/usr/bin/env python
# coding: utf-8

# In[111]:


import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# In[112]:


df=pd.read_csv("mymoviedb.csv",lineterminator='\n')


# In[113]:


df.head()


# In[114]:


df.info()


# In[115]:


df['Genre'].head()


# In[118]:


df['Genre'].unique()


# In[119]:


df.duplicated().sum()


# In[120]:


df.describe()


# In[121]:


df['Release_Date']=pd.to_datetime(df['Release_Date'])


# In[122]:


print(df['Release_Date'].dtypes)


# In[123]:


df['Release_Date']=df['Release_Date'].dt.year


# In[124]:


df['Release_Date'].head()


# Dropping the columns

# In[126]:


cols = ['Overview', 'Original_Language', 'Poster_Url']
df.drop(cols, axis=1, inplace=True) 


# In[15]:


df.head()


# Categorizing the Vote_Average Column-popular,average,below average,not popular

# In[127]:


def categorize(df,col,labels):
    
    edges=[df[col].describe()['min'],
    df[col].describe()['25%'],
    df[col].describe()['50%'],
    df[col].describe()['75%'],
    df[col].describe()['max']]
    
    df[col]=pd.cut(df[col],edges,labels=labels,duplicates='drop')
    return df

labels=['not_popular','below_avg','avg','popular']
categorize(df,'Vote_Average',labels)


# In[128]:


print(df['Vote_Average'].unique())


# In[86]:


df['Vote_Average'].value_counts()


# In[129]:


df.dropna(inplace=True)


# In[130]:


df.isna().sum()


# In[131]:


df.drop(df[df['Genre']=='nan'].index,inplace=True)


# In[132]:


print(df['Genre'].unique())


# In[133]:


df.head()


# In[134]:


df['Genre']=df['Genre'].astype(str).str.split(",")
df=df.explode('Genre').reset_index(drop=True)


# In[135]:


df.head()


# casting column into category

# In[136]:


df['Genre']=df['Genre'].astype('category')


# In[137]:


df['Genre'].dtypes


# In[138]:


df.nunique()


# In[139]:


df.head()


# # Data Visualization

# # what is the most frequent genre of movies released on netflix?

# In[141]:


df['Genre'].describe()


# In[146]:


sns.catplot(y='Genre',data=df,kind='count',order=df['Genre'].value_counts().index,color='Blue')
plt.title('Genre column distribution')
plt.yticks(fontsize=8)
plt.show()


# #  What genres has highest votes ?

# In[147]:


df.info()


# In[152]:


df['Vote_Average'].value_counts()


# In[158]:


df.head()


# In[174]:


populardf1=df[df['Vote_Average']=='popular']
populardf1


# In[178]:


highestgenre=populardf1['Genre'].value_counts().head(10)


# In[186]:


sns.barplot(x=highestgenre.values,y=highestgenre.index)
plt.yticks(fontsize=9)
plt.show()


# # which movie got the highest popularity what its genre?

# In[165]:


df[df['Popularity']==df['Popularity'].max()]


# # which movie got the lowest popularity what its genre?

# In[166]:


df[df['Popularity']==df['Popularity'].min()]


# # which year has the most filmed movies?

# In[167]:


df.head()


# In[168]:


df[df['Release_Date']==df['Release_Date'].max()]


# In[171]:


sns.histplot(x='Release_Date',data=df,bins=20)


# # CONCLUSION-

# Q1: What is the most frequent genre in the dataset?
# Drama genre is the most frequent genre in our dataset and has appeared more than
# 14% of the times among 19 other genres.
# 
# Q2: What genres has highest votes ?
# we have 25.5% of our dataset with popular vote (6520 rows). Drama again gets the
# highest popularity among fans by being having more than 18.5% of movies popularities.
# 
# Q3: What movie got the highest popularity ? what's its genre ?
# Spider-Man: No Way Home has the highest popularity rate in our dataset and it has
# genres of Action , Adventure and Sience Fiction .
# 
# Q3: What movie got the lowest popularity ? what's its genre ?
# The united states, thread' has the highest lowest rate in our dataset
# and it has genres of music , drama , 'war', 'sci-fi' and history`.
# 
# Q4: Which year has the most filmmed movies?
# year 2020 has the highest filmming rate in our dataset.
# 

# In[ ]:




