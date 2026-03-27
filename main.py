def multiply(a, b):
	return a * b

def multiply_recursive(a, b):
	if b == 0:
		return 0
	elif b < 0:
		return -multiply_recursive(a, -b)
	else:
		return a + multiply_recursive(a, b - 1)
	

if __name__ == "__main__":
	n = int(input("Enter N: "))
	m = int(input("Enter M: "))

	result_iterative = multiply(n, m)
	result_recursive = multiply_recursive(n, m)

	print(f"Iterative result: {result_iterative}")
	print(f"Recursive result: {result_recursive}")