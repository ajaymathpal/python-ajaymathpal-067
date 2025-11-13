topics = {}

while True:
    name = input("Enter topic name (or stop to end): ")
    if name == "stop":
        break
    desc = input("Enter topic description: ")
    topics[name] = desc

search = input("Enter topic to search: ")
if search in topics:
    print("Information:", topics[search])
else:
    print("Topic not found")
