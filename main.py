def sum_in_range(a, b):
    lower = min(a, b)
    upper = max(a, b)
    return sum(range(lower, upper + 1))

print(sum_in_range(1, 5))
def product_of_list(lst):
    result = 1
    for num in lst:
        result *= num
    return result

def min_in_list(lst):
    return min(lst)

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def count_primes(lst):
    return sum(1 for num in lst if is_prime(num))

def remove_number(lst, number):
    count = lst.count(number)
    lst[:] = [x for x in lst if x != number]
    return count

def merge_lists(lst1, lst2):
    return lst1 + lst2

def power_list(lst, power):
    return [x ** power for x in lst]
