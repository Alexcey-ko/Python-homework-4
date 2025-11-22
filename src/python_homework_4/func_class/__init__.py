from .cat import Cat
from .cat_dog import CatDog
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
from .dog import Dog

__all__ = [ 'get', 
            'set_method', 
            'call_method', 
            'get_static', 
            'set_static', 
            'set_static_method', 
            'call_static_method', 
            'make_class',
            'Cat',
            'Dog',
            'CatDog' ]