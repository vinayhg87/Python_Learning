#Sets features:
# sets has flower braces
# it cannot have duplicate values
# we can add new values and remove old values
# it is randonly stored and no indexing (why? because, Python places elements for sets into memory slots based on their hash 
# value rather than insertion sequence). this is done to get quick look ups.


# sets are similar to dict by without key:value pair. its randomely stored and no idexing
set1 = {'belagavi','hubli','bangalore','mangalore','mysore','tumkur', 'bangalore'}
print(sorted(set1)) # sorting in ascending order
print(sorted(set1, reverse=True)) # sorting in decending order.
print(set1)  # duplicate values will be dropped
set1.add('udupi') #adding new value to the set
print(set1)
set1.remove('tumkur') #to remove the value
print(set1)
print(len(set1))

# to remove duplicates from list
num1 = [1,4,3,4,5,2,6,1,4,7] #this is a list
print(num1)
#convert to sets to remove duplicates
set2 = set(num1)
print(set2)
#convert to list again
num1 = list(set2)
print(num1)


