import pandas as pd
#data_frames:A tabular data structure that contains rows and 
# columns. It is a 2-dimensional labeled data structure with 
# columns of potentially different types. It is similar to a 
# spreadsheet or SQL table, or a dict of Series objects. 
# It is generally the most commonly used pandas object.

#let's star with dictionary + list to create data frame:
data={"Name":["Spongebob","Patrick","Squidward"],"Age":[30,32,40]}
df=pd.DataFrame(data)
print(df)

#to add the index label:
df=pd.DataFrame(data,index=['Employee 1','Employee 2','Employee 3'])
print(df)

#loc property = location based indexing or location by label:
print(df.loc['Employee 1'])#accessing row using index label

#iloc property = integer location based indexing:
print(df.iloc[0])#accessing row using index position

#adding a new column to the data frame:

df["Job"]=["Fry Cook","Starfish","Cashier"]
print(df)

#adding a new row: create a new row then concat it
# with the existing data frame:
data1={"Name":"Sandy","Age":35,"Job":"Scientist"}
new_row=pd.DataFrame(data1,index=['Employee 4'])
df1=pd.concat([df,new_row])
print(df1)

data2={"Name":["Nobita","Shizuka","Doraemon"],"Age":[10,12,15],"Job":["Student","Student","Robot"]}
new_row1=pd.DataFrame(data2,index=['Employee 5','Employee 6','Employee 7'])
df2=pd.concat([df1,new_row1])
print(df2)