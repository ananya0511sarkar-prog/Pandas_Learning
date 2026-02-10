import pandas as pd
df = pd.read_csv('data.csv')
print(df)#if you print the data frame, df directly the data will be in turncating form. 
#we'll see !st 5 and last 5 data by default. 
#to see all the data we can use to_string() method:
print(df.to_string())



#to print the json file:
#df1 = pd.read_json('data.json')
#print(df1.to_string())