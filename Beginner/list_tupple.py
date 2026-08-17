a = [1,2,3,4,5,"hello world","thor"] #this is a list
a.append("hulk")
print(a)
a.sort()
print(a)
a.reverse()
print(a)
a.insert(2,"iron man")
print(a)    
a.pop(3)
print(a)    
print(a.pop(2))
b = f"this is a list, {a}"
print(b)
c = (1,2,3,4,5,"hello world","thor") # this is a tuple
print(c)
print(type(c))
d= c.count(1)
print(d)
e = c.index("hello world")
print(e)
f= c*4
print(f)    

