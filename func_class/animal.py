import random
from .core import make_class, set_static, set_static_method, get_static, set_method, call_static_method

#Создаём класс Animal
Animal = make_class()
#По сути, на этом этапе класс Animal готов к использованию, но в нём нету НИ ЧЕ ГО.
#Т.е. make_class создает пустой класс. Теперь ему нужно добавить атрибуты и методы.

#Статические атрибуты
set_static(Animal, 'instance_counter', 0)
#Статические методы
#Создаем функцию 
def inc_instance_counter():
    counter = get_static(Animal, 'instance_counter')
    set_static(Animal, 'instance_counter', counter + 1)
#И добавляем её в класс
set_static_method(Animal, 'inc_instance_counter', inc_instance_counter)

#Методы объектов - по сути статические методы, которые будут принимать первым агрументов объект
#Для вызова есть функция call_method

#Метод для инициализации объекта
def __init__(self, name, age):
    #Увеличиваем счетик объектов Animal
    call_static_method(Animal, 'inc_instance_counter')
    #Public атрибуты без _
    self['state']['name'] = name
    #Protected атрибуты с одним _
    self['state']['_age'] = age
set_method(Animal, '__init__', __init__)

#Метод для вывода стостояния
def info(self):
    """Вывод информации об объекте"""
    print(self['state']['name'], self['state']['_age'])
set_method(Animal, 'info', info)

def is_lazy_today(self):
    """Определение состояния ленивости животинки"""
    return random.randint(0,1)
set_method(Animal, 'is_lazy_today', is_lazy_today)

#Метод для выполнения повседневных дел
def do_daily_stuff(self):
    ...
set_method(Animal, 'do_daily_stuff', do_daily_stuff)