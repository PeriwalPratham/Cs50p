import sys
from tabulate import tabulate
import csv

try:
    x = sys.argv[1]
except IndexError:
    print("Too few command-line arguments")
    sys.exit(1)
if len(sys.argv) == 2:
    if x[-4:] == ".csv":
        try:
            with open(x,"r") as file:
                reader = csv.DictReader(file)
                header = reader.fieldnames
                data = list(reader)
            print(tabulate(data, headers="keys", tablefmt="grid"))
        except FileNotFoundError:
            print("File does not exist")
            sys.exit(1)
    elif x[-4:] != ".csv":
        print("Not a CSV file")
        sys.exit(1)
if len(sys.argv) > 2:
    print("Too many command-line arguments")