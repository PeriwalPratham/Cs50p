import datetime
import sys
from num2words import num2words

def main():
    try:
        x = input("Date of Birth (YYYY-MM-DD): ")
        time_1 = work(x)
        print(time_1)
    except ValueError:
        sys.exit("Invalid date format. Please use YYYY-MM-DD")

def work(x):
    user_date = datetime.datetime.strptime(x, "%Y-%m-%d").date()
    
    
    target_date = datetime.date(2000, 1, 1)
    
    delta = target_date - user_date
    
    
    seconds = int(delta.total_seconds())
    minutes = int(seconds / 60)
    
    
    x = num2words(minutes)
    
    return f"{x} minutes"

if __name__ == "__main__":
    main()