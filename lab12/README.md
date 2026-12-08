# Языки программирования
## Лабораторная работа 12

**Первые шесть заданий требуется выполнить на языке С++.**
### Задание 1 **(2)**

*Запишите класс* **box** *с тремя скрытыми полями типа с плавающей
точкой:* **length**, **widht**, **height**. *Добавьте в класс инициализирующий
конструктор. Найдите размер одного объекта этого класса с
использованием* **sizeof**.

```
#include <iostream>
#include "box.hpp"

int main(){
    box a(10, 8, 5);
    std::cout << sizeof(a) << std::endl;
    return 0;
}
```
```
class box {
    double lenght;
    double width;
    double height;
public:
    box(double l, double w, double h):
	lenght(l), width(w), height(h) {
}
};
```
![картинка](01.png)


### Задание 2 **(2)**

*Добавьте в класс методы для вычисления объема коробки и
площади поверхности всех граней. Напишите программу, тестирующую
работу методов. Проверьте, изменился ли размер одного объекта этого
класса. Объясните результат*
```
class box {
    double lenght;
    double width;
    double height;
public:
    box(double l, double w, double h):
	lenght(l), width(w), height(h) {
    }
    double volume();
    double surface();
};

double box::volume() {
    return lenght * width * height;
}

double box::surface() {
    return 2 * (lenght * width + lenght * height + width * height);
}
```
```
#include <iostream>
#include "box.hpp"

int main(){
    box a(10, 8, 5);
    std::cout << "box volume = " << a.volume() << std::endl;
    std::cout << "object size = " << sizeof(a) << std::endl;
    std::cout << "box surface = " << a.surface() << std::endl;
    return 0;
}
```
![картинка](02.png)

Размер объекта остался неизменным 24 байта

методы:
* не храняться внутри объекта
* лежат в отдельной области памяти
* при вызове получают доступ к полям объекта через неявный указатель this

### Задание 3 **(2)**

*Создайте два объекта* **x** *и* **y** *класса* **box** *в куче. Напишите
программу, для проверки работы методов, которая будет использовать
оба объекта. Не забывайте, что объекты созданные в куче следует
освобождать.*
* успользуется указатель
* объекты надо удалять
```
#include <iostream>
#include "box.hpp"

int main(){
    box *a = new box(10, 8, 5);
    box *b = new box(5, 7, 12);
    if(a->volume() > b->volume()) {
	std::cout << "box A greater than box B" << std::endl;
    } else {
	std::cout << "box B greater than box A" << std::endl;
    }
    std::cout << "summary surface = " << a->surface() + b->surface() << std::endl;
    delete a;
    delete b;
    return 0;
}
```
```
class box {
    double lenght;
    double width;
    double height;
public:
    box(double l, double w, double h):
	lenght(l), width(w), height(h) {
    }
    double volume();
    double surface();
};

double box::volume() {
    return lenght * width * height;
}

double box::surface() {
    return 2 * (lenght * width + lenght * height + width * height);
}
```

![картинка](03.png)
  

### Задание 4 **(2)**

*Добавьте в класс одно статическое поле и метод для вывода
адресов всех четырех полей. Создайте три объекта этого класса в
куче, в статической памяти и на стеке. Выведите адреса полей.
Объясните результат.*
```
class box {
    double length;
    double width;
    double height;
public:
    static int counter;

    box(double l, double w, double h)
        : length(l), width(w), height(h) {}

    double volume()  const;
    double surface() const;
    void printAddresses() const;
};

int box::counter = 0;

double box::volume() const {
    return length * width * height;
}

double box::surface() const {
    return 2 * (length * width + length * height + width * height);
}

void box::printAddresses() const {
    std::cout << "  this             = " << static_cast<const void*>(this)   << '\n';
    std::cout << "  &length          = " << static_cast<const void*>(&length)  << '\n';
    std::cout << "  &width           = " << static_cast<const void*>(&width)   << '\n';
    std::cout << "  &height          = " << static_cast<const void*>(&height)  << '\n';
    std::cout << "  &counter (static)= " << static_cast<const void*>(&counter) << '\n';
}
```
```
#include <iostream>
#include "box.hpp"

box staticBox(1, 2, 3);

int main() {
   
    box stackBox(4, 5, 6);
    box* heapBox = new box(7, 8, 9);

    std::cout << "static object (staticBox)\n";
    staticBox.printAddresses();

    std::cout << "\nstack object (stackBox)\n";
    stackBox.printAddresses();

    std::cout << "\nheap object (heapBox)\n";
    heapBox->printAddresses();

    delete heapBox;
    return 0;
}
```
![картинка](04.png)

* &length, &width, &height  у каждого объекта свои адреса идут подряд с шагом 8 байт, this совпадает с &length
* поля объекта хранятся начиная с адреса самого объектп у разных объектов эти адреса разные, т.к каждый объект лежит в своём месте памяти и хранит собственную копию полей
  
* &counter один и тот же адрес у всех трёх объектов. Статическое поле принадлежит не объекту, а всему классу, создаётся в единственном экземпляре при запуске программы и хранится в статической области памяти, поэтому оно не входит в sizeof(box))
  
* Адреса объектов лежат в разных диапазонах, ообъект staticBox и поле box::counter лежат в статической памяти поэтому их адреса рядом (разница 24 байта — как раз sizeof(box)). heapBox  в куче, чуть выше статической области, stackBox на стеке в самом «верхнем» диапазоне адресов (0x7fff...)

### Задание 5 **(2)**

*Напишите программу, которая продемонстрирует разницу между
присваиванием* ```x=y``` *и* ```*x=*y```.
```
class box {
    double length;
    double width;
    double height;
public:
    box(double l, double w, double h)
        : length(l), width(w), height(h) {}

    double volume() const;
    void print() const;
};

double box::volume() const {
    return length * width * height;
}

void box::print() const {
    std::cout << "(" << length << " x " << width << " x " << height
              << "), volume = " << volume()
              << ", this = " << static_cast<const void*>(this) << '\n';
}
```
```
#include <iostream>
#include "box.hpp"

int main() {                        
    box* x1 = new box(1, 2, 3);
    box* y1 = new box(10, 20, 30);
                                       
    std::cout << "  x1: "; x1->print();
    std::cout << "  y1: "; y1->print();

    x1 = y1;
                                     
    std::cout << "  x1: "; x1->print();
    std::cout << "  y1: "; y1->print();
    std::cout << "  x1 == y1 ? " << (x1 == y1 ? "yes" : "no") << '\n';
                                                   
    box* x2 = new box(1, 2, 3);
    box* y2 = new box(10, 20, 30);
                                        
    std::cout << "  x2: "; x2->print();
    std::cout << "  y2: "; y2->print();

    *x2 = *y2;
                                       
    std::cout << "  x2: "; x2->print();
    std::cout << "  y2: "; y2->print();
    std::cout << "  *x2 == *y2 ? " << (x2 == y2 ? "yes" : "no") << '\n'; 


    delete y1;
    delete x2;
    delete y2;

    return 0;
}
```
![картинка](05.png)

### Задание 6 **(3)**

*Запишите класс* **rational** *(рациональное число, представленное в
виде дроби).*
```
class rational {
private :
    long long nom;
    unsigned long long denom;
};
```
*Добавьте в класс конструкторы так, чтобы:*

* *по умолчанию дробь инициализировалась как* ```0/1```;
* *работала инициализация* ```rational r = 3;```
* *работала инициализация* ```rational r(-2, 3);```
* *работала инициализация* ```rational t = r;```
```
class rational {
private:
    long long nom;
    unsigned long long denom;

public:
    rational();         
    rational(long long n);     
    rational(long long n, unsigned long long d);  

    void print() const;
};

rational::rational() : nom(0), denom(1) {}
                                                                   
rational::rational(long long n) : nom(n), denom(1) {}
                                                    
rational::rational(long long n, unsigned long long d) : nom(n), denom(d) {
    if (denom == 0) denom = 1;  
}

void rational::print() const {
    std::cout << nom << "/" << denom << '\n';
}
```
```
#include <iostream>
#include "rational.hpp"

int main() {
    rational a;         
    rational r = 3;     
    rational s(-2, 3); 
    rational t = r;    

    std::cout << "a = "; a.print();
    std::cout << "r = "; r.print();
    std::cout << "s = "; s.print();
    std::cout << "t = "; t.print();

    return 0;
}
```
  ![картинка](06.png)

### Задание 7 **(2)**

*Напишите программу на Python в которой будет определяться
класс* **Point** *с двумя полями* **x** *и* **y**. *Класс должен содержать
конструктор и метод* **__str__** *для создания текстового представления
точки.*

*Напишите программу для проверки работы методов.*

```
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x}; {self.y})'

a = Point(10, -3)
b = Point(5, 6)
print('A =', a)
print('B =', b)
```
![картинка](07.png)

### Задание 8 **(2)**

*Напишите программу на Python в которой будет определяться класс*
**Rectangle** *с двумя полями типа* **Point**. *Точки задают левый верхний
и правый нижний угол прямоугольника. Класс должен содержать
конструктор и метод* **__str__** *для создания текстового представления
прямоугольника.* 

*Напишите программу для проверки работы методов.*
```
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x}; {self.y})'

class Rectangle:
    def __init__(self, top_left, bottom_right):
        self.top_left = top_left
        self.bottom_right = bottom_right

    def __str__(self):
        return f'Rectangle[{self.top_left} .. {self.bottom_right}]'

a = Point(10, -3)
b = Point(5, 6)
print('A =', a)
print('B =', b)
x = Rectangle(Point(10, 0), Point(0, 8))
print(x)
```
![картинка](08.png)


### Задание 9 **(2)**

*Добавьте в класс функцию для вычисления площади
прямоугольника. Функцию следует добавить не в момент
определения класса, а в процессе работы программы.*

*Проверьте работоспособность функции.*

```
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x}; {self.y})'


class Rectangle:
    def __init__(self, topleft, bottomright):
        self.topleft = topleft
        self.bottomright = bottomright

    def __str__(self):
        return f'Rectangle[{self.topleft} .. {self.bottomright}]'


def rectangle_area(self):
    width = abs(self.bottomright.x - self.topleft.x)
    height =abs(self.topleft.y - self.bottomright.y)
    return width*height


Rectangle.area = rectangle_area


if __name__ == '__main__':
    r = Rectangle(Point(1, 10), Point(8, 2))

    print('R =', r)
    print('area =', r.area())
    print('area =', Rectangle.area(r))
```
![картинка](09.png)

### Задание 10 **(2)**

*Добавьте в программу класс* **Segment** *с двумя полями типа*
**Point**. *Точки задают концы отрезка. Класс должен содержать
конструктор, метод* **__str__** *для создания текстового представления
отрезка и метод* **length** *для нахождения длины отрезка.*

*Напишите программу для проверки работы методов.*

*Измените тип ранее созданного объекта класса* **Rectangle** *на* **Segment**.
*Объект должен создаваться с типом* **Rectangle**, *а после изменить тип
на* **Segment**.

```
class Rectangle:
    def __init__(self, top_left, bottom_right):
        self.top_left = top_left
        self.bottom_right = bottom_right

    def __str__(self):
        return f'Rectangle[{self.top_left} .. {self.bottom_right}]'

    def area(self):
        width = abs(self.bottom_right.x - self.top_left.x)
        height = abs(self.top_left.y - self.bottom_right.y)
        return width * height


class Segment:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __str__(self):
        return f'Segment[{self.start} .. {self.end}]'

    def length(self):
        dx = self.end.x - self.start.x
        dy = self.end.y - self.start.y
        return math.sqrt(dx * dx + dy * dy)


if __name__ == '__main__':
    obj = Rectangle(Point(1, 10), Point(8, 2))
 
    print(' ', obj)
    print('  area =', obj.area())           
    obj.__class__ = Segment

    obj.start = obj.top_left
    obj.end = obj.bottom_right
    del obj.top_left
    del obj.bottom_right

   
    print(' ', obj)
    print('  length =', obj.length())      

```

![картинка](10.png)

*Проверьте работу методов до и после изменения типа.*
