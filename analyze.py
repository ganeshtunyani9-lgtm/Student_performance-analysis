from transform import df
top=df[df['Grade']=='A']
fail=df[df['Result']=='Fail']
low_att=df[df['Attendance']<75]
high_study=df[df['StudyHours']>8]
print("Top 5 students:\n",top.head())
print("Failed students:\n",fail.head())
print("Low attendance students:\n",low_att.head())
print("High study hour students:\n",high_study.head())
top.to_csv("E:\\Student performance\\toppers.csv",index=False)
fail.to_csv("E:\\Student performance\\failed_students.csv",index=False)
low_att.to_csv("E:\\Student performance\\low_attendance.csv",index=False)
high_study.to_csv("E:\\Student performance\\high_study.csv",index=False)

print("Average Marks:",df['Marks'].mean())
print("Highest Marks:",df['Marks'].max())
print("Lowest Marks:",df['Marks'].min())
print("Average Attendance:",df['Attendance'].mean())
print("Average Study Hours:",df['StudyHours'].mean())
print("Pass Percentage:",(df['Result']=='Pass').mean()*100)
print("Fail Percentage:",(df['Result']=='Fail').mean()*100)
print("Grade Distribution:\n",df['Grade'].value_counts())

print("Students sorted by Marks:\n",df.sort_values('Marks').head())
print("Students sorted by Attendance:\n",df.sort_values('Attendance').head())
print("Students sorted by StudyHours:\n",df.sort_values('StudyHours').head())

print("Average Marks by Grade:\n",df.groupby('Grade')['Marks'].mean())
print("Number of Students in each Grade:\n",df.groupby('Grade')['Grade'].count())
print("Average Attendance by Grade:\n",df.groupby('Grade')['Attendance'].mean())

print("Mean:",df['Marks'].mean())
print("Median:",df['Marks'].median())
print("Mode:\n",df['Marks'].mode())
print("Standard Deviation:",df['Marks'].std())
print("Variance:",df['Marks'].var())
print("Correlation Matrix:\n",df[['ID','StudyHours','Attendance','Marks','PerformanceScore']].corr())

