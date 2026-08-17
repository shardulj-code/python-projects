# ==================== DICTIONARY ====================

d = {
    "name": "Thor",
    "age": 18,
    "city": "Pune",
    "score": 95
}

print("Original dict:", d)

# Access
print("\nAccess:")
print("d['name']        :", d["name"])
print("d.get('age')     :", d.get("age"))
print("d.get('x', 0)    :", d.get("x", 0))        # default if key missing

# Add / Update
print("\nAdd / Update:")
d["grade"] = "A"                                   # add new key
d.update({"age": 19, "city": "Mumbai"})            # update multiple
print("After update     :", d)

# Delete
print("\nDelete:")
removed = d.pop("score")                           # remove & return value
print("Popped score     :", removed)
del d["grade"]                                     # delete key directly
print("After deletions  :", d)

# Views
print("\nViews:")
print("Keys   :", list(d.keys()))
print("Values :", list(d.values()))
print("Items  :", list(d.items()))

# Membership
print("\nMembership:")
print("'name' in d      :", "name" in d)
print("'score' in d     :", "score" in d)

# Iteration
print("\nIteration:")
for k, v in d.items():
    print(f"  {k} -> {v}")

# Length & Clear
print("\nLength:", len(d))
e = d.copy()                                       # shallow copy
e.clear()
print("Cleared copy     :", e)

# setdefault — insert key only if absent
d.setdefault("country", "India")
print("After setdefault :", d)


# ==================== SET ====================

s = {10, 20, 30, 40, 50}

print("\n\nOriginal set:", s)

# Add / Remove
print("\nAdd / Remove:")
s.add(60)
print("After add(60)       :", s)
s.discard(10)                                      # safe remove (no error if missing)
print("After discard(10)   :", s)
removed_val = s.pop()                              # removes an arbitrary element
print("Popped value        :", removed_val)
print("After pop           :", s)

# Set Operations
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print("\nSet Operations (a={1,2,3,4,5}  b={4,5,6,7,8}):")
print("Union        a | b  :", a | b)              # or a.union(b)
print("Intersection a & b  :", a & b)              # or a.intersection(b)
print("Difference   a - b  :", a - b)              # or a.difference(b)
print("Symmetric    a ^ b  :", a ^ b)              # elements in a or b but NOT both

# Subset / Superset
x = {1, 2, 3}
y = {1, 2, 3, 4, 5}
print("\nSubset / Superset:")
print("x.issubset(y)   :", x.issubset(y))         # x ⊆ y
print("y.issuperset(x) :", y.issuperset(x))        # y ⊇ x
print("x.isdisjoint(b) :", x.isdisjoint(b))        # no common elements?

# Membership & Length
print("\nMembership & Length:")
print("3 in x          :", 3 in x)
print("len(y)          :", len(y))

# Update in-place
print("\nIn-place Updates:")
c = {1, 2, 3}
c.update([4, 5, 6])                                # add multiple elements
print("After update    :", c)
c.intersection_update({2, 4, 6})                   # keep only common
print("After intersect_update:", c)

# Remove vs Discard
print("\nremove() vs discard():")
c.remove(2)                                        # raises KeyError if missing
print("After remove(2) :", c)
c.discard(99)                                      # no error even if 99 absent
print("After discard(99):", c)

# Copy & Clear
print("\nCopy & Clear:")
z = y.copy()
z.clear()
print("Cleared copy    :", z)
print("Original y safe :", y)