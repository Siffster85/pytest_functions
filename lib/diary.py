# A function called make_snippet that takes a string as an argument and returns the first five words and then a '...' if there are more than that.
def make_snippet(string):
    word_list =string.split()
    if len(word_list) > 5:
        snippet = " ".join(word_list[:5])
        return f"{snippet} ..."
    else:
        return string
    
def count_words(string):
    word_list = string.split()
    word_count = len(word_list)
    return word_count