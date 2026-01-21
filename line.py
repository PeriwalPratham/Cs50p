import sys

noline = 0
try:
    x = sys.argv[1]
except IndexError:
    print("Too few command-line arguments")
    sys.exit(1)
if len(sys.argv) == 2:
    if x[-3:] == ".py":
        try:
            with open(sys.argv[1] , "r",) as file:
                for line in file:
                    line = line.strip()
                    if line == "" or line.startswith("#"):
                        continue
                    noline += 1
                print(noline)
        except FileNotFoundError:
            print("File does not exist")
    elif x[-3:] != ".py":
        print("Not a Python file")
        sys.exit(1)
else:
    print("Too many command-line arguments")
    sys.exit(1)