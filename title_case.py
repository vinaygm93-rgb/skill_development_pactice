def title_case(s):
 words = s.split()
 return " ".join(w[0].upper() + w[1:]
        for w in words if w)

print(title_case("the quick brown fox"))