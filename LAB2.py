import pandas as pd
import numpy as np

data = pd.read_csv('employees_1.csv')

print("Original Data")
print(data[0:25])

# Removing missing values
data=data.dropna(axis=0)

# Removing duplicate rows
data.drop_duplicates(keep='first',inplace=True)

# Removing column Boonus %
del data['Bonus %']

# Correcting Inconsitencies among values
data['Team']=data['Team'].str.replace('Fin','Finance')
data['Team']=data['Team'].str.replace('Mkt','Marketing')
data['Team']=data['Team'].str.replace('Financeance','Finance')

print("Cleaned Data")
print(data[0:25])
data.to_csv('employees_cleaned.csv', index=False)
print("Successfully Cleaned...")
print("\nNutan Gyawali \n Symbol No: 28387")
