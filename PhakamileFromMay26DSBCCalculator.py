print(" Hi, my name is Phakamile from May 2026 DSDC Cohort")
print(" Please try using my Calculator")
print(" Please note that my Calculator does addition, subtraction, \n division, multiplication, power of and percentage")
print("◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊◊")

while True:
#Function for Addition
    def add_numbers(x, y):
      return x + y

#Function for Subtraction
    def minus_numbers(x, y):
       return x - y

#Function for Multiply
    def times_numbers(x, y):
       return x * y

#Function for Divide (y must be greater 0)
    def divide_numbers(x, y):
       if y == 0:
           return "Error: Cannot divide by zero"
       return x / y

#Function for (^) to the power of
    def power_numbers(x, y):
        return x ** y

#Function for percentage
    def percent_numbers(x, y):
        return (x / y) * 100
    
# Accepting user input(If int used and or while loop is not, the program breaks)
    while True:
       try:
          num1 = float(input("Enter first number: "))
          num2 = float(input("Enter second number: "))
          break
       except ValueError:
        print("Invalid input! \nOops, Please enter whole numbers only")
        
# Calling of calculations
    sum = add_numbers(num1, num2)
    minus = minus_numbers(num1, num2)
    divide = divide_numbers(num1, num2)
    times = times_numbers(num1, num2)
    power = power_numbers(num1, num2)
    percent = percent_numbers(num1, num2)

# Printout of results
    print(f"\nSum: {sum} \nSubtract: {minus} \nDivision: {divide} \nProduct: {times} \nExponent: {power} \nPercent: {percent} % \n\nGreat!!!! \n Now")

    repeat = input("\nWould you like to do another calculation? (yes/no): ").lower()
    if repeat != "yes":
        print("\nThanks you for using the calculator. Goodbye and have a great day!!!")
        break