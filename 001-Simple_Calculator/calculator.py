#A simple calculator

#Oprerand functions
def num_input():
    while True:
        try: 
            x = float(input("Enter 1st num: "))
            y = float(input("Enter 2nd num: "))
            return x, y
        except ValueError:
            print(f"invalid input.")

        
    
def menu_exit():
    return("Power off")
##Adition
def add(x,y):
    return x + y
##Subtraction
def subtract(x,y):
    return x -y
##Multiply
def multiply(x,y):
    return x * y

##Division
def divide(x,y):
        try: 
            result = (x / y)
            return (result)
        except ZeroDivisionError:
            return("zero cannot be used as a denominator")
            
        
##Exponent
def exponent(x,y):
    return x ** y

##Modulus
def modulus(x,y):
    try: 
        result = (x % y)
        return (result)
    except ZeroDivisionError:
        return("zero cannot be used as a denominator")
#Menu Interface
print("Treat as regular calculator enter first number then")
while True:
    try:
        menu = int(input("1. Addition\n"
                        "2. Subtraction\n"
                        "3. Multiplication\n"
                        "4. Division\n"
                        "5. Exponent\n"
                        "6. Modulus\n"
                        "0. Exit\n"
                        "select operation: "))

        if menu == 1:
            x,y = num_input()
            print(f"Result: {add(x,y)}")
            
        elif menu == 2:
            x,y = num_input()
            print(f"Result: {subtract(x,y)}")
        elif menu == 3:
            x,y = num_input()
            print(f"Result: {multiply(x,y)}")
        elif menu == 4:
            x,y = num_input()
            print(f"Result: {divide(x,y)}")
        elif menu == 5:
            x,y = num_input()
            print(f"Result: {exponent(x,y)}")
        elif menu == 6:
            x,y = num_input()
            print(f"Result: {modulus(x,y)}")
        elif menu == 0:
            print(menu_exit())
            break
        else:
            print("Selection Invalid!")
    except ValueError:
            print("invalid. Enter a valid number.")