class Num:
    def __set_name__(self, owner, name):
        self.key = name
    
    def __get__(self, obj, cls):
        if obj is None:
            return self
        return obj.__dict__.get(self.key, 0)
    
    def __set__(self, obj, value):
        if hasattr(value, 'real'):
            obj.__dict__[self.key] = value
        elif hasattr(value, '__len__'):
            obj.__dict__[self.key] = len(value)

import sys
exec(sys.stdin.read())
