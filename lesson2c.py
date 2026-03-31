#Dictionary uses key-value Approach
#it uses Curry barckets
#and it may consist of different data types
person={
    'firstname':'John',
    'lastname':'Doe',
    'age':25,
    'favourite_colour':['blue','green'],
    'salary':50000,
}
print(person)

#We access item in a dict using the key
print(person['firstname'])
print(person['age'])
print(person['salary'])

#update the dict
person['age']=34
print(person)

#salary
person['salary']=60000
print(person)

person["passport"]="A002345B"
print(person)

person["Height"]="6'5"
print(person)

#Delete an item in a dict
del person['lastname']
print(person)
