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

print(count_failures(test_results))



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