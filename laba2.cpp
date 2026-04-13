#include <iostream>
using namespace std;

/**
 * Решение треугольной системы методом прогонки (ТЗ)
 * n - число уравнений (строк матрицы)
 * a - диагональ ниже главной (под главной), размер: [1;n-1]
 * c - главная диагональ, размер: [0;n-1]
 * b - диагональ выше главной (над главной), размер: [0;n-2]
 * f - правая часть, размер: [0;n-1]
 * x - решение, массив, который содержит ответ
 */
void solveMatrix(int n, double* a, double* c, double* b, double* f, double* x)
{
    double m;
    // Прямой ход прогонки
    for (int i = 1; i < n; i++)
    {
        m = a[i] / c[i - 1];
        c[i] = c[i] - m * b[i - 1];
        f[i] = f[i] - m * f[i - 1];
    }

    // Обратный ход
    x[n - 1] = f[n - 1] / c[n - 1];
    for (int i = n - 2; i >= 0; i--)
    {
        x[i] = (f[i] - b[i] * x[i + 1]) / c[i];
    }
}

int main()
{
    int n;
    cout << "Введите количество уравнений: ";
    cin >> n;

    // Выделение памяти
    double* a = new double[n];
    double* b = new double[n];
    double* c = new double[n];
    double* f = new double[n];
    double* x = new double[n];

    // Инициализация данных (можно заменить вводом)
    for (int i = 1; i < n; i++)
        a[i] = i * 12; // пример значений
    for (int i = 0; i < n - 1; i++)
        b[i] = i * 310 - 12 * i; // пример значений
    for (int i = 0; i < n; i++)
        c[i] = 12 * i * i + 310; // пример
    for (int i = 0; i < n; i++)
        f[i] = 12 + 310 * i; // пример

    // Решение системы
    solveMatrix(n, a, c, b, f, x);

    // Вывод решения
    for (int i = 0; i < n; i++)
        cout << "x[" << i << "]=" << x[i] << endl;

    // Очистка памяти
    delete[] a;
    delete[] b;
    delete[] c;
    delete[] f;
    delete[] x;

    return 0;
}

