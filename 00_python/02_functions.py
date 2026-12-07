# functions are block of code or stament design to perform specific task

def greet():
    print(" hey dev")
    
# eg: wap to take three nums as input and return average of them

def average():
    a = input ("Enter value for first number: " )
    b = input ("Enter value for second number: " )
    c = input ("Enter value for third number: " )
    sum = int(a)+int(b)+int(c)
    average = sum/3
    print(f"average of numbers is {average}") 


average()

# lambda function ":  this is small anonymous function"
sum = lambda x : x+2
