def merge_keep_higher(d1,d2):
    merged = dict(d1)

    for k,v in d2.items():
        merged[k] = max(v,merged.get(k,float('-inf'))) 

    return merged
print(merge_keep_higher({"a":1,"b":1 },{"c":4}))


    