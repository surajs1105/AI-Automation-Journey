stack=[]
def push(x):
    stack.append(x); print(x,"pushed")
def pop_item():
    if not stack: print("Stack Underflow")
    else: print("Removed:",stack.pop())
def peek():
    print("Stack is empty" if not stack else "Top: "+str(stack[-1]))
def display(): print("Stack (bottom to top):",stack)
while True:
    print("\n1.Push 2.Pop 3.Peek 4.Display 5.Exit")
    c=input("Choice: ")
    if c=="1":
        try: push(int(input("Value: ")))
        except ValueError: print("Enter an integer")
    elif c=="2": pop_item()
    elif c=="3": peek()
    elif c=="4": display()
    elif c=="5": break
    else: print("Invalid choice")
