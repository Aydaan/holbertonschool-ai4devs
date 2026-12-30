# Bug Snippets – Intended Behavior

## Bug 1 – bug1.py
**Intended Behavior**: Calculate and return the average of a list of numbers. If the list is empty, return `0`.

**Issue Type**: Syntax error.

**Notes**: The function definition is missing the colon (`:`) at the end of its header, so Python cannot parse the file.

## Bug 2 – bug2.js
**Intended Behavior**: Allow registration for users who are 18 years old or older.

**Issue Type**: Logical error.

**Notes**: The condition excludes users who are exactly 18, even though the intended rule is 18 or older.

## Bug 3 – bug3.py
**Intended Behavior**: Look up a student's grade by name and print it.

**Issue Type**: Runtime exception.

**Notes**: Looking up a name that is not present in the dictionary raises a `KeyError`. The program attempts to look up `Orkhan`, who is not in the dictionary.

## Bug 4 – bug4.cpp
**Intended Behavior**: Print every element in the array exactly once.

**Issue Type**: Off-by-one / loop logic error.

**Notes**: The loop condition uses `i <= size`. The last valid index is `size - 1`, so the loop accesses one element beyond the array.

## Bug 5 – bug5.js
**Intended Behavior**: Add all item prices in the cart and display the total with two decimal places.

**Issue Type**: Misuse of data types and library methods.

**Notes**: The prices are strings, so `total += item.price` can concatenate strings instead of adding numbers. Also, `toFixed()` returns a string, so calling `toFixed()` on the returned value causes a `TypeError`.