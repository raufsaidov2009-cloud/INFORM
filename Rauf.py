a=int(input())
x=[]
n=[]
m=[]
for i in range(a):
    b=int(input())
    x.append(b)
for i in range(0,a,2):
    n.append(x[i])
for i in range(1,a,2):
    m.append(x[i])
n.insert(0,m[0])
m.insert(0,n[1])
del n[1]
del m[1]
print(n)
print(m[::-1])