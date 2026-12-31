try:
    #open the CSV file
    with open("events.csv", "r", encoding="utf-8-sig") as file:

        #Skip the header
        next(file)

        #read each record
        for line in file:

            #remove newline and split into fields
            data = line.strip().split(",")

            #Display event details
            print("Event ID:", data[0])
            print("Event Name:",data[1])
            print("Category:", data[2])
            print("Date:", data[3])
            print("Time:", data[4])
            print("Location", data[5])
            print("Capacity:", data[6])
            print("Available Spaces:", data[7])
            print("Fee:", data[8])
            print("Organiser:", data[9])
            print("Description:",",".join(data[10:]).strip().strip('"'))

            print("-"*50)

except FileNotFoundError:
    print("Error: The file was not found.")

except PermissionError:
    print("Error: permission denied.")

except IndexError:
    print("Error: A record contains missing fields.")

except UnicodeDecodeError:
    print("Error: Unable to decode the file.")

except Exception as e:
    print("Unexpected error:", e)

finally:
    print("File processing completed.")
    
