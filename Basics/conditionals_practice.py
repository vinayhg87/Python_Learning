#response_code = int(input("enter response code ")) #typecasting is needed since if we enter from keyboard it goes as string
response_code = 400
if response_code==404:
    print('this is 404 error')
elif response_code==400:
    print('this is 400 error')
elif response_code==200:
    print('this is 200')
else:
    print('invalid response code')


status_code = 499
if status_code >= 500:
    print('its a server error',status_code)
elif status_code >=400 and status_code<=499:
    print('its a client error',status_code)
elif status_code >=200 and status_code<=299:
    print('its successful code',status_code)
else: 
    print('its a other error')


browsers = ['chrome','msedge','safari','brave'] #create a list of browsers
if 'chrome' in browsers:
    print('its a chrome browser')
elif 'msedge' in browsers:
    print('is a microsoft browser')
elif 'safari' in browsers:
    print('its a safari browser')
elif 'brave' in browsers:
    print('its a brave browser')
else:
    print('this browser is not supported')



is_logged_in = False
has_admin_role = True
#We can also write like this "if is_logged_in and has_admin_role"-> this more like a professional Python developer syntax. 
# if statement simply checks whether the expression evaluates to True or False, so writing if is_logged_in: checks if is_logged_in itself is truthy without needing == True.

if is_logged_in==True and has_admin_role==True:   
    print('admin access granted')
elif is_logged_in==False and has_admin_role==False:
    print('access denied')
elif is_logged_in==True and has_admin_role==False:
    print('user login granted')
elif is_logged_in==False and has_admin_role==True:
    print('logged in grant should also be true to get full access')
else:
    print('invalid access')
