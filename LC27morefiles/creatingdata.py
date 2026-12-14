import csv
import random
#this is a sample of code, it should be modified to meet your needs. Remember the number of data points you need. This creates a file, you may need to open a file and append to one to add more data to it.
# Set up the number of results you want.
number_of_students = int(input("How many? "))

# Create the CSV file and store that in a variable for use.
filename = "LCprojectSample.csv"

# Open CSV & write using the newline feature
with open(filename, "w", newline="") as file:

    writer = csv.writer(file)
    # Write the column headings
    writer.writerow(["userID", "test score"])
    # use a for loop to make the student records
    for i in range(number_of_students):
        # Create user ID starting at 1000
        userID = "userNo" + str(1000 + i)
        
#creating a system to generate scores for a test making sure to have a certain number of results in each grade area 
        # Use random.randint to pick a random no.0-100 store it in a variable
        chance = random.randint(1, 100)
        #create from parameters to stop lots of people getting 100% or 0%
        if chance <= 10:
            # 10% chance <40
            score = random.randint(0, 39)

        elif chance <= 25:
            # 15% chance 40-59
            score = random.randint(40, 59)

        elif chance <= 90:
            # 65% chance 60-80
            score = random.randint(60, 80)

        else:
            # 10% chance >80
            score = random.randint(81, 100)

        # Write to CSV using write row
        writer.writerow([userID, score])

#testing that it worked:
print("CSV file created successfully!")
print("File name:", filename)
print("Number of records:", number_of_students)
