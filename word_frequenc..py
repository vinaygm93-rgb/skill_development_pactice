def word_frequency(sentence):
    freq = {}

    for word in sentence.split():
        freq[word] = freq.get(word,0)+ 1

    return freq

print(word_frequency("the cat sat on the mat the cat can"))
    