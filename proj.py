def multiply_one_iteration(n: int, m: int) -> int:
    """Multiply in one direct step."""
    return n * m


def multiply_recursive(n: int, m: int) -> int:
    """Multiply using recursion (repeated addition)."""
    if m == 0:
        return 0
    if m < 0:
        return -multiply_recursive(n, -m)
    return n + multiply_recursive(n, m - 1)


if __name__ == "__main__":
    n = int(input("Enter N: "))
    m = int(input("Enter M: "))

    one_step_result = multiply_one_iteration(n, m)
    recursive_result = multiply_recursive(n, m)

    print(f"One iteration result: {one_step_result}")
    print(f"Recursive (N iterations) result: {recursive_result}")