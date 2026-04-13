import numpy as np
from sympy import symbols, diff, init_printing
import matplotlib.pyplot as plt

# Исходная функция
def f(x):
    return 310 * x + np.sin(x)

# Вычисление интеграла с использованием метода Симпсона
def cal(begin, end, i, Ms, n):
    # Формула интеграла с учетом коэффициентов
    I = Ms[i] * ((end - begin) ** 3) / 6 \
        + Ms[i + 1] * ((n - begin) ** 3) / 6 \
        + (f(begin) - Ms[i] / 6) * (end - n) \
        + (f(end) - Ms[i + 1] / 6) * (n - begin)
    return I

# Обчисление разделенных разностей
def ff(x):
    ans = 0
    for i in range(len(x)):
        temp = 1
        for j in range(len(x)):
            if i != j:
                temp *= (x[i] - x[j])
        ans += f(x[i]) / temp
    return ans

# Расчет коэффициентов М
def calM():
    lam = [1] + [1/2] * 9
    miu = [1/2] * 9 + [1]
    x = np.array(range(11)) - 5
    ds = [6 * (ff(x[0:2]) - 1)]
    for i in range(1, 9):
        ds.append(6 * ff(x[i:i+3]))
    ds.append(6 * (1 - ff(x[-2:])))
    Mat = np.eye(11) * 2
    
    for i in range(11):
        if i == 0:
            Mat[i][1] = lam[i]
        elif i == 10:
            Mat[i][9] = miu[i - 1]
        else:
            Mat[i][i - 1] = miu[i - 1]
            Mat[i][i + 1] = lam[i]
    Ms = np.linalg.solve(Mat, ds)
    return Ms.tolist()

# Расчет значений разделенных разностей
def calnf(x, Ms):
    nf = []
    for i in range(len(x) - 1):
        nf.append(cal(x[i], x[i + 1], i, Ms, x[i]))
    return nf

# Построение графика
def draw(nf):
    plt.rcParams['axes.unicode_minus'] = False
    x = np.linspace(-5, 5, 101)
    y = f(x)
    Ly = nfSub(x, nf)
    plt.plot(x, y, label='Исходная функция')
    plt.plot(x, Ly, label='Интерполяционный сплайн')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.show()

# Вычисление разностной функции
def nfSub(x, nf):
    a = 12
    N = 4
    b = 12 + N
    tempx = np.array(range(a, b, int((b - a) / N)))
    dx = []
    for i in range(len(tempx) - 1):
        labelx = []
        for j in range(len(x)):
            if x[j] >= tempx[i] and x[j] <= tempx[i + 1]:
                labelx.append(x[j])
        dx.extend(calf(nf[i], labelx))
    return np.array(dx)

# Вспомогательная функция для интерполяции
def calf(f, x):
    y = []
    for i in x:
        y.append(f.subs(n, i))
    return y

if __name__ == '__main__':
    Nc = 12
    N = 4
    a = Nc
    b = Nc + N
    x = np.array([x for x in range(a, b, int((b - a) / N))])
    y = f(x)

    # Вычисление коэффициентов М
    init_printing(use_unicode=True)
    n, m = symbols('n m')
    Ms = calM()

    # Расчет разделенных разностей
    nf = calnf(x, Ms)

    # Построение графика
    draw(nf)

    # Вычисление ошибки аппроксимации
    lossCal(nf)
