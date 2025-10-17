def add(P,Q):
    return P + Q
def subtract(P,Q):
    return P - Q
def multiply(P,Q):
    return P * Q
def divide(P,Q):
    return P / Q
print("Please select the operation.")
print("a.Add")
print("b.Subract")
print("c.Multiply")
print("d.Divide")

choice = str(input("Please enter the choice(a/b/c/d): "))

num_1 = int (input("Please enter thr first no:"))
num_2 = int (input("Please enter thr second no:"))

if choice == 'a':
    print(add(num_1,num_2))
elif choice == 'b':
    print(subtract(num_1,num_2))
elif choice == 'c':
    print(multiply(num_1,num_2))
elif choice == 'd':
    print(divide(num_1,num_2))
else:
    print("This in an invalid input")