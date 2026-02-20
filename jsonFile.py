#JSON - converting Python object to json and vice versa

import json

# Let's create some JSON
i = '{"name":"John", "age":25, "city":"Vaasa"}' #This is our json string

#Let's parse i to a Python object/ We are parsing JSON to Python Object
j= json.loads(i) #This will convert Json string to Python Object

print(j["age"])