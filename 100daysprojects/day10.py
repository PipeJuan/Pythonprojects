"""
def init():


    def format_name(f_name,l_name):
        f_name = f_name.lower().capitalize()
        l_name = l_name.lower().capitalize()
        
        return f"{f_name} {l_name}"




    f_name = input("What is your first name? \n")
    l_name = input("What is your last name? \n")

    names = format_name(f_name,l_name)
    print(names)

if __name__ == "__main__":
    init()

"""

#Calculator

"""Vamos a practicar la funciones con return
    haciendo una calculadora"""

# Recoleccion del primer numero 
# operador
# resultado 
# continuación de calculo con resultado anterior o nueva operación 


def init():

    def add(n1,n2):
        return n1 + n2 
    
    def subtract(n1,n2):
        return n1 - n2

    def multiply(n1,n2):
        return n1 * n2

    def divide(n1,n2):
        return n1 / n2

    
    exit = False
    n1 = None
    n2 = None

    while exit != True : 

        
        print("Welcome to your personal calculator")

        #recoleccion de primer numero

        if n1 is None:
            while True:
                try:
                    n1 = int(input("What is your first number: \n"))
            
                    if n1 > 0:
                        break
            
                    print("El valor debe ser mayor a 0")
            
                except ValueError:
                    print("You need to give a integer number")
        

        while True:
            operator = input("What operation do you want to perform? (+,-,*,/): \n")

            if operator in ["+","-","*","/"]:
                break

            print("You need to give a valid operator")


        while True:
            try:
                n2 = int(input("What is your second number: \n"))

                if n2 > 0:
                    break

                print("El valor debe ser mayor a 0")

            except ValueError:
                 print("You need to give a integer number")


        if operator == "+":
            result = add(n1,n2)
        elif operator == "-":
            result = subtract(n1,n2)
        elif operator == "*":
            result = multiply(n1,n2)
        elif operator == "/":
            result = divide(n1,n2)


        print(f"The result is: {result}.")

        continue_calculation = input("Do you want to continue calculating with the result? (y/n) or type 'exit' to exit the program: \n")

        if continue_calculation == 'n':
            break
        elif continue_calculation == 'y':
            n1 = result
        else:
            exit = True




if __name__ == "__main__":
    init()