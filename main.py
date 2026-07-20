def add(x,y):
    return x + y 

def sub(x,y):
    return x - y

def mul(x,y):
    return x * y 

def div(x,y):
    if y == 0:
    	return "Error! division by zero"
    return x / y 

def calculator():
	print("---python calculator---")


	while True:
		print("select an Operation")
		print("1 Add")
		print("2 Sub")
		print("3 Mul")
		print("4 Div")
		print("5 Exit")

		choice = input("Enter choice (1-5):")

		if choice == '5':
			print("Exiting calculator")
			break 
			
		if choice in ('1','2' ,'3','4'):
			try:
				num1=float(input("enter first number"))
				num2=float(input("enter second number"))
			except ValueError:
				print("invalid number or input please enter numerical value")
				continue

			if choice == '1':
				print(f"result: {num1} + {num2} = {add(num1, num2)}")
			elif choice == '2':
				print(f"result: {num1} - {num2} = {sub(num1, num2)}")
			elif choice == '3':
				print(f"result: {num1} * {num2} = {mul(num1, num2)}")
			elif choice == '4':
				print(f"result: {num1} / {num2} = {div(num1, num2)}")
		else:
			print("invalid operation")

if __name__== "__main__":
	calculator()


