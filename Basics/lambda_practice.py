# lambda: anonymous, single-expression function -> lambda args: expression
# Rules: No 'def' name, no 'return' keyword, single expression only (no multi-line loops/statements)
# Primary use case: Inline key= functions inside sorted(), min(), max(), filter(), map()

# Drill 1: Inline status check
# Assign a lambda to check_status that takes 'code' and returns 'OK' if code == 200 else 'ERROR'.
# Test calls:
#   print(check_status(200))  # Expected: OK
#   print(check_status(500))  # Expected: ERROR

check_status = lambda status: 'OK'if status==200 else 'ERROR'
#print(check_status(200))
#print(check_status(500))


# Drill 2: Custom sorted() key
# Given: test_cases = [('login', 4), ('checkout', 1), ('search', 3), ('payment', 2)]
# Use sorted(test_cases, key=lambda ...) to sort by the priority number (index 1) from lowest to highest.
# Expected: [('checkout', 1), ('payment', 2), ('search', 3), ('login', 4)]


test_cases = [('login', 4), ('checkout', 1), ('search', 3), ('payment', 2)]
sorted_cases = sorted(test_cases, key=lambda item: item[1])  # this is sorted function
print(sorted_cases)





