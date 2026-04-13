#include <iostream>
#include <cmath> // Для функции abs()

using namespace std;

// Вывод системы уравнений в читаемом виде
void sysout(double** a, double* y, int n)
{
    for (int i = 0; i < n; i++)
    {
        // Вывод уравнения для i-й строки
        for (int j = 0; j < n; j++)
        {
            cout << a[i][j] << "*x" << j;
            if (j < n - 1)
                cout << " + ";
        }
        cout << " = " << y[i] << endl;
    }
}

// Решение системы уравнений методом Гаусса
double* gauss(double** a, double* y, int n)
{
    double* x = new double[n]; // Массив для решения
    double max;
    int k, index;
    const double eps = 0.00001;  // Точность

    k = 0;
    while (k < n)
    {
        // Поиск строки с максимальным по модулю элементом в текущем столбце
        max = abs(a[k][k]);
        index = k;
        for (int i = k + 1; i < n; i++)
        {
            if (abs(a[i][k]) > max)
            {
                max = abs(a[i][k]);
                index = i;
            }
        }

        // Проверка на нулевой или очень малый элемент
        if (max < eps)
        {
            cout << "Решение получить невозможно из-за нулевого столбца " << index << " матрицы A" << endl;
            return nullptr;
        }

        // Перестановка строк для получения ненулевого главного элемента
        for (int j = 0; j < n; j++)
        {
            swap(a[k][j], a[index][j]);
        }
        swap(y[k], y[index]);

        // Нормализация уравнений и исключение переменных
        for (int i = k; i < n; i++)
        {
            double temp = a[i][k];
            if (abs(temp) < eps) continue; // пропуск нулевых элементов
            for (int j = 0; j < n; j++)
                a[i][j] /= temp;
            y[i] /= temp;

            if (i == k) continue; // пропуск уравнения для текущей строки
            for (int j = 0; j < n; j++)
                a[i][j] -= a[k][j];
            y[i] -= y[k];
        }
        k++;
    }

    // Обратная подстановка
    for (k = n - 1; k >= 0; k--)
    {
        x[k] = y[k];
        for (int i = 0; i < k; i++)
            y[i] -= a[i][k] * x[k];
    }

    return x;
}

int main()
{
    int n;
    cout << "Введите количество уравнений: ";
    cin >> n;

    // Выделение памяти под матрицу и вектор правых частей
    double** a = new double*[n];
    double* y = new double[n];

    for (int i = 0; i < n; i++)
        a[i] = new double[n];

    // Ввод матрицы A
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
        {
            cout << "a[" << i << "][" << j << "]= ";
            cin >> a[i][j];
        }

    // Ввод вектора y
    for (int i = 0; i < n; i++)
    {
        cout << "y[" << i << "]= ";
        cin >> y[i];
    }

    // Вывод системы уравнений
    sysout(a, y, n);

    // Решение системы
    double* x = gauss(a, y, n);

    // Вывод решения
    for (int i = 0; i < n; i++)
        cout << "x[" << i << "]=" << x[i] << endl;

    // Очистка памяти
    for (int i = 0; i < n; i++)
        delete[] a[i];
    delete[] a;
    delete[] y;
    delete[] x;

    return 0;
}
