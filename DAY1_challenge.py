print("Enter your Full Name:")
name=input()
print("Enter your Email Address:")
email=input()
print("Enter your Phone Number:")
phone=input()
print("Enter your Age:")
age=int(input())

valid=True

if not (name.count(' ') >= 1 and name[0]!=' ' and name[-1]!=' '):
    valid=False

if not ("@" in email and "." in email and email[0]!="@"):
    valid=False

if not(len(phone)==10 and phone[0] != '0' and all(ch >= '0' and ch <= '9' for ch in phone)):
    valid=False

if not (age>=18 and age<=60):
    valid=False

if valid:
    print("User Profile is VALID.")
else:
    print("User Profile is INVALID.")
