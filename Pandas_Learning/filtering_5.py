import pandas as pd
#filtering data from data frame: Keeping the row/rows that 
# satisfy a condition and discarding the rest
df=pd.read_csv("data.csv")
print(df.head())

print("")

tall_pokemon=df[df["Height"]>=2.0]#it will return a data frame object
print(tall_pokemon.to_string())

print("")

heavy_weight=df[df["Weight"]>100]#it will return a data frame object
print(heavy_weight.to_string())

print("")

legendary_pokemon=df[df["Legendary"]==True]#it will return a data frame object
print(legendary_pokemon.to_string())
#we can also use :
#legendary_pokemon=df[df["Legendary"]==1]#it will return a data frame object
#print(legendary_pokemon.to_string())

#and and or operators:
water_pokemon=df[(df["Type1"]=="Water") | (df["Type2"]=="Water")]#it will return a data frame object
#here we won't use 'or' & 'and' operators like python rather | and & operators respectively
#like c language
print(water_pokemon.to_string())

fire_flying_pokemon=df[(df["Type1"]=="Fire") & (df["Type2"]=="Flying")]#it will return a data frame object
print(fire_flying_pokemon.to_string())