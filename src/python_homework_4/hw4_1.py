"""1. Задания на функции. Действия над словами в тексте."""

import random
import string


def get_action(action:string):
    """Получение функции, выполняющей действие в соответствии с названием.

    Args:
        action (string): название действия

    Returns:
        function: функция, реализующая действие
    """
    match action:
        case 'upper':
            return lambda s: s.upper()
        case 'reverse':
            return lambda s: s[::-1]
        case 'double':
            return lambda s: s * 2
        case 'del_digits':
            return lambda s: ''.join(filter(lambda c: not c.isdigit(), str))
        case 'del_even':
            return lambda s: s[1::2]
        case 'replace':
            return lambda s: ''.join(map(lambda c: 'Python' if c.isdigit() else c, str))
        case _:
            return lambda s: s

def apply_action(action:string, s:string) -> string:
    """Выполнение действия action над строкой s.

    Args:
        action (string): название действия
        s (string): строка, к которой применяется действие

    Returns:
        string: строка - результат выполнения действия
    """
    print(f'Применяем к слову {s} действие {action}')

    match action:
        case 'upper':
            s = s.upper()
        case 'reverse':
            s = s[::-1]
        case 'double':
            s = s * 2
        case 'del_digits':
            s = ''.join(filter(lambda c: not c.isdigit(), s))
        case 'del_even':
            s = s[1::2]
        case 'replace':
            s = ''.join(('Python' if c.isdigit() else c for c in s))
        case _:
            print('Неизвестное действие.')

    print(f'Результат: {s}')

    return s

def split_and_map_words(text:string, n_word:int, actions:tuple ):
    """Обработка набора символов.

    Функция делит текст на слова, вставляя (n_word - 1) пробелов случайным образом
    и циклично выполняет действия из actions над каждым словом. 

    Args:
        text (string): исходный текст
        n_word (int): количество слов
        actions (tuple): кортеж действий
    """
    #Количество слов не должно быть отрицательным, нулевым
    #и не должно превышать количества символов в тексте
    if n_word <= 0 or n_word >= len(text):
        return
    
    #Индексы для разбиения текста на слова
    split_positions = sorted(random.sample(range(len(text) - 1), n_word - 1))

    #Формирование списка слов
    words = []
    for i in range(len(split_positions) + 1):
        start_pos = 0 if not i else split_positions[i - 1]
        end_pos = len(text) if i == len(split_positions) else split_positions[i]
        words.append(text[start_pos:end_pos])

    #Применение действия action над словами из words и формирование
    #строки - результата, путем объединения обработанных слов, разделенных пробелом
    #Вариант 1: функция get_action возвращает функцию и мы сразу применяем её к слову
    #return ' '.join(list(map(lambda index, value: get_action(actions[index % len(actions)])(value), range(len(words)), words)))
    #Вариант 2: функция apply_action применяет действие action к слову и возвращает обработанное слово
    return ' '.join(list(map(lambda index, value: apply_action(actions[index % len(actions)], value), range(len(words)), words)))

#Константы
N = 100 
N_WORD = 10 
ACTIONS = ('upper', 'reverse', 'double', 'del_digits', 'del_even', 'replace') 

#Генерация случайного текста
text = ''.join([random.choice(string.ascii_letters + string.digits) for i in range(N)])

print(f'Исходный текст:\n{text}')
print(f'Обработанный текст:\n{split_and_map_words(text, N_WORD, ACTIONS)}')