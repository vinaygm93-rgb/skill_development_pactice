def remove_duplicates(lst):
 seen , result = set(), []

 for x in lst:
  if x not in seen:
   seen.add(x)
   result.append(x)

 return result

print(remove_duplicates([1,3,2,1,3,4]))