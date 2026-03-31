#list
#NB we count list items from zero, List uses[]
#Separate items in a list using comas,
items=['Honda', 'Nissas', 'Surf', 'Mazda','Volkswagon']

#print list
print(items)

#we access items in a list using index
print(items[1])

#primt mazda
print(items[3])

#print Surf
print(items[2])

#slicing
#print from index 1 to 5, There is a minus one 
print(items[1:6])
print(items[1:5])
print(items[0:6])


#print from index 3 and above
print(items[3:1])

#print up to index 4 and below
print(items[:5])

#List is mutable, can be updated to add an item using append
items.append("BMW")
print(items)

#we can insert an item in a given position
items.insert(2, "Toyota")
print(items)


#Removing an item in the list
items.remove("Toyota")
print(items)

#Reverse