---
exam_code: PCEP-30-03
vendor_id: python-institute
official_blueprint: https://pythoninstitute.org/pcep-exam-syllabus
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# PCEP-30-03 PCEP – Certified Entry-Level Python Programmer Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus) is authoritative. This review uses the public edition available on December 24, 2026. Examples and checks are original practice.

**Preparation** — Entry-level scope. Practice reading, tracing and writing short Python programs. Verify formal registration requirements with the issuer.

**VERIFY CURRENT.** 35 questions, 50 minutes, 70% passing score. Blueprint 1.5. Verify current delivery channel and booked version. The preceding syllabus has different scope. [Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus)

**Syllabus revision** — November 2, 2026. Compare this code with your voucher and use the matching syllabus. Earlier editions have different section numbers.

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Computer Programming and Python Fundamentals](#domain-1) | 17% | 6 |
| [Control Flow: Conditional Blocks and Loops](#domain-2) | 23% | 8 |
| [Data Collections: Lists, Tuples, Sets, Dictionaries, and Strings](#domain-3) | 26% | 9 |
| [Functions and Exceptions](#domain-4) | 20% | 7 |
| [File Handling and Module Imports](#domain-5) | 14% | 5 |

## Computer Programming and Python Fundamentals {#domain-1}

[Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus)

### 1.1.1 · Explain the fundamental concepts of programming language structure and code execution {#practice-1}

Tokens form statements according to grammar. A valid statement can still express the wrong calculation. Check syntax before tracing behavior. [Python 3.13 lexical analysis](https://docs.python.org/3.13/reference/lexical_analysis.html)

**Failure clue** — An invoice divides price by quantity.

### 1.2.1 · Apply the fundamental structural rules of Python programs {#practice-2}

Indentation makes statements part of the same suite. Indent only the work controlled by a condition. [Python 3.13 lexical analysis](https://docs.python.org/3.13/reference/lexical_analysis.html)

**Failure clue** — A receipt prints even when payment fails.

### 1.3.1 · Represent data using Python literals {#practice-3}

Literal notation determines the initial value and type. Preserve identifiers with leading zeros as text. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — Converting a postal code loses digits.

### 1.3.2 · Create and manage variables according to Python naming conventions {#practice-4}

Assignment binds a name to a value. Names are case-sensitive. Use a consistent name such as `unit_price`. [Python 3.13 lexical analysis](https://docs.python.org/3.13/reference/lexical_analysis.html)

**Failure clue** — A later expression reads `Unit_price`.

### 1.4.1 · Use operators and expressions {#practice-5}

Precedence determines which operation groups first. Parenthesize a sum before dividing to calculate a mean. [Python 3.13 expression reference](https://docs.python.org/3.13/reference/expressions.html)

**Failure clue** — An average formula divides only the last term.

### 1.4.2 · Perform console I/O operations and type conversions {#practice-6}

Console input supplies text even when the user types digits. Parse numeric fields before calculation and format the result for output. [Python 3.13 built-in functions](https://docs.python.org/3.13/library/functions.html)

**Failure clue** — Two quantities concatenate.

## Control Flow: Conditional Blocks and Loops {#domain-2}

[Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus)

### 2.1.1 · Control program flow using if and if-else statements {#practice-7}

An if statement selects a suite by the truth value of its condition. Use an explicit boundary for an inclusive minimum. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — A minimum order of ten excludes exactly ten.

### 2.1.2 · Select among multiple execution paths using if-elif-else statements {#practice-8}

An if chain selects the first true branch. Test the highest discount tier before a broader lower tier. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — Every large order receives the small discount.

### 2.1.3 · Construct compound and nested conditional structures {#practice-9}

Logical operators short-circuit. A nested test can make a dependency explicit. Check the denominator before computing a ratio. [Python 3.13 expression reference](https://docs.python.org/3.13/reference/expressions.html)

**Failure clue** — The zero case raises an exception before the guard runs.

### 2.2.1 · Create condition-controlled loops using while {#practice-10}

A while loop evaluates its condition before every iteration. Ensure each retry either changes the state or exits. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — The failure path never decrements the retry counter.

### 2.2.2 · Iterate through sequences and iterable objects using for and in {#practice-11}

A for loop requests successive elements from an iterable. Iterate directly when the values alone are needed. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — A dictionary loop prints keys in place of prices.

### 2.2.3 · Generate numeric iterations using range() {#practice-12}

A range excludes its stop and follows the sign of its step. Choose a negative step for a countdown. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — A descending interval produces no values.

### 2.2.4 · Construct nested loops and combined control structures {#practice-13}

An inner loop starts again for each pass through the outer loop. Reset row-specific totals inside the outer loop. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — A row total includes earlier rows.

### 2.2.5 · Control loop execution using break , continue , and pass {#practice-14}

Break exits the nearest loop, continue skips to its next iteration and pass does nothing. Use continue to discard incomplete readings. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — A placeholder pass leaves a bad reading in the total.

## Data Collections: Lists, Tuples, Sets, Dictionaries, and Strings {#domain-3}

[Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus)

### 3.1.1 · Construct lists and access their elements {#practice-15}

A list stores ordered references. Indexes start at zero and slices exclude the upper bound. Slice for a window and index for one entry. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — The fourth element of a three-element list is requested.

### 3.1.2 · Modify, search, sort, and iterate through lists {#practice-16}

A list method may update the original object in place. Use sorted when a separate ordered result is needed. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — A variable becomes None after assignment from sort.

### 3.1.3 · Create, access, and modify multidimensional lists {#practice-17}

Nested lists can share the same inner object. Construct each row independently. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — Changing one cell updates every row.

### 3.2.1 · Construct, access, and use tuples effectively {#practice-18}

A comma forms a tuple. Its element references cannot be reassigned. Use a tuple for a fixed pair of coordinates. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — A one-item record behaves like a number.

### 3.3.1 · Collect and process unique values using sets {#practice-19}

Sets collect distinct hashable elements and support membership and intersection. Use a set when repetition and order are irrelevant. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — A report loses duplicate attendance records.

### 3.4.1 · Construct, modify, and process dictionary data {#practice-20}

A dictionary associates one value with each key. Accumulate repeated events with an explicit default count. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — A second event replaces the first count.

### 3.5.1 · Construct strings and access their contents {#practice-21}

A string is an immutable sequence of Unicode code points. Use slicing for a suffix. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — A script attempts to overwrite one character.

### 3.5.2 · Process and transform strings {#practice-22}

String transformations return new strings. Store the normalized result before comparing input. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — An ignored strip call leaves surrounding whitespace.

### 3.5.3 · Format values as strings {#practice-23}

A format specification controls how a value is displayed. Apply precision at the presentation boundary. [Python 3.13 file input and output](https://docs.python.org/3.13/tutorial/inputoutput.html)

**Failure clue** — Currency fields have inconsistent decimal places.

## Functions and Exceptions {#domain-4}

[Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus)

### 4.1.1 · Define and invoke user-defined functions {#practice-24}

A definition creates a callable and a call executes its body. Keep repeated work inside a named function. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — A function name is printed in place of its result.

### 4.1.2 · Return values from functions {#practice-25}

Return supplies a value to the caller and ends the current call. Return the computed amount when a later calculation needs it. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — A printed number cannot be added to the next payment.

### 4.1.3 · Define parameters and pass arguments to functions {#practice-26}

Arguments bind to parameters by position or keyword. Use named arguments where two amounts are easily reversed. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — One parameter receives both positional and keyword values.

### 4.1.4 · Accept variable numbers of arguments {#practice-27}

A starred parameter collects extra positional arguments and a double-starred parameter collects extra keyword arguments. Allow flexible inputs only where the function can validate them. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — The caller expects names to be in the positional tuple.

### 4.1.5 · Manage variable scope {#practice-28}

An assignment inside a function normally binds a local name. Pass the starting balance in and return the updated value. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — A local increment reads its variable before initialization.

### 4.2.1 · Explain and recognize basic Python exceptions {#practice-29}

Exception types distinguish missing entries from invalid conversions. Inspect the failing operation before choosing a handler. [Python 3.13 built-in exceptions](https://docs.python.org/3.13/library/exceptions.html)

**Failure clue** — A handler for missing list positions misses a dictionary failure.

### 4.2.2 · Handle runtime exceptions with try and except {#practice-30}

An except clause handles matching exceptions from the protected suite. Protect only the conversion that may legitimately fail. [Python 3.13 errors and exceptions tutorial](https://docs.python.org/3.13/tutorial/errors.html)

**Failure clue** — A broad handler conceals unrelated defects.

## File Handling and Module Imports {#domain-5}

[Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus)

### 5.1.1 · Work with text files {#practice-31}

A context manager closes a file when its block exits. Open an existing UTF-8 note for reading when inspecting it. [Python 3.13 file input and output](https://docs.python.org/3.13/tutorial/inputoutput.html)

**Failure clue** — Opening in write mode erases the previous contents.

### 5.1.2 · Work with CSV files {#practice-32}

CSV quoting allows a field to contain the delimiter. Use a CSV reader and open text files with `newline=''`. [Python 3.13 CSV library](https://docs.python.org/3.13/library/csv.html)

**Failure clue** — A name containing a comma produces an extra column.

### 5.2.1 · Import and use modules {#practice-33}

Importing a module binds a name through which its members can be accessed. Use qualified calls to preserve the origin of a function. [Python 3.13 modules and packages](https://docs.python.org/3.13/tutorial/modules.html)

**Failure clue** — A bare function name is unavailable after a module import.

### 5.2.2 · Perform mathematical evaluations using the math module {#practice-34}

Mathematical functions have input domains and distinct rounding behavior. Use floor when choosing the lower integer boundary. [Python 3.13 math library](https://docs.python.org/3.13/library/math.html)

**Failure clue** — A negative value is rounded toward zero by integer conversion.

### 5.2.3 · Generate and select pseudorandom values using the random module {#practice-35}

Pseudorandom selection can sample positions with or without replacement. Sample without replacement when each ticket may win once. [Python 3.13 random library](https://docs.python.org/3.13/library/random.html)

**Failure clue** — Repeated independent choices allow the same ticket twice.

## Hands-on lab

A file contains daily quantities 4, blank, 0, invalid and 8. Zero is valid. Blank and malformed rows must not count toward the average.

Trace a loop with columns for line number, converted value, running sum and count. Predict the result when every row is blank. Run the practice program below with both inputs.

**Expected reasoning** — Three accepted values total 12, giving a mean of 4. A truth test on the converted integer would drop zero. The empty case needs an explicit result before division.

### Local check

Run this exercise with a local Python 3 interpreter. It uses only the standard library. A successful run prints nothing. Change one assertion to test your prediction.

~~~python
def average(rows):
    total = count = 0
    for row in rows:
        try:
            number = int(row.strip())
        except ValueError:
            continue
        total += number
        count += 1
    return total / count if count else None

assert average(["4", "", "0", "bad", "8"]) == 4
assert average(["", "bad"]) is None
assert average(["0"]) == 0
~~~

The assertions passed on Python 3.13.14 during this review. This check covers only this example.

## Knowledge checks

1. [Practice 1](#practice-1) — Does replacing division with multiplication repair a syntax error?
2. [Practice 2](#practice-2) — Where should the print call go if payment must succeed first?
3. [Practice 3](#practice-3) — Compare the length of `'007'` with its integer value.
4. [Practice 4](#practice-4) — If only the lowercase name exists, what fails?
5. [Practice 5](#practice-5) — Compare `2 + 8 / 2` with `(2 + 8) / 2`.
6. [Practice 6](#practice-6) — What does adding inputs `'2'` and `'3'` produce?
7. [Practice 7](#practice-7) — Which comparison accepts ten and rejects nine?
8. [Practice 8](#practice-8) — What happens at 120 if the first test is at least 50 and the next at least 100?
9. [Practice 9](#practice-9) — Is `n != 0 and total / n > 2` safe when n is zero?
10. [Practice 10](#practice-10) — How many iterations occur starting at three and subtracting one while positive?
11. [Practice 11](#practice-11) — Which iterable supplies the prices from a name-to-price mapping?
12. [Practice 12](#practice-12) — List the values of `range(5, 0, -2)`.
13. [Practice 13](#practice-13) — How many pairs arise from two colors and three sizes?
14. [Practice 14](#practice-14) — Which values reach processing if zero is skipped and minus one stops the stream `[2,0,4,-1,8]`?
15. [Practice 15](#practice-15) — Compare `a[3]` and `a[3:4]` for three entries.
16. [Practice 16](#practice-16) — What does `b = a.sort()` do to a and b?
17. [Practice 17](#practice-17) — Why does `[[0]*2]*3` repeat a change?
18. [Practice 18](#practice-18) — How do `(4)` and `(4,)` differ?
19. [Practice 19](#practice-19) — How many distinct names occur in `['Lee','Jo','Lee']`?
20. [Practice 20](#practice-20) — How does `counts.get(key, 0) + 1` work on a new key?
21. [Practice 21](#practice-21) — How can the first character of `'cat'` become b?
22. [Practice 22](#practice-22) — What is `' Red '.strip().lower()`?
23. [Practice 23](#practice-23) — How does `f'{2.5:.2f}'` display the value?
24. [Practice 24](#practice-24) — How do `total` and `total()` differ for a zero-argument function?
25. [Practice 25](#practice-25) — What comes back from a function that only prints and falls through?
26. [Practice 26](#practice-26) — For `f(a,b)`, is `f(1,a=2)` valid?
27. [Practice 27](#practice-27) — For `f(*args, **kw)`, what does `f(1,2,unit='kg')` collect?
28. [Practice 28](#practice-28) — Why might `count += 1` fail despite a module-level count?
29. [Practice 29](#practice-29) — Which errors distinguish an absent key from an invalid integer string?
30. [Practice 30](#practice-30) — Which exception should a retry for `int('oops')` catch?
31. [Practice 31](#practice-31) — Which mode adds another line without truncation?
32. [Practice 32](#practice-32) — How many fields are in `"Lee, Jo",7` with the usual comma dialect?
33. [Practice 33](#practice-33) — How should sqrt be called after `import math`?
34. [Practice 34](#practice-34) — Compare `math.floor(-1.2)` and `int(-1.2)`.
35. [Practice 35](#practice-35) — How do you draw two different tickets from three unique tickets?

## Answers and reasoning

1. No. Both expressions parse. A known invoice total exposes the logic error.
2. Inside the success suite. A dedent ends that suite.
3. The string has three characters. Conversion yields the number seven without display padding.
4. The lookup raises `NameError`. Use the exact identifier originally bound.
5. The first yields 6.0 and the second 5.0 because division normally binds first.
6. The text `'23'`. Applying `int` separately gives the numeric sum 5.
7. `quantity >= 10` includes the boundary.
8. The first branch wins. Test 100 first to reach the larger tier.
9. Yes. The false first operand skips division.
10. Three. The next test sees zero and stops.
11. Use its `values()` view, or `items()` for both names and prices.
12. The values are 5, 3 and 1. A positive step would yield none.
13. Six. A new subtotal for each color counts three sizes.
14. Only 2 and 4. The sentinel ends processing before 8.
15. The index raises `IndexError` while the slice gives an empty list.
16. It sorts a in place and assigns None to b.
17. All three references point to one row. Use `[[0]*2 for _ in range(3)]`.
18. The first is an integer in parentheses and the second is a one-element tuple.
19. Two. Keep the original list to count all three visits.
20. It computes 1. Assign the result back to the key to persist it.
21. Build a new value with `'b' + 'cat'[1:]`, which gives `'bat'`.
22. The new text is `'red'`. The original string remains unchanged.
23. It produces `'2.50'` without changing the underlying number.
24. The name refers to the function. Parentheses request its result.
25. None. Return the number explicitly and print it separately.
26. No. It binds a twice. Use `f(1,b=2)`.
27. The tuple is `(1,2)` and the dictionary is `{'unit':'kg'}`.
28. The assignment makes count local unless declared otherwise. Reading that uninitialized local raises `UnboundLocalError`.
29. A missing dictionary key raises `KeyError`. Converting `'five'` with int raises `ValueError`.
30. Catch `ValueError` and ask again. Keep unrelated operations outside the protected conversion.
31. Use append mode `'a'` and include the desired line ending.
32. Two. The quotation marks group the name into one field.
33. `math.sqrt(9)` returns 3.0. The module import alone did not bind sqrt locally.
34. Floor gives minus two and int gives minus one.
35. Use `random.sample(tickets, 2)`. Testing should check size and membership instead of predicting the winners.

## Readiness checklist

- [ ] [Computer Programming and Python Fundamentals](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Control Flow: Conditional Blocks and Loops](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Data Collections: Lists, Tuples, Sets, Dictionaries, and Strings](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Functions and Exceptions](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [File Handling and Module Imports](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| [Explain the fundamental concepts of programming language structure and code execution](#practice-1) | Tokens form statements according to grammar. A valid statement can still express the wrong calculation. |
| [Apply the fundamental structural rules of Python programs](#practice-2) | Indentation makes statements part of the same suite. |
| [Represent data using Python literals](#practice-3) | Literal notation determines the initial value and type. |
| [Create and manage variables according to Python naming conventions](#practice-4) | Assignment binds a name to a value. Names are case-sensitive. |
| [Use operators and expressions](#practice-5) | Precedence determines which operation groups first. |
| [Perform console I/O operations and type conversions](#practice-6) | Console input supplies text even when the user types digits. |
| [Control program flow using if and if-else statements](#practice-7) | An if statement selects a suite by the truth value of its condition. |
| [Select among multiple execution paths using if-elif-else statements](#practice-8) | An if chain selects the first true branch. |
| [Construct compound and nested conditional structures](#practice-9) | Logical operators short-circuit. A nested test can make a dependency explicit. |
| [Create condition-controlled loops using while](#practice-10) | A while loop evaluates its condition before every iteration. |
| [Iterate through sequences and iterable objects using for and in](#practice-11) | A for loop requests successive elements from an iterable. |
| [Generate numeric iterations using range()](#practice-12) | A range excludes its stop and follows the sign of its step. |
| [Construct nested loops and combined control structures](#practice-13) | An inner loop starts again for each pass through the outer loop. |
| [Control loop execution using break , continue , and pass](#practice-14) | Break exits the nearest loop, continue skips to its next iteration and pass does nothing. |
| [Construct lists and access their elements](#practice-15) | A list stores ordered references. Indexes start at zero and slices exclude the upper bound. |
| [Modify, search, sort, and iterate through lists](#practice-16) | A list method may update the original object in place. |
| [Create, access, and modify multidimensional lists](#practice-17) | Nested lists can share the same inner object. |
| [Construct, access, and use tuples effectively](#practice-18) | A comma forms a tuple. Its element references cannot be reassigned. |
| [Collect and process unique values using sets](#practice-19) | Sets collect distinct hashable elements and support membership and intersection. |
| [Construct, modify, and process dictionary data](#practice-20) | A dictionary associates one value with each key. |
| [Construct strings and access their contents](#practice-21) | A string is an immutable sequence of Unicode code points. |
| [Process and transform strings](#practice-22) | String transformations return new strings. |
| [Format values as strings](#practice-23) | A format specification controls how a value is displayed. |
| [Define and invoke user-defined functions](#practice-24) | A definition creates a callable and a call executes its body. |
| [Return values from functions](#practice-25) | Return supplies a value to the caller and ends the current call. |
| [Define parameters and pass arguments to functions](#practice-26) | Arguments bind to parameters by position or keyword. |
| [Accept variable numbers of arguments](#practice-27) | A starred parameter collects extra positional arguments and a double-starred parameter collects extra keyword arguments. |
| [Manage variable scope](#practice-28) | An assignment inside a function normally binds a local name. |
| [Explain and recognize basic Python exceptions](#practice-29) | Exception types distinguish missing entries from invalid conversions. |
| [Handle runtime exceptions with try and except](#practice-30) | An except clause handles matching exceptions from the protected suite. |
| [Work with text files](#practice-31) | A context manager closes a file when its block exits. |
| [Work with CSV files](#practice-32) | CSV quoting allows a field to contain the delimiter. |
| [Import and use modules](#practice-33) | Importing a module binds a name through which its members can be accessed. |
| [Perform mathematical evaluations using the math module](#practice-34) | Mathematical functions have input domains and distinct rounding behavior. |
| [Generate and select pseudorandom values using the random module](#practice-35) | Pseudorandom selection can sample positions with or without replacement. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PCEP-30-03 outline](https://pythoninstitute.org/pcep-exam-syllabus) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [OpenEDG Python Essentials 1](https://edube.org/study/pe1) | Free self-study with account. The public course is a general PCEP route and does not name 30-03; use the current outline to check its file handling, CSV and module-import objectives. | Provider lists 42 hours |
| [PCEP-30-02 to PCEP-30-03 candidate guide](https://openedg.org/assets/6aec777b9e9e6373633142.pdf) | Free official version comparison. Mark changed objectives and use the current 30-03 outline as the exam contract. | About 30–45 minutes (library estimate) |
| [Pluralsight Python Essentials path](https://www.pluralsight.com/paths/python-essentials) | Paid subscription. Selected fundamentals, collections, functions/modules and file topics may supplement study; this is a broad path, not an exact 30-03 course, and does not replace the issuer's current outline. | Provider lists 47 hours; select only relevant topics |
| [Learning Python, 6th Edition](https://www.oreilly.com/library/view/learning-python-6th/9781098171292/) | Paid O'Reilly subscription. Broad language reference with exercises; its public description targets Python 3.12 and does not claim PCEP-30-03 alignment. Use selected fundamentals and check all file/CSV/module objectives against the current outline. | About 15–25 hours for selected chapters (library estimate) |
| [Harvard CS50P introductory sequence](https://cs50.harvard.edu/python/) | Free OpenCourseWare Predict output before running each example and explain exception paths. A fundamentals supplement. No claim of 30-03 alignment. | About 15–25 hours for weeks 0–3 with exercises (library estimate) |
