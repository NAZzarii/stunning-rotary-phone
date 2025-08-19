def sum_in_range(a, b):    
    if a > b:
        a, b = b, a
    return sum(range(a, b + 1))

def product_of_list(lst):    
    result = 1
    for x in lst:
        result *= x
    return result

def min_in_list(lst):
    
    return min(lst)

def is_prime(n):
    
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def count_primes(lst):   
    return sum(1 for x in lst if is_prime(x))

def remove_number(lst, num):
    count = lst.count(num)
    lst[:] = [x for x in lst if x != num]
    return count

def merge_lists(lst1, lst2):
    return lst1 + lst2

def power_list(lst, power):
    return [x ** power for x in lst]