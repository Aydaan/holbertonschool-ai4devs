# AI Debug Log

## Bug 1 – bug1.py

**AI Diagnosis**: The function definition is missing a colon (`:`) at the end of the line. This causes a Python SyntaxError because Python expects a colon before the function body.

**Suggested Fix**: Add a colon after the function parameters.

```python
def calculate_average(numbers):
```

**Alternative Fixes Tested**: None.

**Result**: The syntax error is resolved after adding the missing colon. The function can execute normally.

---

## Bug 2 – bug2.js

**AI Diagnosis**: The condition `age > 18` excludes users who are exactly 18 years old. However, the intended behavior is to allow users aged 18 or older to register.

**Suggested Fix**: Change the comparison operator from `>` to `>=`.

```javascript
function canRegister (age) {
  if (age >= 18) {
    return true;
  }

  return false;
}
```

**Alternative Fixes Tested**: None.

**Result**: The condition now correctly allows users aged 18 and older to register.

---

## Bug 3 – bug3.py

**AI Diagnosis**: The program raises a `KeyError` when it tries to access a student name that does not exist in the dictionary. The name `Orkhan` is not present in `student_grades`.

**Suggested Fix**: Use the dictionary `get()` method to safely retrieve the grade and handle missing students.

```python
def find_grade(grades, student_name):
    return grades.get(student_name, "Student not found")
```

**Alternative Fixes Tested**: None.

**Result**: The program can now handle missing student names without raising a KeyError.

---

## Bug 4 – bug4.cpp

**AI Diagnosis**: The for loop uses `i <= size`, which causes it to access an array index outside the valid range. The last valid index is `size - 1`.

**Suggested Fix**: Change the loop condition from `i <= size` to `i < size`.

```cpp
for (i = 0; i < size; i++)
{
    cout << numbers[i] << " ";
}
```

**Alternative Fixes Tested**: None.

**Result**: The loop now accesses all array elements exactly once without going beyond the array boundaries.

---

## Bug 5 – bug5.js

**AI Diagnosis**: The item prices are stored as strings instead of numbers. When adding them to `total`, JavaScript may perform string concatenation instead of numerical addition. Additionally, `toFixed()` returns a string, so calling `toFixed()` on the returned value causes a TypeError.

**Suggested Fix**: Convert each item price to a number using `Number()` and return the numerical total.

```javascript
function calculateTotal (cart) {
  let total = 0;

  for (const item of cart) {
    total += Number(item.price);
  }

  return total;
}
```

The output can then be formatted using:

```javascript
const total = calculateTotal(cart);
console.log('Total:', total.toFixed(2));
```

**Alternative Fixes Tested**: None.

**Result**: The prices are now added numerically, and the total can be formatted correctly with two decimal places.