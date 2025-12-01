from lib.diary import *

def test_make_snippet_returns_string():
    #returns a string    
    assert type(make_snippet("")) == str

def test_make_snippet_returns_value():
    #returns a value given
    assert make_snippet("test") == "test"

def test_make_snippet_returns_correct_snip():
    #Returns a corrected snippet if over 5 words long
    assert make_snippet("This is a much longer test") == "This is a much longer ..."

def test_count_words_returns_num():
    assert type(count_words("")) == int

def test_count_words_returns_correct_value():
    assert count_words("test") == 1
    assert count_words("test 123 is this thing on") == 6
