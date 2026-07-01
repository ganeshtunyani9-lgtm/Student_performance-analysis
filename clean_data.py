from load_data import df
df=df.drop_duplicates()
df=df.fillna(0)
df=df[df['Attendance']>=0]
df=df[df['Attendance']<=100]
df=df[df['StudyHours']>=0]
df=df[df['Marks']>=0]
print("Cleaned dataset saved as cleaned_data.csv")
df.to_csv("E:\\Student performance\\cleaned_data.csv",index=False)

