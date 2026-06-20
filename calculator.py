num1= float(input("enter any number:"))
num2= float(input("enter any number:"))
def add(num1,num2):
    return num1 + num2
def sub(num1,num2):
    return num1 - num2
def mul(num1,num2):
    return num1 * num2
def div(num1,num2):
    return num1 / num2
def main():
    choice = input("enter your choice 1/2/3/4/5:")
    if choice == "1":
        print(add(num1,num2))
    elif choice == "2":
        print(sub(num1,num2)) 
    elif choice == "3":
         print(mul(num1,num2))
    elif choice == "4":
         print(div(num1,num2))
    elif choice == "5":
         print("exit")
    else:
         print("invalid input")
         return main()

main()


