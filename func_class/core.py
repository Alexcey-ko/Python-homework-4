"""Модуль предоставляет набор функций для создания и работы с функциональными классами"""

#Поиск атрибута в объекте и в методах класса объекта/родительских классах
def get(obj, key, err=True):
    """Поиск ключа в состоянии объекта и в методах класса/родителей класса"""    
    #Здесь нужна проверка 'state', 'class', 'methods', т.к. мы будем искать
    #сначала поля в объекте, затем методы в классе объекта, затем методы
    #в родителях класса объекта

    #Ищем сначала в атрибутах класса
    if 'state' in obj:
        if key in obj['state']:
            return obj['state'][key]
    #Затем в методах класса
    if 'class' in obj:
        if key in obj['class']['methods']:
            return obj['class']['methods'][key]
    #Затем в методах самого объекта
    if 'methods' in obj: 
        if key in obj['methods']:
            return obj['methods'][key]
    #Если не нашли в самом классе, ищем в родительских классах    
    if 'class' in obj and 'parents' in obj['class'] and obj['class']['parents'] is not None:
        for parent in obj['class']['parents']:
            try:
                return get(parent, key)
            except KeyError:
                continue
    #Ищем в родительских для родителей классах
    if 'parents' in obj and obj['parents'] is not None:
        for parent in obj['parents']:
            try:
                return get(parent, key)
            except KeyError:
                continue
    raise KeyError(key)

def set_method(cls, key, fn):
    """Добавление метода в класс"""
    cls['methods'][key] = fn

#Вызов метода объекта по названию. Здесь будет происходить поиск метода в классе
#и в родительских классах в порядке, как указан при наследовании
def call_method(obj, name, *args, **kwargs):
    """Вызов метода класса"""
    method = get(obj, name)
    return method(obj, *args, **kwargs)

#Отдельная аналогичная функция для статических атрибутов
def get_static(cls, key):
    """Поиск ключа в статических атрибутах/методах класса/родителей класса"""  
    #Здесь проверка 'state' и 'methods' не нужна, т.к. мы будем искать
    #в статике класса, затем в статике классов родителей, т.е.
    #изначально передаем класса и родители тоже являются классами

    #Ищем сначала в атрибутах класса
    if key in cls['static']['state']:
        return cls['static']['state'][key]
    #Затем в методах класса
    if key in cls['static']['methods']:
        return cls['static']['methods'][key]
    #Если не нашли в самом классе, ищем в родительских классах    
    if 'parents' in cls and cls['parents'] is not None:
        for parent in cls['parents']:
            try:
                return get_static(parent, key)
            except KeyError:
                continue
    raise KeyError(key)

def set_static(cls, key, value):
    """Добавление статического атрибута в класс"""
    cls['static']['state'][key] = value

def set_static_method(cls, key, fn):
    """Добавление статического метода в класс"""
    cls['static']['methods'][key] = fn

#Тоже самое только для статических методов
def call_static_method(cls, name, *args, **kwargs):
    """Вызов статического метода класса"""
    method = get_static(cls, name)
    return method(*args, **kwargs)

#Создание класса как 
def make_class(parents=None):
    """Создаёт класс с множественным наследованием"""
    if parents is None:
        parents = []
    cls = {
        'parents': parents,
        'static': {
            'state': {},
            'methods': {}
        },
        'methods': {}
    }
    def constructor(*args, **kwargs):
        #Создаем пустой объект с сылкой на клас
        instance = {
            'class': cls,
            'state': {}
        }

        #Вызов метода __init__, если существует
        try:
            call_method(instance, '__init__', *args, **kwargs)
        except KeyError:
            pass

        return instance
    
    cls['create'] = constructor
    return cls