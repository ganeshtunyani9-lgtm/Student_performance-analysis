from clean_data import df
def grade(m):
    if m>=90:return 'A'
    elif m>=75:return 'B'
    elif m>=60:return 'C'
    elif m>=40:return 'D'
    else:return 'F'
df['Grade']=df['Marks'].apply(grade)
df['Result']=df['Marks'].apply(lambda x:'Pass' if x>=40 else 'Fail')
df['PerformanceScore']=df['Marks']*0.5+df['Attendance']*0.3+df['StudyHours']*0.2
print("New columns added: Grade, Result, PerformanceScore")
