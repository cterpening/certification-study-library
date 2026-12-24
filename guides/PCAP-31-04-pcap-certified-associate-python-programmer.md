---
exam_code: PCAP-31-04
vendor_id: python-institute
official_blueprint: https://pythoninstitute.org/pcap-exam-syllabus
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# PCAP-31-04 PCAP – Certified Associate Python Programmer Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus) is authoritative. This review uses the public edition available on December 24, 2026. Examples and checks are original practice.

**Preparation** — The syllabus assumes entry-level Python fluency. Practice organizing, testing and debugging programs. Verify formal registration requirements with the issuer.

**VERIFY CURRENT.** 42 questions, 65 minutes, 72% passing score. Blueprint 1.5. Verify current delivery channel and booked version. The preceding syllabus has different scope. [Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

**Syllabus revision** — November 2, 2026. Compare this code with your voucher and use the matching syllabus. Earlier editions have different section numbers.

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Modules and Packages](#domain-1) | 12% | 5 |
| [Exceptions](#domain-2) | 12% | 5 |
| [Strings](#domain-3) | 9.5% | 4 |
| [Object-Oriented Programming](#domain-4) | 28.5% | 12 |
| [Advanced Python Constructs and I/O](#domain-5) | 24% | 10 |
| [Testing, Debugging, Collaborative Development, and AI Assistance](#domain-6) | 14% | 6 |

## Modules and Packages {#domain-1}

[Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

### 1.1.1 · Apply module import statements and namespace rules {#practice-1}

Imports bind names in the importing namespace. Use an alias when modules expose similarly named functions. [Python 3.13 modules and packages](https://docs.python.org/3.13/tutorial/modules.html)

**Failure clue** — A second import shadows the first function.

### 1.1.2 · Inspect module contents and resolve module search paths {#practice-2}

Import resolution uses a search path and may reuse a previously loaded module. Check module origin before reinstalling a dependency. [Python 3.13 modules and packages](https://docs.python.org/3.13/tutorial/modules.html)

**Failure clue** — A project file named random hides the library module.

### 1.2.1 · Create and use user-defined modules {#practice-3}

A module can expose functions without running its command-line workflow on import. Guard the interactive entry point. [Python 3.13 modules and packages](https://docs.python.org/3.13/tutorial/modules.html)

**Failure clue** — Tests unexpectedly ask for input during import.

### 1.2.2 · Create and organize Python packages {#practice-4}

A package provides a namespace for related modules. Use explicit relative imports for a sibling module inside a package. [Python 3.13 modules and packages](https://docs.python.org/3.13/tutorial/modules.html)

**Failure clue** — Running the file directly loses its package context.

### 1.3.1 · Manage external packages and project dependencies {#practice-5}

Virtual environments separate project dependencies from unrelated installations. Use the selected interpreter to inspect installed packages. [Python 3.13 venv](https://docs.python.org/3.13/library/venv.html)

**Failure clue** — A dependency is installed but the running interpreter cannot find it.

## Exceptions {#domain-2}

[Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

### 2.1.1 · Handle exception types and inspect exception objects {#practice-6}

A handler can bind the exception object and inspect its arguments. Catch a known parse failure near its source. [Python 3.13 errors and exceptions tutorial](https://docs.python.org/3.13/tutorial/errors.html)

**Failure clue** — A bad field loses all context in a generic error message.

### 2.1.2 · Control exception-handling flow with else and finally {#practice-7}

Else runs after a successful try suite. Finally handles cleanup across normal and exceptional exits. Keep processing in else when its errors should propagate. [Python 3.13 try statement](https://docs.python.org/3.13/reference/compound_stmts.html)

**Failure clue** — An error raised in else bypasses the preceding handlers.

### 2.1.3 · Analyze Python’s exception hierarchy and exception objects {#practice-8}

An exception class can match a handler for its ancestor. Place narrow handlers before broader ones. [Python 3.13 built-in exceptions](https://docs.python.org/3.13/library/exceptions.html)

**Failure clue** — An early Exception clause consumes all ordinary errors.

### 2.1.4 · Raise and propagate exceptions {#practice-9}

Raising propagates a failure to the caller. A bare raise inside a handler preserves the active exception. Reraise after recording diagnostics if recovery is impossible. [Python 3.13 errors and exceptions tutorial](https://docs.python.org/3.13/tutorial/errors.html)

**Failure clue** — A caller proceeds with a missing result after an error was swallowed.

### 2.2.1 · Define and integrate custom exception classes {#practice-10}

A domain exception communicates a meaningful error to callers. Use a dedicated exception for an invalid invoice state. [Python 3.13 errors and exceptions tutorial](https://docs.python.org/3.13/tutorial/errors.html)

**Failure clue** — A caller cannot distinguish a rejected invoice from an unrelated conversion failure.

## Strings {#domain-3}

[Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

### 3.1.1 · Work with character encoding and Unicode code points {#practice-11}

Text contains Unicode code points. Encoding maps them to bytes. Name the encoding when crossing a file boundary. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — A character count is mistaken for the byte length.

### 3.2.1 · Analyze string immutability and comparison behavior {#practice-12}

Strings compare lexicographically and cannot be altered in place. Convert numeric text before comparing quantities. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — Textual sorting puts ten before two.

### 3.2.2 · Classify and validate string contents using is...() methods {#practice-13}

Classification methods test the characters present, not the entire grammar of a number. Use an actual conversion when signed integers are legal. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — A valid negative integer fails a digit-only check.

### 3.2.3 · Analyze string search and ordering behavior {#practice-14}

String search returns a position, and ordering can use a derived comparison key. Use membership when only presence matters. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — A match at position zero is treated as false.

## Object-Oriented Programming {#domain-4}

[Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

### 4.1.1 · Explain the fundamental principles of object-oriented programming {#practice-15}

Objects pair state with operations and can offer common behavior through different implementations. Give each payment type an operation that computes its own fee. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — A long type switch must change for every payment type.

### 4.1.2 · Identify class components and object relationships in Python code {#practice-16}

An instance belongs to a class and can also contain other objects. Model an order holding a customer as composition. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — An order inherits customer behavior it cannot meaningfully perform.

### 4.2.1 · Create and use instance and class variables {#practice-17}

A class attribute is shared until shadowed. Instance attributes can hold independent state. Create each cart’s list during initialization. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — One cart receives another cart’s purchases.

### 4.2.2 · Inspect namespaces and apply name mangling {#practice-18}

A double-leading underscore triggers class-specific name mangling inside a class definition. Use it to reduce accidental collisions in subclasses. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — A subclass reads its own double-underscore attribute expecting the parent value.

### 4.3.1 · Define and invoke instance methods {#practice-19}

Accessing an ordinary method through an instance binds that instance as the first argument. Pass only the remaining arguments on a bound call. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — A method receives the instance twice.

### 4.4.1 · Inspect objects and classes using introspection {#practice-20}

Introspection reveals available names and values at runtime. Use a sentinel when the absence of an attribute differs from a value of None. [Python 3.13 built-in functions](https://docs.python.org/3.13/library/functions.html)

**Failure clue** — A missing field appears identical to an intentionally empty one.

### 4.4.2 · Discover class metadata and inheritance information {#practice-21}

Class metadata exposes immediate parents and the lookup order. Inspect the resolution order when a method comes from an unexpected ancestor. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — Only direct parents are considered during diagnosis.

### 4.5.1 · Build class hierarchies using single inheritance {#practice-22}

A subclass may override an operation while preserving inherited responsibilities. Delegate initial setup through super when the base establishes required state. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — A derived instance lacks the base identifier.

### 4.5.2 · Apply multiple inheritance and resolve diamond-shaped hierarchies {#practice-23}

Cooperative inheritance follows the method resolution order. Use compatible method signatures and one super call per participant. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — A shared ancestor runs twice after explicit calls to both branches.

### 4.5.3 · Use type and identity checks in polymorphic code {#practice-24}

An instance check can include subclasses. Identity compares whether references denote one object. Use identity for a unique sentinel and equality for value comparison. [Python 3.13 built-in functions](https://docs.python.org/3.13/library/functions.html)

**Failure clue** — Two equal lists fail an identity test.

### 4.6.1 · Construct and initialize class instances {#practice-25}

Construction creates an object and initialization sets its state. Put instance validation in the initializer and return no replacement object. [Python3.13 data model](https://docs.python.org/3.13/reference/datamodel.html)

**Failure clue** — An initializer returns the instance explicitly.

### 4.6.2 · Use flexible and safe initialization patterns {#practice-26}

Default arguments are evaluated when a function is defined. Use a None default and allocate a new list for an omitted argument. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — Separate instances unexpectedly share their default history.

## Advanced Python Constructs and I/O {#domain-5}

[Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

### 5.1.1 · Build and filter data structures using comprehensions {#practice-27}

A comprehension transforms each selected input into a result element. Filter invalid values before applying a conversion. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — A transformation runs on an unwanted negative number.

### 5.1.2 · Construct and interpret nested comprehensions {#practice-28}

Comprehension clauses run in the same order as the corresponding nested loops. Put the row loop before the cell loop to flatten by row. [Python 3.13 data structures](https://docs.python.org/3.13/tutorial/datastructures.html)

**Failure clue** — The inner variable is referenced before its row exists.

### 5.2.1 · Perform structural pattern matching with match-case {#practice-29}

Pattern matching selects the first matching case whose guard succeeds. Place specific structures before the wildcard fallback. [Python 3.13 try statement](https://docs.python.org/3.13/reference/compound_stmts.html)

**Failure clue** — A bare name captures an unexpected value.

### 5.2.2 · Use else clauses with loops {#practice-30}

A loop else runs on exhaustion or a false loop condition when execution reaches that point without breaking. Move the no-match result into the loop else. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — The result claims failure after an early successful match.

### 5.3.1 · Define and use lambda functions {#practice-31}

A lambda creates a function from one expression. Use a short key function to sort records by a selected field. [Python 3.13 control flow tutorial](https://docs.python.org/3.13/tutorial/controlflow.html)

**Failure clue** — Tuple sorting compares the name before the score.

### 5.3.2 · Transform and filter iterable data using map() and filter() {#practice-32}

Map produces transformed values and filter retains values that satisfy a predicate. Both return iterators. Materialize once if two passes are necessary. [Python 3.13 built-in functions](https://docs.python.org/3.13/library/functions.html)

**Failure clue** — A second list conversion is unexpectedly empty.

### 5.3.3 · Define and use closures {#practice-33}

A closure can read a variable from an enclosing scope after the creating call returns. Capture the intended loop value with a default parameter when building callbacks. [Python 3.13 names, scope and generators](https://docs.python.org/3.13/tutorial/classes.html)

**Failure clue** — All callbacks see the final loop variable.

### 5.4.1 · Explain Python input/output terminology and modes {#practice-34}

File mode selects reading, writing, appending or creation and distinguishes text from bytes. Use exclusive creation when replacing an existing report would be harmful. [Python 3.13 stream library](https://docs.python.org/3.13/library/io.html)

**Failure clue** — A write operation destroys an earlier report.

### 5.4.2 · Perform text and binary file operations safely {#practice-35}

Text streams decode bytes into strings. Binary streams supply bytes directly. Use binary mode for exact file copies. [Python 3.13 file input and output](https://docs.python.org/3.13/tutorial/inputoutput.html)

**Failure clue** — A text decoder rejects arbitrary binary content.

### 5.4.3 · Navigate and manipulate the filesystem using pathlib {#practice-36}

Path objects compose locations without depending on manual separators. Use a directory path and a relative child name. [Python 3.13 pathlib](https://docs.python.org/3.13/library/pathlib.html)

**Failure clue** — A leading root causes a child path to replace its base.

## Testing, Debugging, Collaborative Development, and AI Assistance {#domain-6}

[Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus)

### 6.1.1 · Apply unit testing concepts using test cases and assertions {#practice-37}

A focused test specifies the expected result for one behavior. Test normal input, a boundary and invalid input separately. [Python 3.13 unittest.mock](https://docs.python.org/3.13/library/unittest.mock.html)

**Failure clue** — The happy path passes while zero behaves incorrectly.

### 6.1.2 · Debug Python programs and identify the causes of defects {#practice-38}

Debugging narrows the gap between a known input and the earliest unexpected state. Inspect values before and after the first suspect branch. [Python 3.13 pdb](https://docs.python.org/3.13/library/pdb.html)

**Failure clue** — The final symptom is patched while the original calculation remains wrong.

### 6.2.1 · Coordinate development work using shared repositories and version control {#practice-39}

A commit records staged changes and a branch tracks a line of development. Review the staged diff before committing a focused change. [Git diff comparisons](https://git-scm.com/docs/git-diff)

**Failure clue** — A local fix remains outside the commit.

### 6.2.2 · Communicate, review, and validate changes in collaborative development workflows {#practice-40}

A reviewable change identifies the problem, evidence and remaining uncertainty. Include a reproduction and the test that demonstrates the fix. [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)

**Failure clue** — Reviewers cannot reproduce a reported behavior.

### 6.3.1 · Use AI-assisted tools to generate and improve Python code {#practice-41}

An AI suggestion is a candidate implementation that can misunderstand the contract. Give a small fictional input and specify output type and edge cases before requesting a change. [Responsible use of GitHub Copilot inline suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions)

**Failure clue** — Generated sorting silently mutates caller data.

### 6.3.2 · Validate and use AI-generated Python code responsibly {#practice-42}

Independent tests check whether an AI proposal meets the stated requirements. Review external dependencies and use synthetic data in prompts. [Responsible use of GitHub Copilot inline suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions)

**Failure clue** — The proposed tests repeat the implementation’s mistaken assumption.

## Hands-on lab

A report consumes a generator twice. The first operation counts items and the second tries to sum them. A second reader must produce the same report independently.

Compare a one-shot iterator, two fresh iterators and a stored tuple. Trace the state after each pass. Inject one malformed value and decide where to catch an exception.

**Expected reasoning** — After consumption the original generator has no more items. A tuple supports multiple passes but retains the data. For a large stream, maintain sum and count together and raise a narrow exception with the input position.

### Local check

Run this exercise with a local Python 3 interpreter. It uses only the standard library. A successful run prints nothing. Change one assertion to test your prediction.

~~~python
def summarize(rows):
    total = count = 0
    for pos, row in enumerate(rows, 1):
        try:
            total += int(row)
        except ValueError as exc:
            raise ValueError(f"Invalid quantity on line {pos}") from exc
        count += 1
    return count, total

stream = (str(n) for n in range(4))
assert summarize(stream) == (4, 6)
assert summarize(stream) == (0, 0)
try:
    summarize(["3", "bad"])
except ValueError as exc:
    assert "line 2" in str(exc) and isinstance(exc.__cause__, ValueError)
else:
    raise AssertionError("Invalid quantity was accepted")
~~~

The assertions passed on Python 3.13.14 during this review. This check covers only this example.

## Knowledge checks

1. [Practice 1](#practice-1) — What name does `import math as m` bind?
2. [Practice 2](#practice-2) — How would you distinguish a local random.py from the standard library module in a fresh interpreter?
3. [Practice 3](#practice-3) — Which condition permits direct execution only?
4. [Practice 4](#practice-4) — How should a sibling import such as `from . import rates` be exercised?
5. [Practice 5](#practice-5) — What should be compared before another installation?
6. [Practice 6](#practice-6) — What does `except ValueError as exc` provide inside the handler?
7. [Practice 7](#practice-7) — If conversion fails and is caught, which suites execute next?
8. [Practice 8](#practice-8) — Does catching LookupError also catch IndexError and KeyError?
9. [Practice 9](#practice-9) — How can a handler report and preserve the failure?
10. [Practice 10](#practice-10) — Which base class suits an ordinary application exception?
11. [Practice 11](#practice-11) — Compare `len('é')` and `len('é'.encode('utf-8'))`.
12. [Practice 12](#practice-12) — Why is `'10' < '2'` true?
13. [Practice 13](#practice-13) — What happens with `'-3'.isdigit()` and `int('-3')`?
14. [Practice 14](#practice-14) — How does `'alpha'.find('a')` differ from a missing letter?
15. [Practice 15](#practice-15) — How could a checkout accept a new payment class without editing its loop?
16. [Practice 16](#practice-16) — Should Order be a subclass of Customer?
17. [Practice 17](#practice-17) — What happens if all instances append to a list defined in the class body?
18. [Practice 18](#practice-18) — How does `__x` in class Base appear in an ordinary instance dictionary?
19. [Practice 19](#practice-19) — For method `add(self,n)`, what matches `obj.add(3)`?
20. [Practice 20](#practice-20) — How can `getattr` distinguish a missing attribute from one set to None?
21. [Practice 21](#practice-21) — Which attribute includes indirect ancestors?
22. [Practice 22](#practice-22) — Does defining a new initializer automatically invoke the base initializer?
23. [Practice 23](#practice-23) — For D(B,C), with B and C inheriting A, what is the simple diamond order?
24. [Practice 24](#practice-24) — Are two separately created empty lists equal and identical?
25. [Practice 25](#practice-25) — What must `__init__` return?
26. [Practice 26](#practice-26) — How can an initializer preserve a deliberately supplied empty list?
27. [Practice 27](#practice-27) — Evaluate `[n*n for n in [-1,0,2] if n >= 0]`.
28. [Practice 28](#practice-28) — Flatten `[[1,2],[3]]` in row order.
29. [Practice 29](#practice-29) — How do you match the literal command quit?
30. [Practice 30](#practice-30) — Does an empty for loop reach its else suite?
31. [Practice 31](#practice-31) — Which key sorts pairs of name and score by score?
32. [Practice 32](#practice-32) — What happens after consuming `map(str,[1,2])` twice?
33. [Practice 33](#practice-33) — What does `[lambda i=i: i for i in range(3)]` preserve?
34. [Practice 34](#practice-34) — What does mode `'x'` do when the target exists?
35. [Practice 35](#practice-35) — What type comes from `read()` on an ordinary file opened with `'rb'`?
36. [Practice 36](#practice-36) — On POSIX, how does joining `/tmp` and `/log` behave?
37. [Practice 37](#practice-37) — How can a test require a particular failure?
38. [Practice 38](#practice-38) — Where would you pause for an invoice total off by one item?
39. [Practice 39](#practice-39) — Which view shows what will enter the next ordinary commit?
40. [Practice 40](#practice-40) — What makes a boundary correction easy to validate?
41. [Practice 41](#practice-41) — Which test reveals unintended mutation?
42. [Practice 42](#practice-42) — How do you check a generated discount rule independently?

## Answers and reasoning

1. It binds m. Call `m.sqrt(16)` to obtain 4.0.
2. Inspect `random.__file__` for this file-backed module and compare its directory with `sys.path`.
3. `if __name__ == '__main__':` guards the call. Importing the module still defines its functions.
4. Import the containing package or run its module with `python -m package.module` from the project root.
5. Compare `sys.executable` and the path reported by that interpreter’s `-m pip --version`.
6. The exception instance. Use its type and message with the field name while omitting confidential input.
7. The matching handler and finally run. Else is skipped.
8. Yes. Put the individual exceptions first when they require different remedies.
9. Record minimal context and execute a bare `raise` within the handler.
10. Derive from `Exception` or an appropriate subclass and catch that specific type at the application boundary.
11. The precomposed character counts as one code point and two UTF-8 bytes.
12. The first differing characters are 1 and 2. Numeric conversion gives the intended order.
13. The sign makes the first result false. The conversion succeeds and returns minus three.
14. It returns zero. Absence returns minus one. Test membership directly or compare with minus one.
15. Call the agreed fee method on each object and test that each implementation honors the same result contract.
16. No. Give Order a customer attribute. An order has a customer.
17. They mutate the same list. Assign a fresh `self.items = []` per instance.
18. It appears as `_Base__x`. Mangling does not provide access control.
19. For a plain class C defining the method, `C.add(obj,3)` supplies the same instance explicitly.
20. Pass a unique sentinel as the default and compare the result by identity.
21. `C.__mro__` records lookup order. `C.__bases__` lists direct parents.
22. No. Call the appropriate superclass initializer when that setup is required.
23. D, B, C, A, object. Cooperative calls follow that order.
24. They are equal and distinct. Use `==` for their contents.
25. None. Returning another value raises TypeError.
26. Use `[] if history is None else history` instead of a general truth test.
27. The filter accepts zero and two, producing `[0,4]`.
28. Use `[cell for row in rows for cell in row]`. The result is `[1,2,3]`.
29. Use `case 'quit':`. An unqualified capture name binds the subject instead.
30. Yes. There is no break, so the no-match path runs.
31. `lambda pair: pair[1]` returns the second field for comparison.
32. The first pass yields two strings and the exhausted iterator yields nothing on the second pass.
33. Each function has a distinct default and yields 0, 1 or 2 when called without arguments.
34. Opening fails with FileExistsError and preserves the old file.
35. Bytes. Use a context manager to release the handle even when processing fails.
36. The second path is absolute, so the result is `/log`. Use a relative child for `/tmp/log`.
37. Wrap the failing call in `self.assertRaises(ValueError)` as a context manager when that is the documented exception.
38. Inspect loop boundaries and the accumulator on each iteration, then add a test for the smallest failing invoice.
39. `git diff --staged` compares the index with the current commit.
40. Provide the exact input and expected result, show the failure on the old revision and rerun the test after the patch.
41. Preserve a copy of the original list, run the function and assert that the input still equals its copy.
42. Derive expected amounts by hand at the threshold and on both sides, then compare those values with the implementation.

## Readiness checklist

- [ ] [Modules and Packages](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Exceptions](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Strings](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Object-Oriented Programming](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Advanced Python Constructs and I/O](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Testing, Debugging, Collaborative Development, and AI Assistance](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| [Apply module import statements and namespace rules](#practice-1) | Imports bind names in the importing namespace. |
| [Inspect module contents and resolve module search paths](#practice-2) | Import resolution uses a search path and may reuse a previously loaded module. |
| [Create and use user-defined modules](#practice-3) | A module can expose functions without running its command-line workflow on import. |
| [Create and organize Python packages](#practice-4) | A package provides a namespace for related modules. |
| [Manage external packages and project dependencies](#practice-5) | Virtual environments separate project dependencies from unrelated installations. |
| [Handle exception types and inspect exception objects](#practice-6) | A handler can bind the exception object and inspect its arguments. |
| [Control exception-handling flow with else and finally](#practice-7) | Else runs after a successful try suite. Finally handles cleanup across normal and exceptional exits. |
| [Analyze Python’s exception hierarchy and exception objects](#practice-8) | An exception class can match a handler for its ancestor. |
| [Raise and propagate exceptions](#practice-9) | Raising propagates a failure to the caller. A bare raise inside a handler preserves the active exception. |
| [Define and integrate custom exception classes](#practice-10) | A domain exception communicates a meaningful error to callers. |
| [Work with character encoding and Unicode code points](#practice-11) | Text contains Unicode code points. Encoding maps them to bytes. |
| [Analyze string immutability and comparison behavior](#practice-12) | Strings compare lexicographically and cannot be altered in place. |
| [Classify and validate string contents using is...() methods](#practice-13) | Classification methods test the characters present, not the entire grammar of a number. |
| [Analyze string search and ordering behavior](#practice-14) | String search returns a position, and ordering can use a derived comparison key. |
| [Explain the fundamental principles of object-oriented programming](#practice-15) | Objects pair state with operations and can offer common behavior through different implementations. |
| [Identify class components and object relationships in Python code](#practice-16) | An instance belongs to a class and can also contain other objects. |
| [Create and use instance and class variables](#practice-17) | A class attribute is shared until shadowed. Instance attributes can hold independent state. |
| [Inspect namespaces and apply name mangling](#practice-18) | A double-leading underscore triggers class-specific name mangling inside a class definition. |
| [Define and invoke instance methods](#practice-19) | Accessing an ordinary method through an instance binds that instance as the first argument. |
| [Inspect objects and classes using introspection](#practice-20) | Introspection reveals available names and values at runtime. |
| [Discover class metadata and inheritance information](#practice-21) | Class metadata exposes immediate parents and the lookup order. |
| [Build class hierarchies using single inheritance](#practice-22) | A subclass may override an operation while preserving inherited responsibilities. |
| [Apply multiple inheritance and resolve diamond-shaped hierarchies](#practice-23) | Cooperative inheritance follows the method resolution order. |
| [Use type and identity checks in polymorphic code](#practice-24) | An instance check can include subclasses. Identity compares whether references denote one object. |
| [Construct and initialize class instances](#practice-25) | Construction creates an object and initialization sets its state. |
| [Use flexible and safe initialization patterns](#practice-26) | Default arguments are evaluated when a function is defined. |
| [Build and filter data structures using comprehensions](#practice-27) | A comprehension transforms each selected input into a result element. |
| [Construct and interpret nested comprehensions](#practice-28) | Comprehension clauses run in the same order as the corresponding nested loops. |
| [Perform structural pattern matching with match-case](#practice-29) | Pattern matching selects the first matching case whose guard succeeds. |
| [Use else clauses with loops](#practice-30) | A loop else runs on exhaustion or a false loop condition when execution reaches that point without breaking. |
| [Define and use lambda functions](#practice-31) | A lambda creates a function from one expression. |
| [Transform and filter iterable data using map() and filter()](#practice-32) | Map produces transformed values and filter retains values that satisfy a predicate. Both return iterators. |
| [Define and use closures](#practice-33) | A closure can read a variable from an enclosing scope after the creating call returns. |
| [Explain Python input/output terminology and modes](#practice-34) | File mode selects reading, writing, appending or creation and distinguishes text from bytes. |
| [Perform text and binary file operations safely](#practice-35) | Text streams decode bytes into strings. Binary streams supply bytes directly. |
| [Navigate and manipulate the filesystem using pathlib](#practice-36) | Path objects compose locations without depending on manual separators. |
| [Apply unit testing concepts using test cases and assertions](#practice-37) | A focused test specifies the expected result for one behavior. |
| [Debug Python programs and identify the causes of defects](#practice-38) | Debugging narrows the gap between a known input and the earliest unexpected state. |
| [Coordinate development work using shared repositories and version control](#practice-39) | A commit records staged changes and a branch tracks a line of development. |
| [Communicate, review, and validate changes in collaborative development workflows](#practice-40) | A reviewable change identifies the problem, evidence and remaining uncertainty. |
| [Use AI-assisted tools to generate and improve Python code](#practice-41) | An AI suggestion is a candidate implementation that can misunderstand the contract. |
| [Validate and use AI-generated Python code responsibly](#practice-42) | Independent tests check whether an AI proposal meets the stated requirements. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PCAP-31-04 outline](https://pythoninstitute.org/pcap-exam-syllabus) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [OpenEDG Python Essentials 2](https://edube.org/study/pe2) | Free course with account. This official course page still names PCAP-31-02/03, so use it for modules, exceptions, strings and OOP as a legacy supplement; it does not establish coverage of 31-04 testing, collaboration or AI objectives. | Provider lists 58 hours |
| [PCAP-31-03 to PCAP-31-04 candidate guide](https://openedg.org/assets/6aec778f8f52c323184479.pdf) | Free official version comparison. Mark changed objectives, then use the current 31-04 outline to decide what to practice. | About 30–45 minutes (library estimate) |
| [Pluralsight Python 3 path](https://www.pluralsight.com/paths/python-3) | Paid subscription. Broad Python courses and labs can supplement classes, exceptions, generators, regex and debugging. The path is not exam-specific and its public course dates are mostly 2022–25; separately study current 31-04 collaboration and AI objectives. | Provider lists 53 hours 10 minutes; select only relevant topics |
| [Learning Python, 6th Edition](https://www.oreilly.com/library/view/learning-python-6th/9781098171292/) | Paid O'Reilly subscription. Broad reference for language, modules, OOP, exceptions and Unicode; the public description targets Python 3.12 and has no 31-04 exam mapping. Use it for selected concepts and cover testing, collaboration and AI with the current outline and other sources. | About 15–25 hours for selected chapters (library estimate) |
| [Python tutorial](https://docs.python.org/3/tutorial/) | Free public documentation Work through packages, classes, file operations and exceptions. The floating Python 3 documentation may differ from the interpreter used for study. | About 12–20 hours of selected chapters and coding (library estimate) |
| [Python unittest reference](https://docs.python.org/3/library/unittest.html) | Free public documentation Write a normal-path test and an expected exception test for the same function. Use your interpreter version. This does not cover the entire collaboration domain. | About 1–2 hours for two small test cases and failure analysis (library estimate) |
