# import math 
# N,M= map(int,input("Nhập số nguyên N và M: ").split())
# uocChungLonNhat=math.gcd (N,M)
# print(uocChungLonNhat)

N,M= map(int,input("Nhập số nguyên N và M: ").split())
while N != 0:
    temp = N
    N = M % N
    M = temp 
print(abs(M))

