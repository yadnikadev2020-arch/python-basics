visitors = {"Alice", "Bob", "Charlie"}

def add_visitor(name):
    visitors.add(name)

def remove_visitor(name):
    visitors.discard(name)

add_visitor("David")
remove_visitor("Bob")

print("Unique visitors today:")
for v in visitors:
    print(v)
