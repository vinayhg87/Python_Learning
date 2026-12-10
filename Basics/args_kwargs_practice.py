#drill 4: advanced functions and paramaters
# *args: accepts n positional arguments and packs them into a tuple
#*iterable (at call site): unpacks a list/tuple into n individual positional arguments -> func(*my_list)

# **kwargs: accepts n key=value keyword arguments (not a raw dict {}) and packs them into a dict
# **dict (at call site): unpacks a dictionary into n individual key=value keyword arguments -> func(**my_dict)


# Problem 1: filter_passing_scores
# Signature: def filter_passing_scores(min_score, *scores):
# Requirement: Accept a required min_score threshold followed by any number of test scores (*scores).
#              Return a new list containing only the scores >= min_score (preserving original order).
# Test calls:
#   print(filter_passing_scores(80, 72, 85, 90, 64, 80))  # Expected: [85, 90, 80]
#   print(filter_passing_scores(95, 70, 88))              # Expected: []
def filter_passing_scores(min_score, *scores):
    print('min_score is ',min_score)
    passed = []
    for score in scores:  #here scores in tuple.
        #print(score)
        if score >= min_score:
            #print('your score is ',score,'! test passed')
            passed.append(score)
        else:
            print('your score is ',score,'! test failed')
    return passed


#print(filter_passing_scores(80, 72, 85, 90, 64, 80))
#print(filter_passing_scores(95, 70, 88))


# Problem 2: build_url
# Signature: def build_url(base_url, *path_segments):
# Requirement: Accept a base_url followed by any number of path segments (*path_segments).
#              Strip any extra leading or trailing '/' characters from each piece, and join them
#              cleanly with a single '/' so there are no double slashes ('//') between segments.
# Test calls:
#   print(build_url('https://api.example.com', 'v1', 'orders', '42'))   # Expected: https://api.example.com/v1/orders/42
#   print(build_url('https://api.example.com/', '/v2/', 'users'))        # Expected: https://api.example.com/v2/users

def build_url(base_url, *path_segments):
    clean_base = base_url.strip('/')
    segments = []
    for path in path_segments:
        stripped_path = path.strip('/')
        segments.append(stripped_path)
    #print(segments)
    if segments:
        final_url = clean_base+'/'+ '/'.join(segments)
    else:
        final_url = clean_base+'/'
    return final_url



#print(build_url('https://api.example.com/', '/v2/', 'users'))   
#print(build_url('https://api.example.com', 'v1', 'orders', '42')) 
#print(build_url('https://api.example.com')) 


# Problem 3: count_passed_tests
# Signature: def count_passed_tests(**test_results):
# Requirement: Accept any number of keyword arguments where each key is a test name
#              and each value is True (passed) or False (failed).
#              Loop through test_results and return the total count of passed (True) tests.
# Test calls:
#   print(count_passed_tests(login=True, checkout=False, payment=True, logout=True))  # Expected: 3
#   print(count_passed_tests(search=False, profile=False))                            # Expected: 0

def count_pass_testcases(**test_results):  # **parm can accept only key value pairs and then converted to dict
    #print(test_results)
    passed_tests = 0
    for testcase, status in test_results.items():
        if status:
            passed_tests += 1

    return passed_tests        

#print(count_pass_testcases(search=False, profile=False))
#print(count_pass_testcases(login=True, checkout=False, payment=True, logout=True))

test_results = {
    'search': True,
    'signup': False,
    'add_to_cart': True,
    'wishlist': False,
    'profile_update': True,
    'password_reset': False,
    'order_history': True,
    'coupon_apply': False,
    'address_change': True,
    'notifications': True,
}
#print(count_pass_testcases(**test_results))

# Problem 4: check_thresholds
# Signature: def check_thresholds(max_limit, **metrics):
# Requirement: Accept a required max_limit number followed by any number of metric=value pairs (**metrics).
#              Loop through metrics and print "<metric> exceeded limit" for any metric whose value > max_limit.
#              Return a list of the metric names (keys) that exceeded max_limit.
# Test calls:
#   print(check_thresholds(200, cpu=150, memory=240, disk=180, network=310))  # Expected: ['memory', 'network']
#   print(check_thresholds(500, cpu=120, memory=200))                         # Expected: []

def check_thresholds(max_limit, **metrics):
    #print('the max threshold is ',max_limit)
    max_metric_list = []
    for metric, threshold in metrics.items():
        #print(metric,threshold)
        if threshold>max_limit:
            #print(metric,'with value',threshold,'exceeded the limit')
            max_metric_list.append(metric)
    return max_metric_list
        


print(check_thresholds(500, cpu=120, memory=200)) 
print(check_thresholds(200, cpu=150, memory=240, disk=180, network=310))
