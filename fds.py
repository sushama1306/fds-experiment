
# coding: utf-8

# # Array Reshaping

# In[1]:


a1=(2,-1,5,4)
import numpy as p
b=p.array(a1)
print(b)


# In[1]:


a1=(2,-1,5,4)
import numpy as p
b=p.array(a1)
print(b.reshape(3,2))


# In[3]:


a1=(2,-1,5,4)
import numpy as p
b=p.array(a1)
print(b.reshape(2,0))


# In[4]:


a1=(2,-1,5,4)
import numpy as p
b=p.array(a1)
print(b.reshape(-2,-1))


# In[5]:


a1=(2,-1,5,4)
import numpy as p
b=p.array(a1)
print(b.reshape(-2,1))


# In[6]:


a1=(2,-1,5,4)
import numpy as p
b=p.array(a1)
print(b.reshape(0,-2))


# # concatenate function() # join operation

# In[11]:


import numpy as np
a=np.array([5,2,4,9])
b=np.array([19,29,100,7])
c=np.concatenate((a,b))
print(c)


# In[13]:


import numpy as np
a=np.array([5,2,4,9])
b=np.array([19,29,100,7])
d=np.concatenate((a,b),axis=0)
print(d)


# In[15]:


e1=np.concatenate((a,b),axis=1)
print(e1)


# In[16]:


p=np.array([[1,2],[3,4],[5,6]])
q=np.array([[7,8],[9,10],[11,12]])
s=np.concatenate((p,q),axis=1)
print(s)


# In[19]:


t=np.array([[13,14],[15,16],[17,18]])
s1=np.concatenate((p,q,t),axis=1)
print(s1)


# In[18]:


a=np.array([1,2,3])
b=np.array([4,5,6,7])
c=np.concatenate((a,b))
print(c)


# In[20]:


t1=np.array([[19,20],[21,22]])
t2=np.concatenate((t,t1),axis=1)
print(t2)


# In[21]:


t1=np.array([[19,20],[21,22]])
t2=np.concatenate((t,t1),axis=0)
print(t2)


# In[22]:


import numpy as np
a=np.array([5,2,4,9])
b=np.array([19,29,100,7])
e1=np.stack((a,b),axis=1)
print(e1)


# # array_split()
# 

# In[1]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b1=np.array_split((a,0))
print(b1)


# In[1]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b2=np.array_split((a,-2))
print(b2)


# In[2]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b1=np.array_split(a)


# In[3]:


b2=np.array_split((a,0))
print(b2)


# In[4]:



b4=np.array_split((a,5))
print(b4)


# In[1]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b5=np.array_split((a,20))
print(b5)

