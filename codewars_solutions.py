#Solution: Even or Odd
ddef even_or_odd(number):
    if number % 2 == 0:
        return "Even";
    else:
        return "Odd";

#Convert a number to a string
def number_to_string(num):
    pass # Return a string of the number here!
    return str(num);

#
# Solution: Remove String Spaces
def no_space(x):
    return x.replace(" ", "")
#Solution: Vowel count
def get_count(sentence):
    vowels = "aeiou"
    return sum(1 for char in sentence if char in vowels)
