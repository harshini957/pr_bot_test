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
