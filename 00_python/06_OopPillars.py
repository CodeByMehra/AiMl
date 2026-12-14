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
        
        
acc1 = BankAccount("vishal", 17000)

