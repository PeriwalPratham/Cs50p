    import re
    import sys

    def main():
        try:
            print(convert(input("Hours: ")))
        except ValueError:
            sys.exit("ValueError")

    def convert(s):
        
        pattern = r"^([0-9]+)(?::([0-9]+))? (AM|PM) to ([0-9]+)(?::([0-9]+))? (AM|PM)$"
        
        match = re.search(pattern, s)
        
        if not match:
            raise ValueError("Invalid Format")
            
        
        hr1, min1, ampm1, hr2, min2, ampm2 = match.groups()
        
        if min1 is None: min1 = "00"
        if min2 is None: min2 = "00"

        
        time1 = convert_24(hr1, min1, ampm1)
        time2 = convert_24(hr2, min2, ampm2)
        
        return f"{time1} to {time2}"

    def convert_24(hour, minute, ampm):
        h = int(hour)
        m = int(minute)
        
        
        if m >= 60:
            raise ValueError("Invalid Minutes")
        
        if ampm == "PM" and h != 12:
            h += 12
        elif ampm == "AM" and h == 12:
            h = 0
            
        return f"{h:02}:{m:02}"

    if __name__ == "__main__":
        main()