def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        return False
    else:
        for part in parts:
            if part.isdigit():
                if int(part) <= 255:
                    return True
                else:
                    return False





if __name__ == "__main__":
    main()
