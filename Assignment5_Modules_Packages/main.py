# Task 1: Math module
import math_utils
from math_utils import square

print('Addition:', math_utils.add(20, 10))
print('Subtraction:', math_utils.subtract(20, 10))
print('Square:', square(5))

# Task 2: String module
import string_utils

text = 'hello python developer'
print('Capitalized:', string_utils.capitalize_words(text))
print('Reversed:', string_utils.reverse_string(text))
print('Word Count:', string_utils.word_count(text))

# Tasks 3 and 4: Shop package
import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax

print('Percentage Discount:', disc.apply_discount(1000, 10))
print('Flat Discount:', disc.flat_discount(1000))
total = calculate_total([100, 200, 300])
print('Total Bill:', total)
print('Bill After Tax:', apply_tax(total))
