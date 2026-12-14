# Four pillars pf Oops are
# Encapsulation : wrapping up of data and its related properties in single unit
# Abstraction : showing only the required details
# inheritance : taking properties from parent classes
# polymorphism : using same function or opeators in multiple ways

# Encapsulation 
    # public : can used outside and inside anywhere (default)
    # protected : can used in class and its suubclass
    # private : only in the class
    
class BankAccount:
    def __init__(self, name, balance):
        self.name = name,
        self._balance = balance # protected (use _ in start of name to make it protected)
                                # double underscore __ for private attribute
        
        
acc1 = BankAccount("vishal", 17000)

# now , in other languaes we cant use protected from outside
# but in python , it is just for convention and we can access it using underscore
print(acc1._balance)  # for protected only, private cannot be accessed like this

#print(acc1._BankAccount__balance)  # to access balance if it was private

# how To give access of private from oustside of class
# for this, we use special functions named getters and setters , means a function in the class to set or get value can used outside



# INHERITANCE
class Employee:
    startTime = "10AM"
    endTime = "6PM"
    
class Teacher(Employee):
    def __init__(self, subject):
        self.subject = subject
        
        
t1 = Teacher("Math")
print(t1.subject, t1.endTime)

#types
# single level inheritance - parent-child
# multilevel - parent - child - child of child
# multiple inheritance - class made from 2 or more classes


# Abstraction


# polymorphism
# here function overriding is used - redifining of same function in child class

