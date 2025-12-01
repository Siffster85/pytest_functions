from lib.designing_functions import *

def test_estimtor_returns_string():
    assert type(read_time_estimatator(0)) == str

def test_estimator_calculates_time():
    assert read_time_estimatator(400) == "This text will take approx 2 minute/s to be read."

def test_estimator_calculates_longer_books_1_hour():
    assert read_time_estimatator(12000) == "This text will take approx 1 hour/s to be read."

def test_estimator_calculates_longer_books():
    assert read_time_estimatator(14000) == "This text will take approx 1 hour/s and 10 minute/s to be read."

def test_grammer_checker_returns_bool():
    assert type(grammar_checker("")) == bool

def test_grammer_first_char_is_capital():
    assert grammar_checker("false!")== False
    assert grammar_checker("True!")== True

def test_grammer_last_char_is_appropriate():
    assert grammar_checker("False,")== False
    assert grammar_checker("True!")== True

def test_proper_sentence():
    assert grammar_checker("me fail english, impossible")== False
    assert grammar_checker("The quick brown fox, jumps over the lazy dog.!")== True