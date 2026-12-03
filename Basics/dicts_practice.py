cityDict = {'city':'bangalore', 'zipcode':560092, 'state':'Karnataka', 'zipcode':560091}
print(cityDict.items()) # it returns a live dict_items view object of (key, value) pairs
print(cityDict) # observe that the duplicate value for zipcode is ignored
print(list(cityDict)) # to convert dict to list
print(cityDict.keys()) #to print only keys
print(cityDict.values()) # to print only values
print(cityDict['city']) # to print specific values
cityDict.pop('zipcode') # to remove a single dict
print(cityDict)
# this is much safer to fetch the values from dict than print(cityDict['city']). The get method retruns None insted of throwing error if does not exists
print(cityDict.get('state')) 
cityDict['state'] = 'kerela' # changing the value to the dict
cityDict['country'] = 'india'  # adding new value to the dict
cityDict['zipcode']  = '560092'
print(cityDict)
cityDict.update({'state':'Karnataka'})
print(cityDict)
