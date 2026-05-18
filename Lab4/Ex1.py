def sum_all(*args):
    return sum(args)

def greet(**kwargs):
    if 'name' in kwargs:
        if 'age' in kwargs:
            print(f'Привет, {kwargs['name']}! Тебе {kwargs['age']} лет.')
        else:
            print(f'Привет, {kwargs['name']}!')
    else:
        print('Привет!')

def print_person_info(*args, **kwargs):
    print(', '.join(str(x) for x in args))
    for kwarg in kwargs:
        print(f'{kwarg} = {kwargs[kwarg]}')
