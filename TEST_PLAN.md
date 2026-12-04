
# Lab Equipment Loan System - Test Plan

Student ID: M01144882
Module: UFP0007
Programming Language: Python
Development Environment: Visual Studio Code

## Testing Objective

The purpose of this test plan is to check that the system works correctly, handles invalid inputs and stores equipment and loan records.

## Test Cases

| ID | Test | Data Type | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| T01 | Create equipment | Normal | E001, Lab Equipment | Equipment created and available | Equipment created and available | Pass |
| T02 | Update name | Normal | New Equipment | Name updated | Name updated | Pass |
| T03 | Empty name | Boundary | Empty string | Update rejected | Update rejected | Pass |
| T04 | Borrowing status | Normal | False | Equipment unavailable | Equipment unavailable | Pass |
| T05 | Returning status | Normal | True | Equipment available | Equipment available | Pass |
| T06 | Invalid availability | Invalid | Yes | Value rejected | Value rejected | Pass |
| T07 | Laptop inheritance | Normal | L001, Dell Laptop, Dell | Laptop object created correctly | Correct object created | Pass |
| T08 | Arduino inheritance | Normal | A001, Arduino Kit, Uno | Arduino object created correctly | Correct object created | Pass |

| T09 | Register equipment | Normal | L099, HP Laptop, HP | Equipment added | Equipment added successfully | Pass |
| T10 | Duplicate equipment ID | Invalid | L099 | Duplicate rejected | Duplicate ID rejected | Pass |
| T11 | Search equipment | Normal | L099 | Equipment displayed | Correct equipment displayed | Pass |
| T12 | Search unknown equipment | Invalid | X999 | Equipment not found | Equipment not found | Pass |
| T13 | Borrow equipment | Normal | L099, Test Student | Loan recorded | Loan recorded successfully | Pass |
| T14 | Borrow unavailable equipment | Invalid | L099 | Loan rejected | Borrowing rejected | Pass |
| T15 | Empty borrower name | Boundary | Empty string | Loan rejected | Empty name rejected | Pass |
| T16 | Return equipment | Normal | L099 | Equipment becomes available | Equipment returned successfully | Pass |
| T17 | Return available equipment | Invalid | L099 | Return rejected | Return rejected | Pass |
| T18 | Overdue loan | Normal | Due date three days earlier | Three overdue days displayed | Three overdue days displayed | Pass |
| T19 | CSV persistence | Normal | Restart program | Saved records loaded | Equipment records loaded | Pass |
| T20 | Invalid menu option | Invalid | 99 | Error message and menu continues | Invalid choice rejected | Pass |

## Testing Methods

Automated testing was performed using Python assert statements in test_equipment.py.

Manual testing is used to check menu operations, input validation, loan management and CSV storage.

## Automated Testing Results

All eight automated tests passed successfully.


## Conclusion

A total of 20 tests were carried out, including eight automated tests and twelve manual tests. All 20 tests passed successfully. Normal, boundary and invalid inputs were tested to check the functionality and reliability of the system.

The results show that the tested equipment management, borrowing, returning, overdue detection and CSV storage operations work as expected.
