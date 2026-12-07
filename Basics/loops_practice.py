#Drill 1
status_codes = [200, 201, 404, 200, 500, 403, 200, 404, 401, 422]
error_count = 0
for status in status_codes:
    if status >= 400 and status<=499:
        print('this is user error code ', status)
        error_count=error_count+1
    elif status >=500 and status<=599:
        print('this is service error code ',status)
        error_count=error_count+1
    else:
        print('success status code ',status)
print('the error count is ',error_count)

#Drill 2
test_results = {'login': 'PASS', 'checkout': 'FAIL', 'search': 'PASS', 'payment': 'FAIL'}
for testname, status in test_results.items():
    if status == 'FAIL':
        print(testname)

#Drill 3
even_sum = 0
for num in range(1,11):
    if(num%2==0):
        even_sum = even_sum+num
print('the even sum is ', even_sum)

#driff 4
attempt = 1
max_retries = 3
while(max_retries>=attempt):
    print('Trying request... attempt', attempt)
    attempt=attempt+1
print('max retry attempts reached. you are logged out')



#drill 5 infinite loops : FOR and WHILE
import itertools
for i in itertools.count(1):  # counts 1, 2, 3... forever 
    print('hello')

while True:  # this is classic true infinite loop.
    print('this is infinite loop')


