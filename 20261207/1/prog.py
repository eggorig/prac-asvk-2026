class dump(type):
    def __new__(metacls, name, par, namespace):
        def dec(key, func):
            def wrap(self, *args, **kwargs):
                print(f"{key}: {args}, {kwargs}")
                return func(self, *args, **kwargs)
            return wrap

        for key, val in namespace.items():
            if callable(val):
                namespace[key] = dec(key, val)

        return super().__new__(metacls, name, par, namespace)

import sys
exec(sys.stdin.read())
