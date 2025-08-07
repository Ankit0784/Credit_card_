#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
df= pd.read_csv('credit_card_transactions.csv')


# In[2]:


df


# In[3]:


df.shape


# In[4]:


df.info()


# In[8]:


df.drop({'Unnamed: 0','category','last','street','state','lat','long','city_pop','unix_time','trans_num'},axis=1,inplace=True)
df.info()


# In[9]:


df.drop_duplicates(inplace=True)
df.info()


# In[10]:


df


# In[15]:


df.rename(columns={"cc_num":"credit_card_num","merchant":"merchant_name","amt":"amount","first":"Customer_Name","job":"occupation"},inplace=True)
df.info()


# In[16]:


df.rename(columns={"Name":"Customer_Name"},inplace=True)
df.info()


# In[19]:


df.to_csv('Credit_Card_Cleaned.csv',index=False)


# In[ ]:




