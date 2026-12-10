# Features of List:
# it uses squrare braces
# it can be fetched by index
# we can add new values and duplicate values
# we can delete values 
# list is more flexible collection

numlist = [1,2,6,4,7,8,12]

#sorted(collection) (built-in function): Takes any collection (set, list, tuple) and returns a brand-new sorted list without modifying the original.
print(sorted(numlist))  #to sort in ascending order
print(sorted(numlist, reverse=True))  #to sort in Descending order

print(numlist[5]) #get by index

fruits = ['orange','apple','banana','pineapple','avacado']
print(fruits[4])
print(fruits)
print(fruits[0])
print(fruits[-1]) # -ve index which prints the last item kn the list
fruits[2] = 'mango' # index 
print(fruits)
fruits.append('straberry') # to add new one
print(fruits)
print(len(fruits)) #to know the length of list
print(fruits[1:3]) # to print in range
fruits.remove('apple') # to remove based on name
print(fruits)
fruits.pop(3) # to remove based on index. remove accepts only the value and not index so we need to use pop method
print(fruits)
