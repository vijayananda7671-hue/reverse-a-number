def reverse(a):
    out=0
    while a>0:
        rem=a%10
        out=out*10+rem
        a=a//10
    return out
a=int(input("Enter the number:")) 
print(reverse(a))
