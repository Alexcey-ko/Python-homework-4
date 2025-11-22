"""2. Реализация принципов ООП с помощью функционального подхода."""

from func_class import Cat, CatDog, Dog, call_method, call_static_method

#Создаем объекты
cat1 = Cat['create']('Рыжий демон', 1)
cat2 = Cat['create']('Мурка', 3)
dog1 = Dog['create']('Рекс', 2)
catdog = CatDog['create']('МурГав', 2)
classes = [Cat, Dog, CatDog]
pets = [cat1, cat2, dog1, catdog]

#Вывод информации о питомцах
for pet in pets:
    call_method(pet, 'info')

#Проживаем дни
print('Чтобы прожить первый день нажмите Enter')
try:
    while (not input()):
        for pet in pets:
            call_method(pet, 'do_daily_stuff')

        for cls in classes:
            call_static_method(cls, 'finish_day')
            call_static_method(cls, 'print_counters')

        print('Чтобы прожить очередной день нажмите Enter. Для завершения - Ctrl+C или введите любой текст.')
except KeyboardInterrupt:
    ...