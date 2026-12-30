def vowel_consonant_space_count(s):
    vowel = consonant = space = 0

    for ch in s:
        if ch == " ": space += 1
        elif ch in "aieuo": vowel += 1
        elif ch.isalpha(): consonant += 1

    return vowel , consonant , space

print(vowel_consonant_space_count("Hello World"))    