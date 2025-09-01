import sys

print("Version de Python :", sys.version)
print("Plateforme :", sys.platform)

if len(sys.argv) != 2:
    print("No argument given :(")
    sys.exit(1)
try:
    number = int(sys.argv[1])
    if number % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")
except ValueError:
    print("AssertionError: argument is not an integer")
    sys.exit(1)

