def add(a, b):
    return a + b

def divide(a, b):
    return a / b

def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b

def get_user(user_id):
    data = fetch_from_db(user_id)
    return data['name']

def multiply(a, b):
    result = a * b
    print("Result: " + result)   # bug: can't concatenate int to string

    return result

def fetch_user_data(user_id):
    import requests
    response = requests.get(f"http://api.example.com/users/{user_id}")
    return response.json()['data']   # no error handling

def print_hello(name):
    print("Hello, " + name)   # no error handling for non-string input
def risky_function(user_input):
    result = eval(user_input)
    return result

def bad_divide(x,y):
    return x/y
