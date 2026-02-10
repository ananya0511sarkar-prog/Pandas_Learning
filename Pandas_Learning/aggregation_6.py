import pandas as pd
#aggregated functions: Reduces a set of values into a single summery value by performing a 
# specific operation on them. It is used to summerize and 
# analyze data often used with group by() function to perform aggregation on groups of data.
df=pd.read_csv("data.csv")
print(df.to_string())

#it can only be used for numerical data and it will ignore the non-numerical data by default
#for entire data frame:
print(df.sum(numeric_only=True)) #sum of all numerical columns
print(df.mean(numeric_only=True)) #mean of all numerical columns
print(df.median(numeric_only=True)) #median of all numerical columns
print(df.std(numeric_only=True)) #standard deviation of all numerical columns
print(df.var(numeric_only=True)) #variance of all numerical columns
print(df.min(numeric_only=True)) #minimum value of all numerical columns
print(df.max(numeric_only=True)) #maximum value of all numerical columns
print(df.count()) #count of non-null values in each column and count() doesn't 
#include null values in its count

#for a single column:
print(df["Height"].sum()) #sum of the "Height" column
print(df["Weight"].mean())#mean of the "Weight" column
print(df["Height"].median()) #median of the "Height" column
print(df["Weight"].count() )#count of non-null values in the "Weight" column

#groupby() function:
#it is used to group the data based on one or more columns and then perform
group = df.groupby("Type1")#grouping the data by "Type1" column
print(group["Height"].mean())#mean of all numerical columns for each group
print(group["Weight"].mean())