# 7. Write a program to find out whether a given post is talking about “Harry” or not

post = input("Enter your post: ")

# if("Harry" in post or "harry" in post):       # aise bhi kar sakte h but

# ye jyada optimised h isme agar koi bhi ek letter capital ya small h toh wo  sab ko post me lower karne ke baad hi decide karega

if("Harry".lower() in post.lower):        
    print("This post is talikng about harry")
else:
    print("This post is not talking about harry")