stack=[]
def push(x): stack.append(x)
def pop_item():
    if not stack: print("Stack Underflow")
    else: print("Popped:",stack.pop())
def peek():
    if not stack: print("Stack is empty")
    else: print("Top:",stack[-1])
def display(): print("Stack:",stack)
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
