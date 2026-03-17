'''
Concept(s):
Exception handling with try except.

1. Prompt the user to input an integer.

2. Raise a ValueError exception if the input is not
   a valid integer.

A ValueError is raised when an operation or function
receives an argument that has the right type, but an
inappropriate value.
'''





try:
   num = int(input("Please input an integer: "))

except ValueError as err:
   print("Error:", err)
except KeyboardInterrupt as err:
   print("You pressed something wrong:", err)

num = int(input("Please input an integer: "))

print("Program continued")


