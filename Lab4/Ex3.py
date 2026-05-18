import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'Функция {func.__name__} выполнена за {end - start} секунд')
        return result
    return wrapper

@timer
def sleepper():
    time.sleep(10)


def debug(func):
    def wrapper(*args, **kwargs):
        print(f'Вызов: {func.__name__}({', '.join(repr(a) for a in args)},  {', '.join(f"{k}={repr(v)}" for k, v in kwargs.items())})')
        print(f'Результат: {func(*args, **kwargs)}')
    return wrapper

@debug
def greet(*args, **kwargs):
    return args, kwargs


# greet(21312, 312, name='sfdsdf')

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

@retry(3)
def unstable_function(): 
    import random 
    if random.random() < 0.7: 
        raise ValueError("Случайная ошибка") 
    return "Успех" 

# print(unstable_function())

def memorize(func):
    cache = {}
    def wrapper(*args, **kwargs):
        if (args, tuple(kwargs.items())) in cache:
            return cache[(args, tuple(kwargs.items()))]
        else:
            cache[(args, tuple(kwargs.items()))] = func(*args, **kwargs)
            return cache[(args, tuple(kwargs.items()))]
    return wrapper


@memorize
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

print(fibonacci_recursive(100))
print(fibonacci_recursive(100))
print(fibonacci_recursive(150))