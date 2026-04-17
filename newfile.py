import json
# # this is a conversion of a JSON string to a python dictionary
# x = '{"name" : "jhon","age" : "30", "city" : "New York"}'
# y = json.loads(x)
# print(y)
# print(type(y))

# conversion from a Pyhton dictionary to a JSON string
# x = {"name" : "jhon",
#     "age" : "30",
#     "city" : "New York"}
# y = json.dumps(x)
# print(y)
# print(type(y))

# z = ("apple","banana")
# a = json.dumps(z)
# print(a)
# print(type(a))

# print(json.dumps(["apple","banana"]))
# print(json.dumps(("apple","banana")))

# print(json.dumps("hello"))
# print(json.dumps(42))
# print(json.dumps(31.76))
# print(json.dumps(True))
# print(json.dumps(False))
# print(json.dumps(None))

import camelcase

c = camelcase.CamelCase()
text = "hello world"
print(c.hump(text))


