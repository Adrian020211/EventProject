import csv

try:
    #open the CSV file
    with open("events.csv", "r", encoding="utf-8-sig", newline="")as file:

        #read CSV using DictReader
        reader = csv.DictReader(file)

        #read each record
        for row in reader:

            #convert dictionary values into a list
            data = list(row.values())

            #display event details
            print("Event ID:", data[0])
            print("Event Name:", data[1])
            print("Category:", data[2])
            print("Date:", data[3])
            print("Time:", data[4])
            print("Location:", data[5])
            print("Capacity:", data[6])
            print("Available Spaces:", data[7])
            print("Fee:", data[8])
            print("Organiser", data[9])
            print("Description", data[10])


            print("-" * 50)

except FileNotFoundError:
    print("Error: event.csv file not found.")

except Exception as e:
    print("Unexpected error", e)

finally:
    print("File Processing completed.")

    
