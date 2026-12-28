from itertools import combinations
import matplotlib.pyplot as plt
def inputs():
    n= int(input("Введите объём выборки: ")) # объём выборки
    r=int(input("Введите число элементов: ")) #число элементом в выборке
    return n,r
inputs()
def combination (n, r):
    S=list(range(1,n+1)) # числовая последовательность от 1 до n (ранги)
    A=list(combinations(S, r)) # комбинации(сочетания)
    N=len(A) #число сочетаний
    return N
    #print(A)
#print("Число сочетаний:", N)
#print(S)
W = []
F = []
C = []
Z = []
i = 0
while i < N:
    a = sum (A[i])
    W.append(a)
    i+=1
for a in range(N):
    count = W.count(a)
    if count !=0:
        f = round((count/N), 4)
        F.append(f)
        C.append(count)
        Z.append(a)

SUM = 0
k = 0
while SUM < 0.05:
    SUM+=F[k]
    k+=1
    if SUM > 0.05:
        SUM = SUM - F[k-1]
        break
    

print(Z)
print(" ")
#print(C)
#print(" ")
print(F)
print("α_крит: ", SUM)
plt.title("Статистическое распределение")
plt.xlabel("сумма рангов")
plt.ylabel("абсолютные частоты")
plt.bar(Z, F)
plt.show()
#print(w)

