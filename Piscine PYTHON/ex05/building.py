import sys


def getInput():
    """Get user inputs."""
    print("please enter a string")
    try:
        line = input()
        return line
    except EOFError:
        return ""


def process_text(text):
    """Analyzes a string and prints counts of character types."""
    count_len = len(text)
    print(f"The text contains {count_len} characters:")
    upper_count = sum(1 for char in text if char.isupper())
    print(f"{upper_count} upper letters")
    lower_count = sum(1 for char in text if char.islower())
    print(f"{lower_count} lower letters")
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    punct_count = sum(1 for char in text if char in punctuation)
    print(f"{punct_count} punctuation marks")
    space_count = sum(1 for char in text if char.isspace())
    print(f"{space_count} spaces")
    digits_count = sum(1 for char in text if char.isdigit())
    print(f"{digits_count} digits")

# C'est une syntaxe spéciale et concise en Python.

# La fonction sum() est appelée. Elle crée son propre compteur interne et
# l'initialise à 0.
# sum() parcourt le générateur. Chaque fois qu'elle reçoit un 1, elle l'
# ajoute à son compteur interne.
# Une fois que le générateur a fini de parcourir toute la chaîne,
# la fonction sum() a terminé son calcul. Elle retourne la valeur finale de
# son compteur interne.
# C'est seulement à ce moment-là que le résultat retourné par sum() est
# assigné à la variable upper_count.

# Version simple a l'ancienne ;
# upper_count = 0
# for char in text:
#     if char.isupper():
#         upper_count += 1


def main():
    if len(sys.argv) > 2:
        print("AssertionError: more than one argument is provided")
        sys.exit(1)
    if len(sys.argv) != 2:
        print("What is the text to count?")
        user_line = getInput()
    else:
        user_line = sys.argv[1]
    process_text(user_line)


if __name__ == "__main__":
    main()

# res = 172 car faut passer en 1 seule ligne dans le shelle.
