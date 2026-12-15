# Языки программирования
## Лабораторная работа 13

**Основные задания этой работы требуется выполнить на языке С++.**
### Задание 1 **(2)**

*Запишите класс* **box** *с тремя защищенными полями типа с плавающей
точкой:* **length**, **widht**, **height**. *Защищенные поля задаются с использованием ключевого
слова* **protected:**.

*В первой строке файла с определением класса запишите директиву для запрета повторного включения*
```
#pragma once
```
```
#include "box.hpp"

int main() {
    box a(10, 8, 5);
    a.print();
    a.addr();
    std::cout <<" volume = " << a.volume() << std::endl;
    return 0;
}
```
```
#pragma once
#include <iostream>

class box {
protected:
    double lenght;
    double width;
    double height;
public:
    box(double len, double wid, double hei):
	lenght(len), width(wid), height(hei){
    
    }
    double volume();
    void addr();
    void print();
};

double box::volume() {
    return lenght*width*height;
}

void box::addr() {
    std::cout << "&lenght = " << &lenght << std::endl;
    std::cout << "&width = " << &width << std::endl;
    std::cout << "&height = " << &height << std::endl;
}

void box::print() {
    std::cout << "lenght = " << lenght << std::endl;
    std::cout << "width = " << width << std::endl;
    std::cout << "height = " << height << std::endl;
}
```
*Добавьте в класс инициализирующий
конструктор и метод* **volume** *для вычисления объема коробки.*

*Добавьте в класс метод* **addr** *для вывода адреса объекта и адресов всех его полей.*

*Добавьте в класс метод* **print** для вывода размеров коробки.

*Проверьте работу методов.*
то есть доступны в классе и в его наследниках

![картинка](01.png)
### Задание 2 **(2)**

*Запишите класс* **extbox**, *наследующий класс* **box**. *Добавьте в новый класс еще одно поле*
**thickness**. *Добавьте в класс инициализирующий конструктор. Переопределите метод* **volume**,
*чтобы объем коробки считался с учетом толщины.*

*Переопределите методы* **addr** и **print** *так, чтобы они работали со всеми полями класса наследника, но при этом
использовали методы класса предка.*

*Проверьте работу методов.*
![картинка](02.png)

1. при насследовании имя супер класса указано двоеточие
2. добавлено новое поле - толщина **double thickness;**
3. в конструкторе используется конструктор из базового класса
4. переопределены три метода
5. в методах addr и print используются методы базового класса
6. у наследника сохранились поля и методы базового класса и их можно использовать
7. новое поле добавилось после существующих
```
#pragma once
#include "box.hpp"

class extbox : public box {
private:
    double thickness;
public:
    extbox(double len, double wid, double hei, double thick):
	box(len, wid, hei), thickness(thick){
    }
    double volume();
    void addr();
    void print();
};

double extbox::volume() {
    return (lenght - 2*thickness) * (width - 2*thickness) * (height - 2*thickness);
}

void extbox::addr() {
    box::addr();
    std::cout << "&thick = " << &thickness << std::endl;
}

void extbox::print() {
    box::print();
    std::cout << "thick = " << thickness << std::endl;
}
```
```
#include "extbox.hpp"

int main() {
    extbox a(10, 8, 5, 2);
    a.print();
    a.addr();
    std::cout << "volume = " << a.volume() << std::endl;
    std::cout << "box method " << std::endl;
    a.box::print();
    a.box::addr();
    std::cout << a.box::volume() << std::endl;
    return 0;

}
```
### Задание 3 **(2)**

*Создайте по два объекта классов* **box** и **extbox** *на стеке и в куче. Выведите адреса 
самих объектов и адреса их полей. Проверьте работу метода* **volume**.
*Найдите размер объектов. Нарисуйте расположение полей объектов в памяти.*
```
#include "extbox.hpp"

int main() {
    box a(10, 8, 5);
    extbox b(10, 8, 5, 2);
    box *x = new box(10, 8, 5);
    extbox *y = new extbox(10, 8, 5, 2);
    std::cout << "&a = " << &a << std::endl;
    a.addr();
    std::cout << "&b = " << &b << std::endl;
    b.addr();
    std::cout << "&x = " << &x << std::endl;
    x->addr();
    std::cout << "&y = " << &y << std::endl;
    y->addr();
    delete x;
    delete y;
    return 0;
}
```
```

```

*В отчет запишите выводы.*
* адрес объекта совпадает с адресом первого поля
* x и y указатели лежат на стеке, объекты находятся в куче
* шаг между полями 8 байт

![картинка](03.png)
![картинка](033.png)

### Задание 4 **(2)**

*Измените создание одного из объектов* **extbox** *так, чтобы он создавался в куче в куче через указатель на* **box**.
```
box *y = new extbox(10, 6, 3, 1);
```
*Найдите объемы коробок, используя метод* **volume**. *Проверьте, какие из методов были вызваны.*

*Как компилятор определяет из какого класса следует вызвать метод?*
* действует статическое связывание компилятор выбирает метод по типу выражения/указателя

```
#include "extbox.hpp"
#include <iostream>

int main() {
    box    a(10, 8, 5);            
    extbox b(10, 8, 5, 1); 
    box   *x = new box(10, 8, 5);       
    box   *y = new extbox(10, 6, 3, 1);  

    std::cout << "a.volume()  = "; std::cout << a.volume()  << std::endl;
    std::cout << "b.volume()  = "; std::cout << b.volume()  << std::endl;
    std::cout << "x->volume() = "; std::cout << x->volume() << std::endl;
    std::cout << "y->volume() = "; std::cout << y->volume() << std::endl;

    extbox *e = static_cast<extbox*>(y);
    std::cout << "e->volume() = "; std::cout << e->volume() << std::endl;

    delete x;
    delete y;
    return 0;
}
```
![картинка](04.png)
  
*В отчет запишите выводы.*
* в куче создаётся объект extbox, но выражение y имеет тип box*
* комп-р определяет класс метода по типу выражения
* volume не виртуален поэтому вызов y->volume() разрешается компилятором статически по типу указателя

### Задание 5 **(2)**

*Измените класс* **box** *из предыдущего задания, сделав метод* **volume** *виртуальным.*

* *Проверьте, как изменились адреса объектов* **box** и **extbox** *и адреса их полей. 
Изменился ли размер объектов?*

* *Нарисуйте расположение полей объектов в памяти.*

* *Проверьте изменился ли вызываемый метод* **volume**.

  ![картинка](05.png)
  ![картинка](055.png)

```
#pragma once
#include <iostream>

class box {
protected:
    double lenght;
    double width;
    double height;
public:
    box(double len, double wid, double hei)
        : lenght(len), width(wid), height(hei) {}

    virtual ~box() = default;    
    virtual double volume();     
    void addr();
    void print();
};

double box::volume() {
    std::cout << "[box::volume] ";
    return lenght * width * height;
}

void box::addr() {
    std::cout << "&object(this) = " << this << std::endl;
    std::cout << "&lenght = " << &lenght << std::endl;
    std::cout << "&width  = " << &width  << std::endl;
    std::cout << "&height = " << &height << std::endl;
}

void box::print() {
    std::cout << "lenght = " << lenght << std::endl;
    std::cout << "width  = " << width  << std::endl;
    std::cout << "height = " << height << std::endl;
}
```
```
#pragma once
#include "box.hpp"

class extbox : public box {
protected:
    double thick;
public:
    extbox(double len, double wid, double hei, double th)
        : box(len, wid, hei), thick(th) {}

    double volume() override;
    void addr();
    void print();
};

double extbox::volume() {
    std::cout << "[extbox::volume] ";
    double l = lenght - 2 * thick;
    double w = width  - 2 * thick;
    double h = height - 2 * thick;
    if (l <= 0 || w <= 0 || h <= 0) return 0;
    return l * w * h;
}

void extbox::addr() {
    box::addr();
    std::cout << "&thick  = " << &thick << std::endl;
}

void extbox::print() {
    box::print();
    std::cout << "thick  = " << thick << std::endl;
}
```
```
#include "extbox.hpp"
#include <iostream>

int main() {
    std::cout << "sizeof(box)    = " << sizeof(box)    << std::endl;
    std::cout << "sizeof(extbox) = " << sizeof(extbox) << std::endl << std::endl;

    box    a(10, 8, 5);
    extbox b(10, 8, 5, 1);

    box   *x = new box(10, 8, 5);
    box   *y = new extbox(10, 6, 3, 1);  
                                           
    a.addr();
    std::cout << "a.volume()  = " << a.volume()  << "\n\n";
                                            
    b.addr();
    std::cout << "b.volume()  = " << b.volume()  << "\n\n";
                                          
    x->addr();
    std::cout << "x->volume() = " << x->volume() << "\n\n";

    y->addr();
    std::cout << "y->volume() = " << y->volume() << "\n\n";

    extbox *e = static_cast<extbox*>(y);
    e->addr();
    std::cout << "e->volume() = " << e->volume() << "\n\n";

    y->print();

    delete x;
    delete y;
    return 0;
}
```


*В отчет запишите выводы.*

1. вызывается метод базового класса
2. выбор вызываемого метода вызываютмя по типу указателя
3. Адреса полей сместились
4. Размеры объектов увеличились на 8 байт
5. выбор метода без virtual это статическое связывание по типу указателя
6. выбор метода с virtual эьо динамическое связывание по реальному типу объекта

### Задание 6 **(3)**

*Напишите программу, в которой будет создаваться вектор из 8 объектов классов* **box** и **extbox**. 
*В векторе должны храниться указатели на объекты различных классов. Далее требуется упорядочить коробки
в векторе по возрастанию их объема.* *После сортировки программа должна выводить размеры коробок.*

```
#include "extbox.hpp"
#include <iostream>
#include <vector>
#include <algorithm>
                                                          
bool by_volume(const box* lhs, const box* rhs) {
    return lhs->volume() < rhs->volume();
}

int main() {
    std::vector<box*> boxes;
    boxes.push_back(new box(2, 3, 4));          
    boxes.push_back(new extbox(10, 6, 3, 1));   
    boxes.push_back(new box(5, 5, 5));          
    boxes.push_back(new extbox(10, 8, 5, 1));   
    boxes.push_back(new box(1, 2, 3));          
    boxes.push_back(new extbox(6, 4, 4, 1));    
    boxes.push_back(new box(10, 10, 1));        
    boxes.push_back(new extbox(12, 12, 12, 2)); 

    for (const box* b : boxes) {
        std::cout << "volume = " << b->volume() << "\n";
        b->print();
        std::cout << "---\n";
    }

    std::sort(boxes.begin(), boxes.end(), by_volume);

    for (const box* b : boxes) {
        std::cout << "volume = " << b->volume() << "\n";
        b->print();
        std::cout << "---\n";
    }
    for (box* b : boxes)
        delete b;

    return 0;
}
```
![картинка](06.png)
![картинка](066.png)


### Задание 7 **(4)**

*Запишите класс* **contents** *с полями* **price** и
**fragility**. *Добавьте в класс инициализирующий конструктор и виртуальный метод* **delivery_price**. *Реализация 
метода может быть произвольной, но при этом она должна разумно следовать из названия.*
*Добавьте метод* **addr**, *работающий как в предыдущих заданиях*.

* *Создайте класс* **package**, *унаследовав его от классов* **extbox** и **contents**.
*Добавьте в класс инициализирующий конструктор.*
*Переопределите метод* **delivery_price**, *чтобы учесть размеры коробки.*
*Переопределите метод* **addr**, *чтобы он выводил все адреса полей посылки.*

* *Создайте объект класса* **package** *в куче и на стеке. Выведите адреса полей.
Найдите размер объекта. Нарисуйте расположение полей объекта в памяти.*

* *Создайте три указателя типа* **box**, **extbox**, **contents** *и присвойте им
указатель на созданный объект типа* **package**. *Выведите адреса, хранящиеся в указателях.*

* *Поясните, какие сложности могут возникнуть с реализацией множественного наследования в эффективном компилируемом языке, таком как С++*

```
#pragma once
#include <iostream>

class contents {
protected:
    double price;      
    double fragility; 
public:
    contents(double pr, double fr)
        : price(pr), fragility(fr) {}

    virtual ~contents() = default;

    virtual double delivery_price() {
        return price * 0.05 * (1.0 + fragility);
    }

    virtual void addr() {
        std::cout << "&contents::price     = " << &price     << std::endl;
        std::cout << "&contents::fragility = " << &fragility << std::endl;
    }
};
```
```
#pragma once
#include "extbox.hpp"
#include "contents.hpp"

class package : public extbox, public contents {
public:
    package(double len, double wid, double hei, double th,
            double pr, double fr)
        : extbox(len, wid, hei, th), contents(pr, fr) {}

    double delivery_price() override {
        double vol = volume();
        double base = contents::delivery_price();
        return base + vol * 0.01 * (1.0 + fragility);
    }

    void addr() override {
        std::cout << "&package (this)       = " << this << std::endl;

        std::cout << "&package::lenght      = " << &lenght << std::endl;
        std::cout << "&package::width       = " << &width  << std::endl;
        std::cout << "&package::height      = " << &height << std::endl;
        std::cout << "&package::thick       = " << &thick  << std::endl;

        std::cout << "&package::price       = " << &price     << std::endl;
        std::cout << "&package::fragility   = " << &fragility << std::endl;
    }
};
```

```
#include "package.hpp"
#include <iostream>

int main() {
    std::cout << "sizeof(box)     = " << sizeof(box)     << std::endl;
    std::cout << "sizeof(extbox)  = " << sizeof(extbox)  << std::endl;
    std::cout << "sizeof(contents)= " << sizeof(contents)<< std::endl;
    std::cout << "sizeof(package) = " << sizeof(package) << std::endl << std::endl;

    package p_stack(10, 8, 5, 1, 100.0, 0.5);
    p_stack.addr();
    std::cout << "volume = " << p_stack.volume() << std::endl;
    std::cout << "delivery_price = " << p_stack.delivery_price() << std::endl;

    package* p_heap = new package(10, 8, 5, 1, 100.0, 0.5);
    p_heap->addr();
    std::cout << "volume = " << p_heap->volume() << std::endl;
    std::cout << "delivery_price = " << p_heap->delivery_price() << std::endl;

    box*      pb = p_heap;
    extbox*   pe = p_heap;
    contents* pc = p_heap;

    std::cout << "box*      pb = " << pb << std::endl;
    std::cout << "extbox*   pe = " << pe << std::endl;
    std::cout << "contents* pc = " << pc << std::endl;
    std::cout << "package*  p_heap = " << p_heap << std::endl;

    delete p_heap;
    return 0;
}
```

*В отчет запишите выводы.*
![картинка](07.png)
![картинка](077.png)

* объект содержит два подобъекта базовых классов, расположенных в порядке объявления
* hазмер package больше суммы extbox и contents
* box* и extbox* на package совпадают по значению с адресом объекта
* сложности множественного наследования: коррекция указателей, дублирование базового класса, несколько vptr

### Задание 8 **(3)**

*Напишите программу, в которой объявите вектор из указателей типа* **box**. *Создайте несколько объектов разных типов*
**box**, **extbox**, **package** *и занесите указатели на них в вектор.
Напишите программу, которая найдет количество объектов каждого из типов в векторе.*

```
#include "package.hpp"
#include <iostream>
#include <vector>

int main() {
    std::vector<box*> objects;

    objects.push_back(new box(2, 3, 4));
    objects.push_back(new box(5, 5, 5));
    objects.push_back(new extbox(10, 8, 5, 1));
    objects.push_back(new extbox(6, 4, 4, 1));
    objects.push_back(new package(10, 8, 5, 1, 100.0, 0.5));
    objects.push_back(new package(12, 12, 12, 2, 200.0, 0.8));
    objects.push_back(new box(1, 2, 3));

    int cnt_box = 0;
    int cnt_extbox = 0;
    int cnt_package = 0;

    for (box* b : objects) {
        if (dynamic_cast<package*>(b)) {
            ++cnt_package;
        } else if (dynamic_cast<extbox*>(b)) {
            ++cnt_extbox;
        } else {
            ++cnt_box;
        }
    }

    std::cout << "Всего объектов: " << objects.size() << std::endl;
    std::cout << "box     : " << cnt_box     << std::endl;
    std::cout << "extbox  : " << cnt_extbox  << std::endl;
    std::cout << "package : " << cnt_package << std::endl;

    for (box* b : objects)
        delete b;

    return 0;
}
```
![картинка](08.png)

*В отчет запишите пояснения к работе программы.*

* объявлен std::vector<box*> эио вектор указателей на базовый класс и в него помещаются указатели на объекты box, extbox,package
* dynamic_cast<package*>(b) возвращает ненулевой указатель, если объект имеет тип package
* package наследует extbox, поэтому объект package является также и extbox\
* цикл по вектору увеличивает один из трёх счётчиков в зависимости от реального типа объекта
* delete b для каждого указателя освобождение памяти
