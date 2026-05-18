def even_numbers_gen(n):
    current = 0
    while current <= n:
        yield current
        current += 2

# print(list(even_numbers_gen(20)))

def read_file_lines(file_path):
    with open(file_path, 'r') as f:
        for line in f:
            yield line.rstrip('\n')

a = read_file_lines('Lab6/lol.txt')

# print(next(a))
# print(next(a))
# print(next(a))

def pairs_with_overlap(sequence, window=2):
    length = len(sequence)
    for i in range(length - window + 1):
        yield sequence[i:i+window]

a = pairs_with_overlap([1, 3, 5, 7, 8])

# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))


# print(list(i**2 for i in range(1, 11) if i**2 % 3 == 0))