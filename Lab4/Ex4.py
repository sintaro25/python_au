import random


def retry(max_attempts):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(max_attempts):
                try:
                    result = func(*args, **kwargs)
                    return result
                except Exception as e:
                    error = e
            return error
        return wrapper
    return decorator


def debug(func):
    def wrapper(*args, **kwargs):
        print(f'Вызов: {func.__name__}({', '.join(repr(a) for a in args)},  {', '.join(f"{k}={repr(v)}" for k, v in kwargs.items())})')
        print(f'Результат: {func(*args, **kwargs)}')
    return wrapper

@retry(3)
@debug
def fragile_function():         
    if random.random() < 0.5:             
        raise RuntimeError("Something went wrong")         
    return "All good" 

try:         
    fragile_function()     
except Exception as e:         
    print("Fragile function ultimately failed:", e)