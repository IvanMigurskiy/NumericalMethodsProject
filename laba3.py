import numpy as np
import matplotlib.pyplot as plt

# Функция разложения LU с диагональю, сохраняемой отдельно
def decLU3(a, b, c):
    n = len(a)
    d = np.copy(a)   # Диагональ D
    u = np.copy(b)   # Верхняя диагональ U
    l = np.copy(c)   # Нижняя диагональ L

    for i in range(1, n):
        al = l[i] / d[i - 1]
        d[i] = d[i] - al * u[i - 1]
        l[i] = al
    return d, u, l

# Решение системы уравнений с LU-разложением
def solveLU3(a, b, c, f):
    n = len(a)
    d, u, l = decLU3(a, b, c)
    x = np.copy(f)

    # Прямой ход
    for i in range(1, n):
        x[i] = x[i] - l[i] * x[i - 1]
    # Обратный ход
    x[n - 1] = x[n - 1] / d[n - 1]
    for i in range(n - 2, -1, -1):
        x[i] = (x[i] - u[i] * x[i + 1]) / d[i]
    return x

# Функция кубического сплайна
def spline(x, y, c, x0):
    def find(x, xO):
        iL = 0
        iR = len(x) - 1
        while iR - iL > 1:
            i = (iL + iR) // 2
            if xO < x[i]:
                iR = i
            else:
                iL = i
        return iL

    i = find(x, x0)
    h = x[i + 1] - x[i]

    # Вычисление значения сплайна в точке x0
    yO = ((x[i + 1] - x0) ** 3 / h - (x[i + 1] - x0) * h) * c[i] / 6.0 + \
         ((x0 - x[i]) ** 3 / h - (x0 - x[i]) * h) * c[i + 1] / 6.0 + \
         (y[i] * (x[i + 1] - x0) + y[i + 1] * (x0 - x[i])) / h
    return yO

# Расчет коэффициентов сплайна
def coefspline(x, y):
    n = len(x) - 1
    a = np.ones(n + 1)
    b = np.zeros(n + 1)
    c = np.zeros(n + 1)
    f = np.zeros(n + 1)

    for i in range(1, n):
        a[i] = 2 * (x[i + 1] - x[i - 1])
        b[i] = x[i + 1] - x[i]
        c[i] = x[i] - x[i - 1]
        f[i] = 6 * ( (y[i + 1] - y[i]) / (x[i + 1] - x[i]) - (y[i] - y[i - 1]) / (x[i] - x[i - 1]) )

    return solveLU3(a, b, c, f)

# Исследуемая функция
def f(x):
    return 1.0 / (1 + 25 * x**2)

# Основной код
a = 1.0
b = 1.0
m = 200

# Создаем равномерную сетку
xl = np.linspace(a, b, m)
yl = f(xl)

nList = [4, 6, 10]
sglist = ['--', '-.', ':']

for k, n in enumerate(nList):
    x = np.linspace(a, b, n + 1)
    y = f(x)
    # Построение точек
    plt.scatter(x, y, marker='o')
    # Расчет коэффициентов сплайна
    c = coefspline(x, y)
    # Восстановление сплайна по всей области
    for i in range(m):
        yl[i] = spline(x, y, c, xl[i])
    # Построение сплайна
    plt.plot(xl, yl, sglist[k], label='n=' + str(n))

plt.xlabel('x')
plt.grid(True)
plt.legend()
plt.show()
