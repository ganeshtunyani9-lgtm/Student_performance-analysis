import pandas as pd
df=pd.read_csv("E:\\Student performance\\data\\student_dataset_v2.csv")
print("First 5 records:\n",df.head())
print("Last 5 records:\n",df.tail())
print("Dataset shape:",df.shape)
print("Column names:",df.columns)
print("Data types:\n",df.dtypes)
