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

#Создаём класс Cat с наследованием от Animal
Cat = make_class([Animal])

#Статические атрибуты
#Счетчик ночных тыгыдыков
set_static(Cat, 'days_without_night_tgdk', 0)
set_static(Cat, 'is_tgdk_today', False)
#Счетчик дней без скидывания кружек со стола
set_static(Cat, 'days_without_mug_drop', 0)
set_static(Cat, 'is_mug_drop_today', False)

#Статические методы 
def inc_tgdk_counter():
    """Увеличение счетчика ночней без тыгыдыков на 1."""
    counter = get_static(Cat, 'days_without_night_tgdk')
    set_static(Cat, 'days_without_night_tgdk', counter + 1)
set_static_method(Cat, 'inc_tgdk_counter', inc_tgdk_counter)
def reset_tgdk_counter():
    """Обнуление счетчика ночей без тыгыдыков."""
    set_static(Cat, 'days_without_night_tgdk', 0)
set_static_method(Cat, 'reset_tgdk_counter', reset_tgdk_counter)

def inc_mug_drop_counter():
    """Увеличение счетчика дней, когда коты не скидывали кружки со стола на 1."""
    counter = get_static(Cat, 'days_without_mug_drop')
    set_static(Cat, 'days_without_mug_drop', counter + 1)
set_static_method(Cat, 'inc_mug_drop_counter', inc_mug_drop_counter)
def reset_mug_drop_counter():
    """Обнуление счетчика дней, когда коты не скидывали кружки со стола."""
    set_static(Cat, 'days_without_mug_drop', 0)
set_static_method(Cat, 'reset_mug_drop_counter', reset_mug_drop_counter)

def finish_day():
    """Проверка выполненных дел и завершение дня."""
    #Проверка ночных тыгыдыков
    if get_static(Cat, 'is_tgdk_today'):
        call_static_method(Cat, 'reset_tgdk_counter')
    else:
        call_static_method(Cat, 'inc_tgdk_counter')
    #Проверка скинутых кружен
    if get_static(Cat, 'is_mug_drop_today'):
        call_static_method(Cat, 'reset_mug_drop_counter')
    else:
        call_static_method(Cat, 'inc_mug_drop_counter')
    set_static(Cat, 'is_tgdk_today', False)
    set_static(Cat, 'is_mug_drop_today', False)
set_static_method(Cat, 'finish_day', finish_day)

def print_counters():
    """Вывод статистики класса."""
    print(f'Кошачий класс: количество ночей без тыгыдыков: {get_static(Cat, 'days_without_night_tgdk')},', 
        f'количество дней без скинутых кружек: {get_static(Cat, 'days_without_mug_drop')}')
set_static_method(Cat, 'print_counters', print_counters)

#Метод для инициализации объекта
def init(self, name, age):
    """Инициализация объекта."""
    super_init = get(Animal, '__init__')
    if super_init:
        super_init(self, name, age)
    #Увеличиваем счетик объектов Cat
    call_static_method(Cat, 'inc_instance_counter')
set_method(Cat, '__init__', init)

def do_night_tgdk(self):
    """Если коту не лениво, ночью он делает тыгыдык."""
    if not call_method(self, 'is_lazy_today'):
        set_static(Cat, 'is_tgdk_today', True)
        print(f'{self['state']['name']} делает ночной тыгыдк')
set_method(Cat, 'do_night_tgdk', do_night_tgdk)

def do_mug_drop(self):
    """Если коту не лениво, ночью он делает тыгыдык."""
    if not call_method(self, 'is_lazy_today'):
        set_static(Cat, 'is_mug_drop_today', True)
        print(f'{self['state']['name']} скидывает кружку со стола')
set_method(Cat, 'do_mug_drop', do_mug_drop)

def do_daily_stuff(self):
    """Выполнение повседневных дел."""
    #1. Скидывание кружек со стола
    call_method(self, 'do_mug_drop')
    #2. Ночной тыгыдк
    call_method(self, 'do_night_tgdk')
#Переопределяем метод для do_daily_stuff
set_method(Cat, 'do_daily_stuff', do_daily_stuff)

