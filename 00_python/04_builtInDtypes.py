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



# Dictionaries {} -mutable
# key:value pairs [keys are always unique]

dict = {
    "name" : "Vishal Mehra",
    "CGPA" : 7.2,
    "subjects" : ["math", "dsa"]
}

print(dict["subjects"])

# methods
# .keys() : return all keys
# .values() : return all values
#.items()  : return key value pairs
# .get(val) : return val according to key
# . update(new_item) : add new item to dict




# sets{} - a set can be mutable, but it stores elements only of immutable types(strings, tuples etc)
# collection of unique elements
# emptyset = {} - wrong and give data type output as dictionary
# emptyset = set() - right to create empty set, set() working as constructor function for set

# set methods
# .add(val)
# .remove(val)
# .clear() : empties the set
# .pop() : removes a random value
# .union(set2) : returns new union
# .intersections(set) : returns new intersection