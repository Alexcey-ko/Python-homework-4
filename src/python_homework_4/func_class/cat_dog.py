"""Модуль предоставляет класс CatDog."""

from .cat import Cat
from .core import (
    call_method,
    call_static_method,
    get_static,
    make_class,
    set_method,
    set_static,
    set_static_method,
)
from .dog import Dog

#Создаём класс CatDog с наследованием от Cat и Dog
CatDog = make_class([Cat, Dog])

#Статические методы
def finish_day():
    """Проверка выполненных дел и завершение дня."""
    #Проверка ночных тыгыдыков
    if get_static(CatDog, 'is_tgdk_today'):
        call_static_method(CatDog, 'reset_tgdk_counter')
    else:
        call_static_method(CatDog, 'inc_tgdk_counter')
    #Проверка скинутых кружен
    if get_static(CatDog, 'is_mug_drop_today'):
        call_static_method(CatDog, 'reset_mug_drop_counter')
    else:
        call_static_method(CatDog, 'inc_mug_drop_counter')
    #Проверка мебели
    if get_static(CatDog, 'is_furn_chew_today'):
        call_static_method(CatDog, 'reset_furniture_chew_counter')
    else:
        call_static_method(CatDog, 'inc_furniture_chew_counter')
    #Проверка еды
    if get_static(CatDog, 'is_self_made_food_today'):
        call_static_method(CatDog, 'reset_self_made_food_counter')
    else:
        call_static_method(CatDog, 'inc_self_made_food_counter')
    set_static(CatDog, 'is_tgdk_today', False)
    set_static(CatDog, 'is_mug_drop_today', False)
    set_static(CatDog, 'is_furn_chew_today', False)
    set_static(CatDog, 'is_self_made_food_today', False)
set_static_method(CatDog, 'finish_day', finish_day)

def print_counters():
    """Вывод статистики класса."""
    print(f'Котопёсий класс: количество ночей без тыгыдыков: {get_static(CatDog, 'days_without_night_tgdk')},', 
        f'количество дней без скинутых кружек: {get_static(CatDog, 'days_without_mug_drop')}',
        f'количество дней без погрызенной мебели: {get_static(CatDog, 'no_furniture_chew_days')},', 
        f'количество дней без еды собственного производства: {get_static(CatDog, 'days_without_self_made_food')}')
set_static_method(CatDog, 'print_counters', print_counters)

def do_night_tgdk(self):
    """Если котопсу не лениво, ночью он делает тыгыдык."""
    if not call_method(self, 'is_lazy_today'):
        set_static(CatDog, 'is_tgdk_today', True)
        print(f'{self['state']['name']} делает ночной тыгыдк')
set_method(CatDog, 'do_night_tgdk', do_night_tgdk)

def do_mug_drop(self):
    """Если котопсу не лениво, ночью он делает тыгыдык."""
    if not call_method(self, 'is_lazy_today'):
        set_static(CatDog, 'is_mug_drop_today', True)
        print(f'{self['state']['name']} скидывает кружку со стола')
set_method(CatDog, 'do_mug_drop', do_mug_drop)

def chew_furniture(self):
    """Если котопсу не лениво, он погрызет мебель."""
    if not call_method(self, 'is_lazy_today'):
        set_static(CatDog, 'is_furn_chew_today', True)
        print(f'{self['state']['name']} грызет мебель')
set_method(CatDog, 'chew_furniture', chew_furniture)

def eat_self_made_food(self):
    """Если котопсу не лениво, он покушает еду собственного производства."""
    if not call_method(self, 'is_lazy_today'):
        set_static(CatDog, 'is_self_made_food_today', True)
        print(f'{self['state']['name']} кушает еду собственного производства')
set_method(CatDog, 'eat_self_made_food', eat_self_made_food)

#Методы класса
def do_daily_stuff(self):
    """Выполнение повседневных дел."""
    #1. Скидывание кружек со стола
    call_method(self, 'do_mug_drop')
    #2. Ночной тыгыдк
    call_method(self, 'do_night_tgdk')
    #3. Кушаем еду
    call_method(self, 'eat_self_made_food')
    #4. Грызем мебель
    call_method(self, 'chew_furniture')
#Переопределяем метод для do_daily_stuff
set_method(CatDog, 'do_daily_stuff', do_daily_stuff)