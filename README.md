Student Performance Analysis Tool
A simple Python tool that takes student data and turns it into useful reports - because staring at raw CSV files is nobody's idea of a good time.

What This Thing Does
You know how schools collect all this student data but never do anything useful with it? This script actually does something with it. It reads a student dataset, cleans up all the messy bits, adds some calculated fields like grades and performance scores, and spits out a bunch of CSV reports that you can actually use.

Here's what you get:

A clean dataset without all the duplicate entries and garbage values

A list of your top performers (to celebrate)

A list of students who need some extra help (to, well, help)

Students with attendance issues

Students who are grinding hard (high study hours)

A summary report that ties everything together

The Files
I tried to keep things organized so you're not digging through one massive script:

main.py - The menu system. Run this and pick what you want to do.

load_data.py - Loads the CSV and shows you what's in there

clean_data.py - Gets rid of duplicates and fixes invalid entries

transform.py - Adds the good stuff: Grade, Result, PerformanceScore

analyze.py - Crunches numbers and does statistics

report.py - Packages everything into a nice summary CSV

You'll also need:

data/student_dataset_v2.csv - Your source data (this is where the magic starts)

Getting Started
First, you'll need pandas. If you don't have it:

bash
pip install pandas
Then just fire it up:

bash
python main.py
Using It
When you run the program, you'll see a menu like this:

text
1. Load Data
2. Clean Data
3. Transform Data
4. Analyze Data
5. Generate Report
6. Exit
Here's how it works - just go in order. Option 1, then 2, then 3, etc. Don't skip steps or try to generate a report before loading data, or you'll get errors (and nobody likes errors).

What You Get
The scripts create these CSV files in your project folder:

cleaned_data.csv - Your data, now actually usable

toppers.csv - Students who are killing it

failed_students.csv - Students who need intervention

low_attendance.csv - Students who need to show up more

high_study.csv - Students who are putting in the hours

report.csv - The full summary, all in one place

A Quick Note About Paths
I used absolute Windows paths in the scripts because that's what I was working with. If you're on a Mac, Linux, or just using a different folder structure, you'll need to update the file paths in each script. It's annoying, I know, but it takes like two minutes.

Running Through It
Here's the standard workflow:

Open your terminal and navigate to the project folder

Type python main.py and hit enter

Pick option 1 to load your data

Pick option 2 to clean it up

Pick option 3 to add the calculated fields

Pick option 4 to run the analysis

Pick option 5 to generate your report

Boom. Done.

One More Thing
This assumes your CSV has the standard student data columns (grades, attendance, study hours, etc.). If your file has different column names, you might need to tweak things. But for the dataset this was built with, it works like a charm.