def add(*args):
    total = 0

    for i in args:
        total += i

    return total

print("Sum:", add(10, 20, 30, 40))