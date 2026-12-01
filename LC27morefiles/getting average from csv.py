import csv

#create an empty list
scores = []

#open the csv and read from it.
with open("results.csv", "r", encoding="utf-8", newline="") as file:
    #create a dictionary to keep all of the data
    reader = csv.DictReader(file)
    #identify the element you want to get the average of (englishTerm1) and
    #append each persons result into the list "scores"
    for row in reader:
        scores.append(int(row["englishTerm1"]))
        
#Next get the average of this list (the if statement here is just a fail-safe).
if scores:
    average = sum(scores) / len(scores)
    print("Average English Term 1 score:", round(average, 2))
else:
    print("No scores found.")
#this could in turn be written to a new csv, or it could be appended to a different list.
    
    
