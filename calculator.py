# Programme de calculatrice de base

# Demander à l'utilisateur de saisir le premier nombre
num1 = float(input("Entrez le premier nombre : "))

# Demander à l'utilisateur de saisir le deuxième nombre
num2 = float(input("Entrez le deuxième nombre : "))

# Demander à l'utilisateur de saisir l'opération
operation = input("Entrez l'opération (+, -, *, /) : ")

# Effectuer l'opération en fonction de l'entrée
if operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '/':
    if num2 == 0:
        print("Erreur : Division par zéro")
    else:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
else:
    print("Opération invalide")
