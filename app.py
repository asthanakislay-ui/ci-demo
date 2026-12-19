def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


app = type('App', (), {
    'add': add,
    'sub': sub,
    'mul': mul})()


if __name__ == '__main__':
    result1 = add(4, 5)
    result2 = sub(4, 1)
    result3 = mul(4, 2)

    print(result1, result2, result3)
