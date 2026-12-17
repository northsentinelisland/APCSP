def caesar_encrypt(phrase, shift):
    shift = shift % 26
    result = ""

    for char in phrase:
        if "a" <= char <= "z":
            number = ord(char) + shift
            if number > ord("z"):
                number = number - 26
            char = chr(number)
        elif "A" <= char <= "Z":
            number = ord(char) + shift
            if number > ord("Z"):
                number = number - 26
            char = chr(number)
        result = result + char

    return result


def caesar_decrypt(phrase, shift):
    shift = shift % 26
    result = ""

    for char in phrase:
        if "a" <= char <= "z":
            number = ord(char) - shift
            if number < ord("a"):
                number = number + 26
            char = chr(number)
        elif "A" <= char <= "Z":
            number = ord(char) - shift
            if number < ord("A"):
                number = number + 26
            char = chr(number)
        result = result + char

    return result


def atbash(phrase):
    list1 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    list2 = "zyxwvutsrqponmlkjihgfedcbaZYXWVUTSRQPONMLKJIHGFEDCBA"
    result = ""

    for char in phrase:
        if char in list1:
            index = list1.index(char)
            result = result + list2[index]
        else:
            result = result + char

    return result


def alexEncrypt(phrase):
    key = 7
    numbers = []

    for char in phrase:
        number = ord(char)
        numbers.append(str(number + key))
        key = key + (number % 10) + 1

    return " ".join(numbers)


def alexDecrypt(phrase):
    key = 7
    result = ""

    for block in phrase.split():
        try:
            number = int(block) - key
            result = result + chr(number)
        except (ValueError, OverflowError):
            return "Enter the numbers from Alex encrypt."

        key = key + (number % 10) + 1

    return result


while True:
    print("""
1. Caesar encrypt
2. Caesar decrypt
3. Atbash encrypt
4. Atbash decrypt
5. Alex encrypt
6. Alex decrypt
""")

    choice = input("Choose a number or type end: ").strip().lower()

    if choice == "end":
        break

    if choice in ("1", "2"):
        phrase = input("Enter a phrase: ")

        try:
            shift = int(input("Enter a shift: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if choice == "1":
            print(caesar_encrypt(phrase, shift))
        else:
            print(caesar_decrypt(phrase, shift))

    elif choice in ("3", "4"):
        phrase = input("Enter a phrase: ")
        print(atbash(phrase))

    elif choice == "5":
        phrase = input("Enter a phrase: ")
        print(alexEncrypt(phrase))

    elif choice == "6":
        phrase = input("Enter the encrypted numbers: ")
        print(alexDecrypt(phrase))

    else:
        print("Please choose a number from 1 to 6 or type end.")
