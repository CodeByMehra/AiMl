# there are 4 important built in data types 
# list , dictionaries, tuples and sets

#Lists (mutable-means we can change values at paticular index)
# can be used to store dataof different or same type
#slicing can also done on this same as strings
marks = [30,89,56,98,70,92]

#list methods [.append(val), .insert(idx,val), .sort() .reverse()]



# Tuples ()
# immutable sequence of values
tup = (1,2,3,4,5,6)
# we cant store single value directl in this
tuple=(1) # -  it will be considered as data type of stored variable
print(type(tuple))

# to store single vale use comma
tuple2= (1,)
print (type(tuple2))

#tuple methods
# - .index(val) : return first occurance idx of passed val
# -.count(val)  : count total occurances 



# Dictionaries {}
# key:value pairs [keys are always unique]

dict = {
    "name" : "Vishal Mehra",
    "CGPA" : 7.2,
    "subjects" : ["math", "dsa"]
}

print(dict["subjects"])