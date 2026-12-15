"""
Tests for the Algorithm Explorer app.
Run with: python test_app.py
"""

import random

from app import (
    parse_numbers,
    bubble_sort_steps,
    insertion_sort_steps,
    binary_search_steps,
    linear_search_steps,
    draw_step,
    race,
    search_race,
    PALETTES,
)


# Test that user input is read correctly.
assert parse_numbers("5, 2, 9") == ([5, 2, 9], "")
assert parse_numbers(" 5 ,2,, 9 ") == ([5, 2, 9], "")
assert parse_numbers("-3, 0, 4") == ([-3, 0, 4], "")


# Test that invalid input gives an error instead of crashing.
assert parse_numbers("5, cat") == (None, "'cat' is not a number.")
assert parse_numbers("") == (None, "Please enter at least one number.")
assert parse_numbers("2.5") == (None, "'2.5' is not a number.")


# Test that both sorting algorithms put numbers in the right order.
for sort in (bubble_sort_steps, insertion_sort_steps):
    assert sort([5, 2, 9, 1])[-1]["array"] == [1, 2, 5, 9]
    assert sort([3, 3, 1])[-1]["array"] == [1, 3, 3]
    assert sort([7])[-1]["array"] == [7]
    assert sort([-2, 5, -9])[-1]["array"] == [-9, -2, 5]


# Compare both sorting algorithms with Python's sorted() function.
for _ in range(200):
    numbers = [random.randint(-50, 50) for _ in range(random.randint(1, 20))]

    assert bubble_sort_steps(numbers)[-1]["array"] == sorted(numbers)
    assert insertion_sort_steps(numbers)[-1]["array"] == sorted(numbers)

    # Both algorithms should make the same number of swaps.
    assert bubble_sort_steps(numbers)[-1]["swaps"] == insertion_sort_steps(numbers)[-1]["swaps"]


# Check that sorting does not change the original list.
original = [4, 1, 3]
bubble_sort_steps(original)
assert original == [4, 1, 3]


# Test comparison and swap counts for already sorted and reversed lists.
# These examples both have 8 numbers.
best = [1, 2, 3, 4, 5, 6, 7, 8]
worst = [8, 7, 6, 5, 4, 3, 2, 1]

assert insertion_sort_steps(best)[-1]["comparisons"] == 7
assert bubble_sort_steps(best)[-1]["comparisons"] == 28
assert insertion_sort_steps(worst)[-1]["comparisons"] == 28
assert bubble_sort_steps(worst)[-1]["swaps"] == 28


# Test binary search when the number is found or not found.
assert "found at position 3" in binary_search_steps([1, 2, 5, 9], 9)[-1]["message"]
assert "found at position 0" in binary_search_steps([1, 2, 5, 9], 1)[-1]["message"]
assert "not in the list" in binary_search_steps([1, 2, 5, 9], 4)[-1]["message"]
assert "not in the list" in binary_search_steps([1, 2, 5, 9], 100)[-1]["message"]
assert "found" in binary_search_steps([7], 7)[-1]["message"]


# Test linear search when the number is found or not found.
assert linear_search_steps([4, 8, 1], 4)[-1]["comparisons"] == 1
assert "found at position 2" in linear_search_steps([4, 8, 1], 1)[-1]["message"]
assert "not in the list" in linear_search_steps([4, 8, 1], 5)[-1]["message"]
assert linear_search_steps([4, 8, 1], 5)[-1]["comparisons"] == 3

# Linear search should find the same position as Python's index() method.
for _ in range(200):
    numbers = [random.randint(1, 30) for _ in range(random.randint(1, 20))]
    target = random.randint(1, 30)
    message = linear_search_steps(numbers, target)[-1]["message"]
    if target in numbers:
        assert f"found at position {numbers.index(target)}" in message
    else:
        assert "not in the list" in message


# Check that algorithm steps can be used to draw charts and run a race.
for step in bubble_sort_steps([5, 2, 9, 1]) + binary_search_steps([1, 2, 5, 9], 4):
    assert draw_step(step) is not None

figure, result = race("5, 2, 9, 1")
assert figure is not None and "Insertion Sort wins" in result

figure, result = race("5, cat")
assert figure is None and "not a number" in result

# Test the search race.
twenty = ", ".join(str(n) for n in range(1, 21))
figure, result = search_race(twenty, 20)
assert figure is not None and "Binary Search wins" in result
figure, result = search_race(twenty, 1)
assert "Linear Search wins" in result
figure, result = search_race(twenty, 50)
assert "not in the list" in result
figure, result = search_race("5, cat", 3)
assert figure is None and "not a number" in result
figure, result = search_race("1, 2, 3", None)
assert figure is None and "Enter a number" in result


# Check that every colour palette works with both charts.
for palette_name in PALETTES:
    assert draw_step(bubble_sort_steps([3, 1, 2])[1], palette_name) is not None
    assert race("3, 1, 2", palette_name)[0] is not None
    assert search_race("1, 2, 3", 3, palette_name)[0] is not None
    assert draw_step(linear_search_steps([3, 1, 2], 2)[2], palette_name) is not None


print("All tests passed! ✅")
