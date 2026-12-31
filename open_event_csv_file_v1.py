#open the CSV file
with open("events.csv", "r", encoding = "utf-8-sig") as file:

    # Skip the header
    next(file)

    #Read each record
    for line in file:
        data = line.strip().split(",")
    
        print("Event ID:", data[0])
        print("Event Name:", data[1])
        print("Category:", data[2])
        print("Date:", data[3])
        print("Time:", data[4])
        print("Location:", data[5])
        print("capacity:", data[6])
        print("available space:", data[7])
        print("fee", data [8])
        print("organiser", data[9])
        print("Description", data[10])
        print("--------------------------")


