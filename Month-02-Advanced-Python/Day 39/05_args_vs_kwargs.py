# Day 39 - *args vs **kwargs
def demo(*args, **kwargs):
    print("args   :", args, "->", type(args).__name__)
    print("kwargs :", kwargs, "->", type(kwargs).__name__)


demo(10, 20, name="Suraj")
print()
demo()
print()

# Access: args by index / iteration, kwargs by key / iteration
def access(*args, **kwargs):
    print("first positional:", args[0])
    print("name keyword    :", kwargs["name"])
    print("safe lookup     :", kwargs.get("city", "unknown"))


access(10, 20, name="Suraj")
