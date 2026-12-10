#tuples features:
# tuples cannot be modified once created
# cannot add or sort values in tuples
# can accept duplicate values
# tuples using round brackets 


tuple1 = ('car', 'bike', 'truck','auto','ev','car','cycle')  # once tuple is created, it cannot be modified. 
print(tuple1)
print(tuple1.index('auto')) # provides the index of the tuple element
print(tuple1.count('car')) # Provides how duplicates of that value present in tuple.
print(len(tuple1)) # provides the length
print(tuple1[1:4]) # slicing
print(tuple1[-1]) 

#since tuple cannot be modified, we can convert the tuple into list and then update and convert back to tuple
motorlist = list(tuple1)
print(motorlist)
motorlist[1] = 'motorbike'
print(motorlist)
tuple2 = tuple(motorlist)
print(tuple2)

# This line will throw the error since tuple cannot be modified.
#tuple1[1] = 'moterbike'