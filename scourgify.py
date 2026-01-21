import sys
import csv

store = []

try:
    x = sys.argv[1]
    y = sys.argv[2]
except IndexError:
    print("Too few command-line arguments")
    sys.exit(1)
if len(sys.argv) == 3:
        try:
            with open(y,"w",newline='') as file:
                fieldnames = ["firstname","lastname","house"]   
                writer = csv.DictWriter(file,fieldnames=fieldnames)
                writer.writeheader()
            
                with open(x) as input:
                    reader = csv.DictReader(input)
                    for row in reader:
                        name = row["name"]
                        house = row["house"]
                        first,second = name.split(",")
                        writer.writerow({  
                            "firstname": first,
                            "lastname": second,
                            "house": house
                })
        except FileNotFoundError:
             print(f"Could not read {x}")
             sys.exit(1)
if len(sys.argv) > 3:
     print("Too many command-line arguments")
     sys.exit(1)


            

        