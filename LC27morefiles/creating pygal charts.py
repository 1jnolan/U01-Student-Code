import csv #should be installed.
import pygal #might need to install.

chart = pygal.XY(stroke=False) #stroke refers to a line joining the dots on the scatter chart.
chart.title = "English Term 1 Results vs. Attendance"
chart.x_title = "Attendance (%)"
chart.y_title = "English Term 1 (%)"

#read from the csv - open the file, read from it.
with open("results.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file) #read in the csv and turn all the elements into a dictionary
    #a dictionary has keys and elements.
    
  #it reads the header row (the first row in the csv, and uses these headings as the key names.
    for row in reader:
        attendance = int(row["attendanceTerm1"])
        english = int(row["englishTerm1"])
        chart.add(row["name"], [(attendance, english)])

chart.render_to_file("attendance_vs_results.svg")
