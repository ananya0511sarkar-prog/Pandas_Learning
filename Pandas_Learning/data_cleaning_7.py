import pandas as pd
#data cleaning: The process of identifying and correcting or removing errors, 
# inconsistencies, and inaccuracies in a dataset to improve its quality and reliability for 
# analysis. ~75% of data analysis time is spent on data cleaning.
df=pd.read_csv("data.csv")
print(df.to_string())

#1.drop irrelevent columns:
#df = df.drop(columns=["Legendary"])#it will return a data frame object
#print(df.to_string())

#for dropping multiple columns we can use:
#df = df.drop(columns=["No","Height"])#it will return a data frame object
#print(df.to_string())

#for dropping rows we can use drop() function with index label or position:
#df = df.drop(index=0)#it will return a data frame object
#print(df.to_string())

#2. handling missing values:

#to check for missing values we can use isnull() function:
print(df.isnull().sum())#it will return a series object with count of missing 
#values in each column

#df=df.dropna(subset=["Type2"])#dropna() function is used to drop rows with missing values 
#in the specified column(s)
#print(df.to_string())

#df=df.fillna({"Type2":"NONE"})#fillna() function is used to fill missing values with a 
#specified value or method. We use dictionary here to specify the column and the value to 
# fill the missing values in that column.
#print(df.to_string())

#3. fix inconsistent data:
df["Type1"]=df["Type1"].replace({"Fire":"F I R E"})
print(df.to_string())

df["Type1"]=df["Type1"].replace({"Fire":"F I R E",
                                 "Water":"W A T E R",
                                 "Grass":"G R A S S"
                                 })

df["Type2"]=df["Type2"].replace({"Fire":"F I R E",                                 
                                 "Water":"W A T E R",
                                 "Grass":"G R A S S"
                                 })
print(df.to_string())

#df["Type1","Type2"]=df["Type1","Type2"].replace({"Fire":"F I R E"})
# it's wrong because we can't specify multiple columns like this, we have to 
# specify them separately

#4. Standardize data:
df["Name"]=df["Name"].str.upper()#converts all characters in the Name column to uppercase
print(df.to_string())

#5. Fix or change the datatype of a column:
df["Legendary"]=df["Legendary"].astype(bool)#converts the boolean values in the Legendary 
#column to integers (True to 1 and False to 0)
print(df.to_string())

#6. Remove duplicates:
df1=pd.read_csv("data1.csv")
print(df1.to_string())

df1=df1.drop_duplicates()#drop_duplicates() function is used to remove duplicate rows from a 
#data frame
print(df1.to_string())