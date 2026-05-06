import math
class lab8:
    def __init__(self,x=None,n=None,eps=None):
        self.x=x
        self.n=n
        self.eps=eps
    def task_a(self, k):
        xk=1
        for k in range(1,k+1):
            xk*=(self.x**2)/(2*k*(2*k-1))
        return xk
    def task_b(self):
        p=1
        for k in range(1, self.n + 1):
            term=1+1/(k**2)
            p=p*term
        return p
    def task_c(self, a, b):
        if self.n==0:
            return 1
        if self.n==1:
            return a+b
        d2=1
        d1=a+b
        det=0
        for i in range(2,self.n+1):
            det=(a+b)*d1-(a*b)*d2
            d2=d1
            d1=det
        return det
    def task_d(self):
        if self.n<=0:
            return 0
        a1=a2=a3=1
        sum=0
        for k in range(1, self.n+1):
            if k<=3:
                ak=1
            else:
                ak=a3+a1
                a1, a2, a3=a2, a3, ak
                sum+=ak/(2**k)
        return sum
    def task_e(self):
        if abs(self.x)>=1:
            return "Error, x should be lower than 1"
        ans=self.x
        sum=ans
        k=1
        while abs(2*ans)>self.eps:
            k+=1
            ans*=(self.x**2)*(2*k-3)/(2*k-1)
            sum+=ans
        return sum*2

if __name__=='__main__':
    lab=lab8()
    try:
        user_x = float(input("Введіть |x| < 1: "))
        user_n = int(input("Введіть n: "))
        user_eps = float(input("Введіть eps (напр. 0.0000001):"))
        lab=lab8(user_x, user_n, user_eps)
        k_val = int(input("Введіть k: "))
        print(f"а) x_{k_val}: {lab.task_a(k_val)}")
        print(f"b) P_n: {lab.task_b()}")
        param_a = float(input("Введіть a: "))
        param_b = float(input("Введіть b: "))
        print(f"c) Det: {lab.task_c(param_a, param_b)}")
        print(f"d) S_n: {lab.task_d()}")
        res_e = lab.task_e()
        print(f"e) Ряд Тейлора: {res_e}")
    except ValueError:
        print("Помилка: введіть коректні числові дані!")