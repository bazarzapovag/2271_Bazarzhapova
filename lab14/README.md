# Языки программирования
## Лабораторная работа 14


### Задание 1 **(2)**

*Напишите шаблонные функции для нахождения модуля числа*
```T abs(T x)```, *минимума из двух чисел* ```T min(T x,T y)```, *знака числа*
```int sign(T x)```. 

*Напишите программу для проверки работы каждой из
функций со значениями типов* **int**, **double**, **string**, **complex**.
*Ответьте на вопросы по написанным программам.*
* *Сколько функций abs будет в исполняемом коде? Обоснуйте ответ.*
* *Какие из вызовов приводят к ошибкам компиляции? Почему?*
* *Какие требования к типам предъявляет каждая из написанных вами функций?*

```
#include <iostream>
template <typename T>
T _abs(T x){
    if(x < 0){
        return -x;
    } else {
        return x;
    }
}
template <typename T>
T _min(const T x, const T y) {
    return std::min(x, y);
}
template <typename T>
int _sign(const T x) {
    if (x < T()) {
        return -1;
    } else if (T() < x){
        return 1;
    } else {
        return 0;
    }
}

int main(){
    int x = -3;
    double y = -2.5;
    std::string s1 = "hello world";
    std::string s2 = "goodbye world";
    std::cout << "abx(x) = " << _abs(x) << std::endl;
    std::cout << "abx(y) = " << _abs(y) << std::endl;
    // std::cout << "abs(s1) = " << _abs(s1) << std::endl;
    // у строки не реализован -
    std::cout << "min(x, -8) = " <<_min(x, -8) << std::endl;
    std::cout << "min(y, 2.5) = " << _min(y, 2.5) << std::endl;
    std::cout << "min(s1, s2) = " << _min(s1, s2) << std::endl;
    //std::cout << "min(x, y) = " << _min(x, y) << std::endl;
// В нашей реализации типы параметров должны совпадать

    std::cout << "sgn(x) = " << _sign(x) << std::endl;
    std::cout << "sgn(y) = " << _sign(y) << std::endl;
    std::cout << "sgn(s1) = " << _sign(s1) << std::endl;
    std::cout << "sgn(\"\") = " << _sign(std::string("")) << std::endl;
    return 0;
}
```
* конкретный код генерируется только при инстанцировании, для std::complex исп-ся стандартная std::abs, для std::string  abs не вызывается.ь итого 2
* _abs(s1): **x < 0** нет оператора сравнения std::string с int.  **-x** для std::string не определён унарный минус
* _min(x, y):  Шаблон объявлен как T _min(const T x, const T y) оба параметра должны иметь один тир T, при вызове с int и double компилятор не может вывести T, вывод невыпо-ся через неяв-е преобразования
* T _abs(T x): operator< с нулём (x < 0), унарный operator- (-x), копируемость
* T _min(const T x, const T y): оба аргумента одного типа T, operator< (используется в std::min), копируемость
* int _sign(const T x): конструктор по умолчанию T(), operator< (x < T(), T() < x), копируемость


![картика](01.png)

### Задание 2 **(2)**

*Напишите шаблонную функцию*
```std:vector<T> filter(const std::vector<T> &V, P pred)``` 
*для создания нового вектора из значений, для которых выполняется некоторое условие. 
Условие задается* **callable** *объектом* **pred**.

*Проверьте работу функции на нескольких примерах с различными типами и предикатами.*
```
#include <iostream>
#include <vector>
#include <string>

template <typename T, typename P>
std::vector<T> filter(const std::vector<T> &v, const P pred) {
    std::vector<T> res;
    for (auto x : v) {
        if (pred(x)) {
            res.push_back(x);
        }
    }
    return res;
}

bool odd(int x) { return x % 2 != 0; } 

int main() {
    auto v = filter(std::vector({-1, 4, 0, 9, 13, -8, -5, 7, 6, 11}),
                    [](int x) { return x > 0; });
    for (auto x : v) std::cout << x << " ";
    std::cout << std::endl;

    auto w = filter(v, odd);
    for (auto x : w) std::cout << x << " ";
    std::cout << std::endl;

    auto t = filter(std::vector<std::string>({"hello", "world", "goodbye", "home"}),
                    [](std::string x) { return x.size() <= 5; });
    for (auto x : t) std::cout << x << " ";
    std::cout << std::endl;

    return 0;
}
```
![картика](02.png)


### Задание 3 **(2)**

*В чем ошибка следующей программы? Можно ли ее исправить?*
```
#include <iostream>
#include <tuple>
int main () {
    std::tuple<int, int, double, double> t = {1, 2, 3.5, 4.5};
    for (int i = 0; i < 4; i++) {
        std::cout << std::get<i>(t);
    }
    return 0;
}
```
* ошибка в **std::get<i>(t)**
* i это переменная времени выполнения, а не константа времени компиляции
* std::get<N> для std::tuple  шаблон, N это шаблонный параметр-значение. Он должен быть известен на этапе компиляции чтобы компилятор мог выбрать тип возвращаемого элемента
  
```
#include <iostream>
#include <tuple>

int main() {
    std::tuple<int, int, double, double> t = {1, 2, 3.5, 4.5};
    std::apply([](auto... args) {
        ((std::cout << args << " "), ...);
    }, t);
    return 0;
}
```
![картика](03.png)


### Задание 4 **(2)**

*В примере приведены четыре различных объявления вектора.*
*Три из них допустимы в С++, начиная со стандарта 2017 года. Два из
них допустимы, начиная со стандарта 2011 года. Объясните, чем
отличаются допустимые объявления от недопустимых.*
```
std::vector <int> v(100);
std::vector v(100);
std::vector <int> v(100, 0);
std::vector v(100, 0);
```
1. Явно указан тип int. Вызывается конструктор vector(size_type count) и создаётся вектор из ста нулей
2. CTAD не может вывести T из одного int
3. Явный тип. Конструктор vector(size_type count, const T& value) 100 копий значения 0
4. CTAD выводит T = int из второго аргумента

* Явное указание тип (<int>) делает объявление допустимым всегда (C++11+), независимо от CTAD
* Без указания типа объявление допустимо только при C++17+, и если компилятор может вывести T из аргументов конструктора

### Задание 5 **(3)**

*Напишите программу с использованием кортежей С++.*

*В файле input.txt в первой строке записано число* **n**, *и далее в* **2n**
*строках информационные записи о* **n** автомобилях. Каждая запись
состоит из двух строк: в первой строке записана марка автомобиля, во
второй строке через пробел три целых числа: год выпуска, пробег,
цена.*

*Требуется вывести в файл output.txt ту же информацию в таком же
формате, но все записи должны быть отсортированы по возрастанию
цены.*

*В ходе решения необходимо создать вектор из кортежей, упорядочить
его в нужном порядке и вывести ответ в файл. Для ввода и вывода
можно использовать потоки.*

*Ниже приведен пример использования потоков для ввода и вывода в файлы.*
```
#include <fstream>
#include <string>
int main () {
    std::ifstream in("input.txt");
    std::ofstream out("output.txt");
    std::string s;
    getline(in, s);
    out << s;  
    return 0;
}
```
```
#include <fstream>
#include <string>
#include <tuple>
#include <vector>
#include <algorithm>

int main() {
    std::ifstream in("input.txt");
    std::ofstream out("output.txt");

    int n;
    in >> n;

    std::vector<std::tuple<int, int, int, std::string>> cars;

    for (int i = 0; i < n; i++) {
        std::string brand;
        int year, mileage, price;

        in >> brand >> year >> mileage >> price;
        cars.push_back({price, year, mileage, brand});
    }

    std::sort(cars.begin(), cars.end());

    out << n << "\n";
    for (auto c : cars) {
        out << std::get<3>(c) << "\n";
        out << std::get<1>(c) << " " << std::get<2>(c) << " " << std::get<0>(c) << "\n";
    }

    return 0;
}
```
![картика](055.png)
![картика](05.png)

### Задание 6 **(3)**

*Напишите шаблонную функцию*
```auto range(const T &container)``` *для нахождения размаха ряда
чисел в произвольном контейнере.* 

*Размахом называется разность
между максимальным и минимальным значением.*

*Проверьте ее
работу с контейнерами* **list**, **vector**, **set** *и типами* **int** *и* **double**.
```
#include <iostream>
#include <vector>
#include <set>
#include <list>
int main () {
    std::vector v1 ={1, 2, 3, 4, 5};
    std::vector v2 ={1.1, 2.2, 3.3, 4.4, 5.5};
    std::cout << range(v1) << ' ' << range(v2) << std::endl;
    std::set s1 ={1 , 2, 3 , 4, 5};
    std::set s2 ={1.1 , 2.2 , 3.3 , 4.4 , 5.5};
    std::cout << range (s1) << ' ' << range(s2) << std::endl;
    std::list l1 = {1, 2, 3, 4, 5};
    std::list l2 = {1.1, 2.2, 3.3, 4.4, 5.5};
    std::cout << range (l1) << ' ' << range(l2) << std::endl;
    return 0;
}
```
```
#include <iostream>
#include <vector>
#include <set>
#include <list>
template <typename T>
auto range(const T &container){
    auto emin = *container.begin();
    auto emax = *container.begin();
    for (auto x: container) {
        if (x < emin) {
            emin = x;
        } if (x > emax) {
            emax = x;
        }
    }
    return emax-emin;
}
int main () {
    std::vector v1 ={1, 2, 3, 4, 5};
    std::vector v2 ={1.1, 2.2, 3.3, 4.4, 5.5};
    std::cout << range(v1) << ' ' << range(v2) << std::endl;
    std::set s1 ={1 , 2, 3 , 4, 5};
    std::set s2 ={1.1 , 2.2 , 3.3 , 4.4 , 5.5};
    std::cout << range (s1) << ' ' << range(s2) << std::endl;
    std::list l1 = {1, 2, 3, 4, 5};
    std::list l2 = {1.1, 2.2, 3.3, 4.4, 5.5};
    std::cout << range (l1) << ' ' << range(l2) << std::endl;
    return 0;
}
```
![картика](06.png)

### Задание 7 **(3)**

*Рассмотрите две следующие шаблонные функции.*

* *Есть ли различия в результатах их работы?*
* *Есть ли различия в способе выполнения?*
* *Чем вторая функция лучше первой?*
* *Чем первая функция лучше второй?*
* *Являются ли эти функции рекурсивными?*

1. нет, обе возв-ют x^N
2. в первом N это шаблонный параметр. if constexpr отбрасывает ветви на компиляции, рекурсия разворачивается в умножения
2. во втором N это runtime-аргумент. if, рекурсия выполняется в runtime
3. N может быть переменной времени выполнения, Меньше инстанциаций, проще отладка
4. всё разворачивается на компиляции и нет вызовов, гарантированный инлайн, результат можно использовать как константу
5. да , в 1ом шаблонная рекурсия на этапе компиляции во 2ом обычная runtime-рекурсия

*Напишите пример программы, использующий эти функции.
Обратите внимание, что* ```__attribute__((always_inline))``` *является
специфическим атрибутом компилятора gcc. Если вы используете
другой компилятор, то можно заменить этот атрибут на ключевое
слово* **inline**.
```
constexpr __attribute__(( always_inline )) T ipow(T x){
    if constexpr (N == 1)
        return x;
    else if constexpr (N % 2 == 0)
        return ipow<N/2>(x*x);
    else
        return ipow<N/2>(x*x) * x ;
}
```
```
template < typename T>
constexpr inline T ipow (int N, T x){
    if (N == 1)
        return x;
     else if (N % 2 == 0)
        return ipow(N/2, x*x);
     else
        return ipow (N/2 , x*x) * x;
}
```

```
#include <iostream>

template <typename T, int N>
constexpr inline T ipow(T x) {
    if constexpr (N == 1) return x;
    else if constexpr (N % 2 == 0) return ipow<T, N/2>(x*x);
    else return ipow<T, N/2>(x*x) * x;
}

template <typename T>
constexpr inline T ipow(int N, T x) {
    if (N == 1) return x;
    else if (N % 2 == 0) return ipow(N/2, x*x);
    else return ipow(N/2, x*x) * x;
}

int main() {
    std::cout << ipow<int, 10>(2) << "\n"; 
    std::cout << ipow(10, 2) << "\n";  
    int n; std::cin >> n;
    std::cout << ipow(n, 2.0) << "\n"; 
}
```
![картика](07.png)

### Задание 8 **(3)**

*Запишите шаблонный класс* **numerator** *с одним шаблонным
параметром* **T**. 

*В классе должно быть одно открытое статическое поле*
```int count``` *и два скрытых поля* ```int id``` *и* ```T value```. 

*Поле* **id** *должно
хранить порядковый номер объекта. Первый созданный объект должен
получить номер 0, следующий — номер 1 и так далее.*

*Запишите методы для доступа к полям объекта и инициализирующий
конструктор с одним параметром типа* **T**. *В частности должен работать
следующий код.*
```
numerator x = 10 , y = 20;
std::cout << "x " << x.getid () << " " << x.getval() << std::endl;
std::cout << "y " << y.getid () << " " << y.getval() << std::endl;
std::vector<numerator<int>> v = {5, 4, 3, 2, 1};
```
*Для инициализации статического поля count после объявления класса
можно записать следующий код.*
```
template < typename T >
int numerator<T>::count = 0;
```
*В функции main создайте по нескольку объектов с несколькими
шаблонными параметрами. Проверьте, как работает нумерация. В
частности, является ли нумерация объектов с разными типами сквозной. Объясните результаты.*
```
#include <iostream>
#include <vector>

template <typename T>
class numerator {
    int id;
    T value;
public:
    static int count;

    numerator(T v) : id(count++), value(v) {}

    int getid() const { return id; }
    T getval() const { return value; }
};

template <typename T>
int numerator<T>::count = 0;

int main() {
    numerator<int> x = 10, y = 20;
    std::cout << "x " << x.getid() << " " << x.getval() << std::endl;
    std::cout << "y " << y.getid() << " " << y.getval() << std::endl;

    std::vector<numerator<int>> v = {5, 4, 3, 2, 1};
    for (auto& e : v)
        std::cout << e.getid() << ":" << e.getval() << " ";
    std::cout << std::endl;

    numerator<double> d1 = 1.5, d2 = 2.5;
    std::cout << "d1 " << d1.getid() << " " << d1.getval() << std::endl;
    std::cout << "d2 " << d2.getid() << " " << d2.getval() << std::endl;

    numerator<std::string> s1("hello");
    std::cout << "s1 " << s1.getid() << " " << s1.getval() << std::endl;

    return 0;
}
```
![картика](08.png)

* Каждая инстанциация шаблона numerator<T> имеет свой собственный статический count
* numerator<int>::count, numerator<double>::count, numerator<std::string>::count это три разные переменные т.к шаблонный класс порождает отдельный класс для каждого T
* Нумерация сквозная только внутри одного типа T. Для разных типов счётчики независим
