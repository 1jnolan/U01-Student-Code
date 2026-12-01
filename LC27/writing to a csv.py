import csv

#create lists/data
name=["Mia", "Annie", "Kelly", "Steph", "Owen", "Pierce", "Fabien", "Viktoria", "Anne-Marie", "Clive", "Ralf", "Kevin", "Sandy", "Stewart", "Leanne", "Lucy"]
gender=["F", "F", "F", "F", "M", "M", "M", "F", "F", "M", "M", "M", "F", "M", "F", "F"]
userID=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,12,13,14,15]
englishTerm1=[60, 71, 32, 53, 74, 85, 96, 77, 38, 79, 55, 60,77,92,100,40]
attendanceTerm1=[80, 90, 50, 70, 70, 80, 100, 100,90, 75, 80, 80,90,95,100,85]

#Open a CSV file write each header
with open("results.csv", "w", newline="", encoding="utf-8") as file:
    writer=csv.writer(file)
    writer.writerow(["name", "userID", "gender", "englishTerm1", "attendanceTerm1"])
    
#next append the lists under each header.
    for i in range(len(name)):
        writer.writerow([
            name[i],
            userID[i],
            gender[i],
            englishTerm1[i],
            attendanceTerm1[i]
            ])

