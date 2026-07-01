import pandas as pd
from transform import df
report={
"TotalStudents":len(df),
"Passed":(df['Result']=='Pass').sum(),
"Failed":(df['Result']=='Fail').sum(),
"HighestMarks":df['Marks'].max(),
"LowestMarks":df['Marks'].min(),
"AverageMarks":df['Marks'].mean(),
"AverageAttendance":df['Attendance'].mean(),
"GradeDistribution":df['Grade'].value_counts().to_dict()
}
print("Final Report:\n",report)
pd.DataFrame([report]).to_csv("E:\\Student performance\\report.csv",index=False)
