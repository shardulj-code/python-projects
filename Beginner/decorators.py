# simple class with classmethod, property, and setter

class P:
    def __init__(self, txt):
        self._txt = txt  # internal storage variable

    @classmethod
    def from_line(cls, line):
        # classmethod makes this method receive the class itself as first arg
        # instead of an instance, so we can create a new object from raw text
        a, b = line.split(',', 1)  # split in one line, only on first comma
        return cls(a.strip() + ' ' + b.strip())

    @property
    def text(self):
        # property decorator makes this method act like a readable attribute
        return self._txt

    @text.setter
    def text(self, value):
        # setter decorator allows assigning to p.text directly
        # instead of calling a method like set_text()
        self._txt = value

line = "hi, world"
p = P.from_line(line)
print(p.text)  # property getter used, prints "hi world"

p.text = "bye"  # text.setter is invoked here
print(p.text)  # property getter is used again, prints "bye"
