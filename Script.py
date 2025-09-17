s = ["String ","Hello World ","1234!_"]

def double_char(s):
    result = ""
    for char in s:
        result += char + char
    print(result)
        


for item in s:
    double_char(item)