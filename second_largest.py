def second_largest(lst):
    largest = second = float("-inf")

    for x in lst:
        if x >  largest:
            largest ,second = x, largest
        elif largest > x > second:
            second = x

    return second

print(second_largest([4,1,9,9,3]))