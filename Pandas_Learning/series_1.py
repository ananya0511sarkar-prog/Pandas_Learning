import pandas as pd
#Series is a one-dimensional labeled array capable of 
# holding any data type (integers, strings, floating point 
# numbers, Python objects, etc.). The axis labels are 
# collectively referred to as the index. Pandas Series is 
# built on top of NumPy arrays and provides additional 
# functionality and flexibility.

#we can assume it as a single column in a spreadsheet or hallway 
#of the apartment building where each door has a label (index) 
# and a value (data).

#creating Series using Python List:
data=[100,102,104,200,202]
series=pd.Series(data)
print(series)#int data type

data1=[100.1,102.2,104.4,200.3,202.2]
series1=pd.Series(data1)
print(series1)#float data type

data2=['Python','Java','C++','JavaScript','Ruby']
series2=pd.Series(data2)
print(series2)#object data type

data3=[True, False, True, False, True]
series3=pd.Series(data3)
print(series3)#bool data type

#set index for series
data=[100,102,104,200,202]
series=pd.Series(data,index=['a','b','c','d','e'])
#index no. should match with data no.
print(series)

#loc property = location based indexing or location by label
print(series.loc['a'])#accessing value using index label
print(series.loc['c'])#accessing value using index label

#iloc property = integer location based indexing
print(series.iloc[0])#accessing value using index position
print(series2.iloc[2])#accessing value using index position

#upade a value:
series.loc['a'] = 300
print(series)

series.loc['b'] += 4
print(series)

#printing series with condition or filtering out values:
print(series[series>150])#accessing value using condition


#Rather than Python List we can use Dictionary to create Series:
#Adictionary is made of Key-Value pairs.
calories={"Day 1":1750,"Day 2":2100,"Day 3":1900}
series4=pd.Series(calories)
print(series4)

#loc property:
print(series4.loc['Day 1'])#accessing value using index label

#iloc property:
print(series4.iloc[0])#accessing value using index position

#update a value:
series4.loc['Day 2']=2200
print(series4)

series4.loc['Day 3'] += 150
print(series4)

#printing series with condition or filtering out values:
print(series4[series4>2000])#accessing value using condition


