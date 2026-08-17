# simple class showing operator overloading for arithmetic and special methods

class N:
    def __init__(self, v):
        self.v = v

    def __add__(self, other):
        # overloads + operator
        return N(self.v + other.v)

    def __sub__(self, other):
        # overloads - operator
        return N(self.v - other.v)

    def __mul__(self, other):
        # overloads * operator
        return N(self.v * other.v)

    def __truediv__(self, other):
        # overloads / operator
        # true division returns a float result when values are not evenly divisible
        return N(self.v / other.v)

    def __floordiv__(self, other):
        # overloads // operator
        # floor division returns the largest integer <= the exact quotient
        # for positive numbers, it is like truncating the decimal part
        return N(self.v // other.v)

    def __str__(self):
        # overloads str() and print()
        return f"N({self.v})"

    def __len__(self):
        # overloads len()
        # here we define length as the count of digits in the integer value
        return len(str(abs(int(self.v))))

a = N(7)
b = N(2)

print(a + b)       # N(9)
print(a - b)       # N(5)
print(a * b)       # N(14)
print(a / b)       # N(3.5)   true division gives exact quotient
print(a // b)      # N(3)     floor division gives integer part only
print(str(a))      # N(7)
print(len(a))      # 1