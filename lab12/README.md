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
    return 2 * (length * width + lenght * height + width * height);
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
* методы не храняться внутри объекта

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

### Задание 5 **(2)**

*Напишите программу, которая продемонстрирует разницу между
присваиванием* ```x=y``` *и* ```*x=*y```.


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
	return '(' + str(self.x) + '; ' + str(self.y) + ')'

a = Point(10, -3)
b = Point(5, 6)
print('A = ', a)
print('B = ', b)
```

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
		return '(' + str(self.x) + '; ' + str(self.y) + ')'

class Rectangle:
	def __init__(self, tl, rd):
		self.topleft = tl
		self.rightdown = rd
	def __str__(self):
		return '|'+str(self.topleft)+'-'+str(self.rightdown)+'|'

a = Point(10, -3)
b = Point(5, 6)
print(a.__dict__)
print(b.__dict__)
print(a.__class__)
print(b.__class__)
print('A = ', a)
print('B = ', b)
x = Rectangle(Point(10,0), Point(0,8))
print(x)
```

### Задание 9 **(2)**

*Добавьте в класс функцию для вычисления площади
прямоугольника. Функцию следует добавить не в момент
определения класса, а в процессе работы программы.*

*Проверьте работоспособность функции.*

### Задание 10 **(2)**

*Добавьте в программу класс* **Segment** *с двумя полями типа*
**Point**. *Точки задают концы отрезка. Класс должен содержать
конструктор, метод* **__str__** *для создания текстового представления
отрезка и метод* **length** *для нахождения длины отрезка.*

*Напишите программу для проверки работы методов.*

*Измените тип ранее созданного объекта класса* **Rectangle** *на* **Segment**.
*Объект должен создаваться с типом* **Rectangle**, *а после изменить тип
на* **Segment**.

*Проверьте работу методов до и после изменения типа.*
