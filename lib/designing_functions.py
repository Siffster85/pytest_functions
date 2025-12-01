# As a user
# So that I can manage my time
# I want to see an estimate of reading time for a text, assuming that I can read 200 words a minute.

def read_time_estimatator(word_count):
    estimated_time = int(word_count / 200)
    if estimated_time >= 60:
        hours, minutes = divmod(estimated_time, 60)
        if minutes == 0:
            return f"This text will take approx {hours} hour/s to be read."
        else:
            return f"This text will take approx {hours} hour/s and {minutes} minute/s to be read."
    else:
        return f"This text will take approx {estimated_time} minute/s to be read."
    
# As a user
# So that I can improve my grammar
# I want to verify that a text starts with a capital letter and ends with a suitable sentence-ending punctuation mark.

def grammar_checker(string):
    grammar_check = False
    end_char = ["!", "?", "."]
    if len(string) >= 1:
        if string[0] == string[0].lower() or string[-1] not in end_char:
            grammar_check = False
        else:
            grammar_check = True
    return grammar_check