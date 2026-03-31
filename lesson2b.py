#Tuple
#We satrt counting index from zero we brackets for a tuple
counties=('Embu','Kajiado','Nairobi','Nakuru','Bomet','Mombasa')

print(counties)

#Accessing items in a tuple by index
print(counties[2])

#slicing
print(counties[2:5])

#print index 3 and above
print(counties[3:])

#Print index 4 and below
print(counties[:5])

#Tuples are immutable, hence cannot be updated
counties.remove("Kisumu")