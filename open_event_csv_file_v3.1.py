import csv

#input and output files
input_file = "events.csv"
output_file = "event_details.txt"

#Store event records
events = []

try:
    #read events from csv file
    with open(input_file, mode="r", newline="", encoding="utf-8-sig")as file:
        reader = csv.DictReader(file)

        #Read each event as a dictionary
        for row in reader:
            events.append(row)

    print("Events loaded succcessfully!\n")

    #Display event details
    for row in events:
        #convert dictionary values into a list
        data = list(row.values())

        print("Event ID:", data[0])
        print("Event Name:", data[1])
        print("Category:", data[2])
        print("Date:", data[3])
        print("Time:", data[4])
        print("Location:", data[5])
        print("Capacity:", data[6])
        print("Available space:", data[7])
        print("Fee:", data[8])
        print("Organiser:", data[9])
        print("Description:", data[10])

        print("-" * 50)


except FileNotFoundError:
    print("Error: events.csv file was not found.")


except (csv.Error, OSError) as error:
    print(f"File reading error: {error}")
