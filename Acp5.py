print("ASCII value checker")
print("=" * 40)
char = input("Enter any character: ")
if type(char) is str and len(char)==1:
    ascii_value = ord(char)
    print(f"/ncharacter:'{char}")
    print(f"ASCII Value:{ascii_value}")
    print("/nCharacter Type:" , end="")
    if ascii_value >= 65 and ascii_value <= 90:
        print("Uppercase leter")
    elif ascii_value >= 97 and ascii_value <= 122:
        print("Lowercase letter")
    elif ascii_value >= 47 and ascii_value <=57:
        print("Digit")
    elif ascii_value == 32:
        print("Space")
    else:
        print("Special character")
else:
    print("/nError: Please enter exactly ONE character!")