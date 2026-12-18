i=10 #int define
name='John Doe' #string define
k=3.14 #float define
is_active=False #boolean define
m=None #none define
print(type(k))
print("I love you ❤️\n" * 10) #dynamic string
x=str(i) #type casting
print(x+" "+str(type(x))) #dynamic type casting
a = b = 1000

c=a+b #addition
print("Addition of a and b is: ",c)
d=a-b #subtraction
print("Subtraction of a and b is: ",d) 
e=a*b #multiplication
print("Multiplication of a and b is: ",e)
f  =a/b #division
print("Division of a and b is: ",f)
g=a%b #modulus
print("Modulus of a and b is: ",g)
h=a**b #exponentiation
print("Exponentiation of a and b is: ",h)
i=a//b #floor division
print("Floor division of a and b is: ",i)

#comparison operators
if a==b:
    print("a is equal to b")
elif a>b:
    print("a is greater than b")
elif a<b:
    print("a is less than b")
else: #a != b
    print("a is not equal to b")


isnot_active=True
#logical operators
if is_active and isnot_active:
    print("Both is_active and isnot_active are true")
if is_active or isnot_active:
    print("At least one of is_active or isnot_active is true")
if not is_active:
    print("is_active is false") 


#identity operators
if a is b:
    print("a and b are the same object")
elif a is not b:
    print("a and b are not the same object")

s=" Hello World"
#membership operators
if "Hello" in s:
    print("Hello is present in s")
if "World" not in s:
    print("World is not present in s")

#string Operations
print("Length of s is: ",len(s))
print("Uppercase: "+s.upper()+" Lowercase: "+s.lower()+" Capitalized: "+s.capitalize()+" Title: "+s.title()+" Swapcase: "+s.swapcase())
print("Count of 'o' in s is: ",s.count('o'))
print("Index of 'o' in s is: ",s.index('o'))
print(s.strip().title())



str1="Hello Welcome to Python Programming"
print(str1[6:25]) #slicing
print(str1[10:]) #slicing
print(str1[:10]) #slicing
print(str1[-11]) #slicing

print(str1.split()) 
list=["welcome","to","\nPython","Programming"]
print(" ".join(n.capitalize() for n in list) )#joining
str2=str1 #replacing
print(str2.replace("Python","Java"))
print(str2.find("Python")) 
print(f"i am {name} and i am {i} years old") #f-string

# Immutability
word = "Hello"
# word[0] = "J"                    # TypeError: 'str' object does not support item assignment
word = "J" + word[1:]              # make a new string instead
print(word)                        # Jello
str3 = str1.replace("Python", "Java")
print(str1)                        # original is unchanged
print(str3)

# Escape characters
print("Line1\nLine2")              # \n new line
print("Name:\tSagar")              # \t tab
print("She said \"Hi\"")           # \" double quote
print('It\'s fine')                # \' single quote
print("C:\\Users\\thora")          # \\ backslash
print(r"C:\new\test")  

ax=input("Enter a number :")
ay=input("Enter a second number :")
command=input("Enter a command :")

if(ax.isdigit() and ay.isdigit() and command in ["add","sub","mul","div"]):   
    if command=="add":
        print(int(ax)+int(ay))
    elif command=="sub":
        print(int(ax)-int(ay))
    elif command=="mul":
        print(int(ax)*int(ay))
    elif command=="div":
        print(int(ax)/int(ay))
else:
    print("Invalid input. Please enter valid numbers and command.")

