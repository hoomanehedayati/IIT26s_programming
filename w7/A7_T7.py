
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def insert():
    filename = input("Insert config(filename): ")
    plugs = input("Insert plugs (y/n)?: ")

    rotor1 = ""
    rotor2 = ""
    rotor3 = ""
    reflector = ""

    filehandler = open(filename, "r")

    for line in filehandler:
        newline = line.strip().split(":")

        if newline[0] == "Rotor1":
            rotor1 = newline[1]
        elif newline[0] == "Rotor2":
            rotor2 = newline[1]
        elif newline[0] == "Rotor3":
            rotor3 = newline[1]
        elif newline[0] == "Reflector":
            reflector = newline[1]

    filehandler.close()

    if plugs == "n":
        print("No extra plugs inserted.")

    print("Enigma initialized.")

    return rotor1, rotor2, rotor3, reflector


def rotate(positions):
    positions[2] = (positions[2] + 1) % 26

    if positions[2] == 0:
        positions[1] = (positions[1] + 1) % 26

        if positions[1] == 0:
            positions[0] = (positions[0] + 1) % 26


def forward(char, rotors, positions):
    index = alphabet.index(char)

    for i in range(3):
        offset = (index + positions[i]) % 26
        newchar = rotors[i][offset]
        index = (alphabet.index(newchar) - positions[i]) % 26

    return alphabet[index]


def reflect(char, reflector):
    index = alphabet.index(char)
    return reflector[index]


def backward(char, rotors, positions):
    index = alphabet.index(char)

    for i in range(2, -1, -1):
        offset = (index + positions[i]) % 26
        newchar = alphabet.index(rotors[i][offset])
        index = (newchar - positions[i]) % 26

    return alphabet[index]


def rotor(char, rotors, reflector, positions):
    rotate(positions)

    char = forward(char, rotors, positions)
    char = reflect(char, reflector)
    char = backward(char, rotors, positions)

    return char


def userinsert(rotors, reflector):
    while True:
        newrow = ""
        positions = [0, 0, 0]

        word = input("\nInsert row (empty stops): ")

        if word == "":
            break

        for char in word:
            if char in alphabet:
                newchar = rotor(char, rotors, reflector, positions)
                newrow += newchar
                print(f'Character "{char}" illuminated as "{newchar}"')

            elif char in alphabet.lower():
                newchar = rotor(char.upper(), rotors, reflector, positions)
                newrow += newchar
                print(f'Character "{char}" illuminated as "{newchar}"')

            else:
                newrow += char
                print(f'Character "{char}" illuminated as "{char}"')

        print(f'Converted row - "{newrow}".')

    print("\nEnigma closing.")


def main():
    rotor1, rotor2, rotor3, reflector = insert()

    rotors = [rotor1, rotor2, rotor3]

    userinsert(rotors, reflector)


main()
