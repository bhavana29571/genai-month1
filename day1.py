name = "Roopa"
count = 5
ratio = 5 / 2
floor = 5 // 2
is_ready = True
nothing = None

print(name, count, ratio, floor, is_ready, nothing)
print(type(name), type(count), type(ratio))
print(2 ** 200)

# part b
# list ≈ List<T>
stages = ["python", "rag", "evals"]
stages.append("agents")
print(stages[0], stages[-1])
print(stages[1:3])

# tuple ≈ ValueTuple, immutable
point = (10, 20)
x, y = point
print(x, y)

# dict ≈ Dictionary<K,V>
model = {"name": "claude", "tokens": 200_000}
print(model["name"])
print(model.get("temp", 0.7))
model["temp"] = 0.7
print(model)

# set ≈ HashSet<T>
seen = {"a", "b"}
seen.add("a")
print(seen)



empty_list = []
empty_str = ""
zero = 0

print(not empty_list)
print(not empty_str)
print(not zero)

results = None
print(results is None)