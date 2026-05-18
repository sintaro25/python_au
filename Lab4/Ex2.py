def make_power(n):
    def power(x):
        return x ** n
    return power

def counter(start=0):
    count = [start]
    def c():
        count[0] += 1
        return count[0]
    return c

def create_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier