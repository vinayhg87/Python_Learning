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
