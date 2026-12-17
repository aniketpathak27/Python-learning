text = input("Enter the String\n")
new = text.lower().replace(" ","")

reverse = ""
for ch in new:
    reverse = ch + reverse

count = 0

for ch in new:
     if ch in "aeiou":
         count += 1
         
if new == reverse:
    print("input is a palindrome")
else:
    print("input is Not a palindrome")

print(f"Vowels : {count}")