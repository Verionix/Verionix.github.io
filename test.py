import random
import matplotlib.pyplot as plt
a = int(input("a = "))
b = int(input("b = "))
x = [1,2,3,4,5,6,7,8,9,10]
y = ax+b
def graphic(y,x,a,b):
    plt.title("График")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.plot(x,y)
    plt.show()
