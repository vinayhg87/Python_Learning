#Drill 4: Variable Scope
env = 'staging'
def check_env(override=None):
    if override is not None:
        return override
    return env
#print(check_env())
#print(check_env('PROD')) 
#print(env)


# Drill 5: Mutable Default Argument Trap (Shopping Cart)
# Write a function add_to_cart(item, cart=None):
# - If no cart is passed (cart is None), create a brand-new empty list []
# - Append the item to the cart and return the cart
# Test calls:
#   print(add_to_cart("Apple"))             # Expected: ['Apple']
#   print(add_to_cart("Banana"))            # Expected: ['Banana']
#   my_cart = ["Milk"]
#   print(add_to_cart("Bread", my_cart))    # Expected: ['Milk', 'Bread']

def add_to_cart(item, cart=None):
    if cart is None:
        cart = []        # Grab a brand-new empty basket
    cart.append(item)
    return cart

print(add_to_cart("Apple"))   # ['Apple']
print(add_to_cart("Banana"))  # ['Banana']  <-- Clean new basket!

#It checks whether no list was passed (cart is None)—not whether the list is empty (len(cart) == 0).
#If a caller deliberately passes their own existing list (even an empty one like my_cart = []), cart is not None, so it adds directly to my_cart across as many calls as you make.
#If the caller omits the second argument (add_to_cart("Apple")), cart defaults to None, so it creates a brand-new list for that call.



#drill 3:
def count_failures(results_dict):
    fail_count=0
    for test_name, status in results_dict.items():
        if status == 'FAIL':
            fail_count = fail_count+1
    return fail_count

test_results = {
    'login': 'PASS',
    'logout': 'PASS',
    'signup': 'FAIL',
    'search': 'PASS',
    'add_to_cart': 'PASS',
    'checkout': 'FAIL',
    'payment': 'FAIL',
    'order_history': 'PASS',
    'profile_update': 'FAIL',
    'password_reset': 'PASS',
}

#print(count_failures(test_results))



#drill 2:
def launch_browser(browser='chrome'): #if no paramater is passed, the default chrom browser is launched.
    return browser

#print(launch_browser('firefox'))
#print(launch_browser())
#print(launch_browser('safari'))


#drill 1
def is_status_code(status):
    result = None
    if status >=400 and status <=499:
        print(status,' is a client error')
        result = 'client error'
    elif status >=500 and status <=599:
        print(status,' is a server error')
        result = 'server error'
    elif status >=200 and status <=299:
        print(status,' is a success code')
        result = 'success code'
    else:
        result = 'invalid status code'
        print(status,' invalid status code')
    return result

#print(is_status_code(403))