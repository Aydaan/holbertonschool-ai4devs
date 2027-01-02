# Fix Validation

## Bug 1 – bug1_fixed.py

**Issue**: Syntax Error – Missing colon in function definition.

**Fix Applied**: Added the missing colon after the function parameters.

**Test Case 1**

- **Input**: `[10, 20, 30, 40]`
- **Expected Output**: `25.0`
- **Actual Output**: `25.0` ✅

**Test Case 2**

- **Input**: `[]`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅

**Result**: Passed.

---

## Bug 2 – bug2_fixed.js

**Issue**: Logical Error – Incorrect age comparison.

**Fix Applied**: Changed `age > 18` to `age >= 18`.

**Test Case 1**

- **Input**: `age = 18`
- **Expected Output**: `true`
- **Actual Output**: `true` ✅

**Test Case 2**

- **Input**: `age = 21`
- **Expected Output**: `true`
- **Actual Output**: `true` ✅

**Test Case 3**

- **Input**: `age = 16`
- **Expected Output**: `false`
- **Actual Output**: `false` ✅

**Result**: Passed.

---

## Bug 3 – bug3_fixed.py

**Issue**: Runtime Exception – KeyError when a student name does not exist.

**Fix Applied**: Used the dictionary `get()` method with a default value.

**Test Case 1**

- **Input**: `"Aysel"`
- **Expected Output**: `Aysel received 92`
- **Actual Output**: `Aysel received 92` ✅

**Test Case 2**

- **Input**: `"Orkhan"`
- **Expected Output**: `Orkhan received Student not found`
- **Actual Output**: `Orkhan received Student not found` ✅

**Result**: Passed.

---

## Bug 4 – bug4_fixed.cpp

**Issue**: Off-by-one Error – Loop accesses an invalid array index.

**Fix Applied**: Changed the loop condition from `i <= size` to `i < size`.

**Test Case 1**

- **Input**: `{4, 8, 12, 16, 20}`
- **Expected Output**: `4 8 12 16 20`
- **Actual Output**: `4 8 12 16 20` ✅

**Result**: Passed.

---

## Bug 5 – bug5_fixed.js

**Issue**: Data Type Misuse – String prices cause incorrect addition. Calling `toFixed()` on an already formatted string also causes an error.

**Fix Applied**: Converted prices to numbers using `Number()` and applied `toFixed(2)` only when displaying the result.

**Test Case 1**

- **Input**: `4.50 + 1.25 + 2.00`
- **Expected Output**: `7.75`
- **Actual Output**: `7.75` ✅

**Result**: Passed.

---

## Final Summary

- Total bugs fixed: 5
- Total test cases: 9
- All documented expected results match the corrected code.
- No additional manual changes beyond the suggested fixes and necessary output adjustments.
