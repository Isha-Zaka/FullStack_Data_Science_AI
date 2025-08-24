
import pandas as pd

cardataset = {
  'cars': ["BMW", "Volvo", "Ford", "Honda" , "Civic" , "Corolla"],
  'passings': [3, 7, 2, 4,6,7]
}

pd.DataFrame(cardataset)


data = {
"Name": ["John", "James", "Angela" , "Jessica"],
"Age": [30, 25, 36, 38],
"City": ["Neywork", "Newjersy", "Chicago" , "Manchester"],
}

pd.Series(data)
# pd.series(data)



data = {
"Name": ["John", "James", "Angela" , "Jessica", "jeans", "donald", "trump" , "julia" , 'jackson' , 'aria' , 'nandu'],
"Age": [30, 25, 36, 38, 30, 25, 36, 38 , 45 ,67, 34],
"City": ["Neywork", "Newjersy", "Chicago" , "Manchester","Neywork", "Newjersy", "Chicago" , "Manchester","Newjersy","Manchester", "Chicago"],
}

pd.DataFrame(data)



df = pd.DataFrame(data)

df.to_csv('output.csv')



df.to_json('output.json')


df.to_excel('output.xlsx')


df1 = pd.read_csv('output.csv') # exact file name which you want to read
df1


df2 = pd.read_json('output.json') # exact file name which you want to read
df2


pd.read_excel('output.xlsx')



df1.head(3)
df1.head()
df2.tail(3)
df2.tail()
	Name	Age	City
7	julia	38	Manchester
8	jackson	45	Newjersy
9	aria	67	Manchester
10	nandu	34	Chicago



df.info()
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 11 entries, 0 to 10
Data columns (total 3 columns):
 #   Column  Non-Null Count  Dtype 
---  ------  --------------  ----- 
 0   Name    11 non-null     object
 1   Age     11 non-null     int64 
 2   City    11 non-null     object
dtypes: int64(1), object(2)
memory usage: 396.0+ bytes






data = {
"Name": ['Ram', 'Shyam', 'Ghanshyam', 'Dhanshyam', 'Aditi', 'Jagdish', 'Raj', 'Simran'],
"Age" : [28,34, 22, 30, 29, 40, 25, 321],
"Salary": [50000, 60000, 45000,52000, 49000, 70000, 48000, 58000],
"Performance Score": [85, 90, 78, 92, 88, 95, 80, 89]
}

dff = pd.DataFrame(data)
dff



dff = pd.DataFrame(data)
dff.describe()

