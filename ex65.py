def gcb(a,b) :
    print("gcb",a,b)
    if b==0:
        return a
    return gcb(b,a%b)
gcb(60,24)

    