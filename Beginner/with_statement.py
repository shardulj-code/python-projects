# with_statement.py
# Example of Python `with` statement for opening files in various modes.

# 1) Write text file using 'w' mode
with open('example_w.txt', 'w', encoding='utf-8') as f:
    f.write('Hello from write mode\n')

# 2) Append text to a file using 'a' mode
with open('example_a.txt', 'a', encoding='utf-8') as f:
    f.write('Appending a new line\n')

# 3) Read text file using 'r' mode
with open('example_w.txt', 'r', encoding='utf-8') as f:
    text_data = f.read()
    print('Read text data:')
    print(text_data)

# 4) Read/write text file using 'r+' mode
with open('example_r_plus.txt', 'w+', encoding='utf-8') as f:
    f.write('Line one\n')
    f.seek(0)
    print('Read/write text data:')
    print(f.read())

# 5) Exclusive creation of new file using 'x' mode
try:
    with open('example_x.txt', 'x', encoding='utf-8') as f:
        f.write('Created with exclusive mode x\n')
except FileExistsError:
    print('example_x.txt already exists, x mode failed as expected')

# 6) Read binary file using 'rb' mode
with open('example_w.txt', 'rb') as f:
    binary_data = f.read()
    print('Read binary data:', binary_data)

# 7) Write binary file using 'wb' mode
with open('example_wb.bin', 'wb') as f:
    f.write(b'Binary data:\x00\x01\x02')

# 8) Read/write binary file using 'r+b' mode
with open('example_wb.bin', 'r+b') as f:
    f.seek(0)
    existing = f.read()
    print('Read/write binary existing bytes:', existing)
    f.seek(0, 2)
    f.write(b'\x03\x04')

# 9) Append text and read using 'a+' mode
with open('example_a_plus.txt', 'a+', encoding='utf-8') as f:
    f.write('Added another line with a+\n')
    f.seek(0)
    print('a+ file contents:')
    print(f.read())

print('File mode examples completed.')
