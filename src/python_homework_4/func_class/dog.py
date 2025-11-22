"""Модуль предоставляет класс Dog."""

from .animal import Animal
from .core import (
    call_method,
    call_static_method,
    get,
    get_static,
    make_class,
    set_method,
    set_static,
    set_static_method,
)

#Создаём класс Dog с наследованием от Animal
Dog = make_class([Animal])

#Статические атрибуты
#Счетчик дней без погрызенной мебели
set_static(Dog, 'no_furniture_chew_days', 0)
set_static(Dog, 'is_furn_chew_today', False)
#Счетчик дней когда собака не кушала еду собственного производства
set_static(Dog, 'days_without_self_made_food', 0)
set_static(Dog, 'is_self_made_food_today', False)

#Статические методы 
def inc_furniture_chew_counter():
    """Увеличение счетчика дней без погрызанной мебели на 1."""
    counter = get_static(Dog, 'no_furniture_chew_days')
    set_static(Dog, 'no_furniture_chew_days', counter + 1)
set_static_method(Dog, 'inc_furniture_chew_counter', inc_furniture_chew_counter)
def reset_furniture_chew_counter():
    """Обнуление счетчика дней без погрызанной мебели."""
    set_static(Dog, 'no_furniture_chew_days', 0)
set_static_method(Dog, 'reset_furniture_chew_counter', reset_furniture_chew_counter)

def inc_self_made_food_counter():
    """Увеличение счетчика дней, когда собаки не кушали еду собственного производства."""
    counter = get_static(Dog, 'days_without_self_made_food')
    set_static(Dog, 'days_without_self_made_food', counter + 1)
set_static_method(Dog, 'inc_self_made_food_counter', inc_self_made_food_counter)
def reset_self_made_food_counter():
    """Обнуление счетчика дней, когда собаки не кушали еду собственного производства."""
    set_static(Dog, 'days_without_self_made_food', 0)
set_static_method(Dog, 'reset_self_made_food_counter', reset_self_made_food_counter)

def finish_day():
    """Проверка выполненных дел и завершение дня."""
    #Проверка мебели
    if get_static(Dog, 'is_furn_chew_today'):
        call_static_method(Dog, 'reset_furniture_chew_counter')
    else:
        call_static_method(Dog, 'inc_furniture_chew_counter')
    #Проверка еды
    if get_static(Dog, 'is_self_made_food_today'):
        call_static_method(Dog, 'reset_self_made_food_counter')
    else:
        call_static_method(Dog, 'inc_self_made_food_counter')
    set_static(Dog, 'is_furn_chew_today', False)
    set_static(Dog, 'is_self_made_food_today', False)
set_static_method(Dog, 'finish_day', finish_day)

def print_counters():
    """Вывод статистики класса."""
    print(f'Собачий класс: количество дней без погрызенной мебели: {get_static(Dog, 'no_furniture_chew_days')},', 
        f'количество дней без еды собственного производства: {get_static(Dog, 'days_without_self_made_food')}')
set_static_method(Dog, 'print_counters', print_counters)

#Метод для инициализации объекта
def init(self, name, age):
    """Инициализация объекта."""
    super_init = get(Animal, '__init__')
    if super_init:
        super_init(self, name, age)
    #Увеличиваем счетик объектов Dog
    call_static_method(Dog, 'inc_instance_counter')
set_method(Dog, '__init__', init)

def chew_furniture(self):
    """Если собачке не лениво, она погрызет мебель."""
    if not call_method(self, 'is_lazy_today'):
        set_static(Dog, 'is_furn_chew_today', True)
        print(f'{self['state']['name']} грызет мебель')
set_method(Dog, 'chew_furniture', chew_furniture)

def eat_self_made_food(self):
    """Если собачке не лениво, она покушает еду собственного производства."""
    if not call_method(self, 'is_lazy_today'):
        set_static(Dog, 'is_self_made_food_today', True)
        print(f'{self['state']['name']} кушает еду собственного производства')
set_method(Dog, 'eat_self_made_food', eat_self_made_food)

def do_daily_stuff(self):
    """Выполнение повседневных дел."""
    #1. Кушаем еду
    call_method(self, 'eat_self_made_food')
    #2. Грызем мебель
    call_method(self, 'chew_furniture')
#Переопределяем метод для do_daily_stuff
set_method(Dog, 'do_daily_stuff', do_daily_stuff)