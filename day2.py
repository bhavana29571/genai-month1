#PartA the core pattern

nums = [1, 2, 3, 4, 5, 6]

doubled = [n * 2 for n in nums]
evens = [n for n in nums if n % 2 == 0]
even_doubled = [n * 2 for n in nums if n % 2 == 0]

print(doubled)
print(evens)
print(even_doubled)

#Part B — dict and set comprehensions

squares = {n: n * n for n in nums}
print(squares)

remainders = {n % 3 for n in nums}
print(remainders)


#Part C — flattening (SelectMany)

nested = [[1, 2], [3, 4], [5]]
flat = [x for row in nested for x in row]
print(flat)

#Part D — the LINQ table
print(any(n > 5 for n in nums))          # .Any(p)
print(all(n > 0 for n in nums))          # .All(p)
print(sum(nums))                          # .Sum()
print(sorted(nums, reverse=True))         # .OrderByDescending()
print(next(n for n in nums if n > 3))     # .First(p)
print(next((n for n in nums if n > 99), None))  # .FirstOrDefault(p)

#Part E — generators (lazy, like IEnumerable before .ToList())
lazy = (n * 2 for n in nums)     # round brackets — nothing computed yet
print(sum(n * 2 for n in nums))  # streams through, no intermediate list built