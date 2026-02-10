import pandas as pd
#selecting data from data frame:
df=pd.read_csv("data.csv")

#to select a single column:
print(df["Name"].to_string())#it will return a series object

#to select multiple columns:
print(df[["Name","Height","Weight","Legendary"]].to_string())#it will return a data frame object

#to select a single row:
print(df.loc[0])#it will return a series object

#but locating by label is more common than locating by position, 
# so we can set the index label to the "Name" column:
df = df.set_index("Name")#or we can change the reading structure : 
#df=pd.read_csv("data.csv",index_col="Name") 
print(df.loc["Bulbasaur"])

#if we don't want to print all the columns, we can specify the columns we 
# want to print by using list of column names:
print(df.loc["Bulbasaur",["Height","Weight"]])

#start:end(n)
print(df.loc["Bulbasaur":"Charmander",["Height","Weight"]])#it will return a data frame object

#selecting row using iloc:
print(df.iloc[0])#it will return a series object
print(df.iloc[0:11:2])#it will return a data frame object
#to select specific rows and columns using iloc:
print(df.iloc[0:11:2,0:3])#it will return a data frame object

#Ecercise: search a pokemon :

pokemon=input("Enter the name of the pokemon you want to search: ")#use the 1st letter as capital letter
try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")