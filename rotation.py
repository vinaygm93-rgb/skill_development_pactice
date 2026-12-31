def rotation_left(lst,k):

 k %= len(lst)
 return lst[k:] + lst[:k]

print(rotation_left([1,2,3,4,5,6,7],9))