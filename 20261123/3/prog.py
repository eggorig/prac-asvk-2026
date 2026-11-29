class Vowel:
    __slots__ = ('a', 'e', 'i', 'o', 'u', 'y')
    answer = 42

    def __init__(self, **kwargs):
        for key, val in kwargs.items():
            setattr(self, key, val)
    
    def __str__(self):
        res = []
        for key in self.__slots__:
            if hasattr(self, key):
                res.append(f"{key}: {getattr(self, key)}")
        return ', '.join(res)

    @property
    def full(self):
        return all(hasattr(self, key) for key in self.__slots__)
    
    @full.setter
    def full(self, val):
        pass

import sys
exec(sys.stdin.read())
