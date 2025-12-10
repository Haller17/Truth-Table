# Discrete Structures (CSCI 220)
# July 2024
# Assignment 1 - Truth Table
# Andrew Haller


# [1] Near the beginning of the program, write the following line to give us access to some important Python packages
import inspect
import pandas as pd
from itertools import product


# [2] Define functions for these logical operators:

def xor(p, q):
    return (p and not q) or (not p and q)


def impl(p, q):
    return not p or q


def bi_impl(p, q):
    return impl(p, q) and impl(q, p)


def rev_impl(p, q):
    return not q or p


# [3] Define a function for each expression that needs to be evaluated. For example, for the Boolean expression "(p ∨ q) ∧ r", you might write:
def f(p, q, r):
    return (p or q) and r


# [4] Define a function func_body(f) that returns the content of the function. This will be used later in the truth table.
def func_body(f):
    body = inspect.getsource(f)  # gets the code
    idx = body.index("return")  # get the part after return
    return body[7 + idx:].strip()


# [5] Define a function truth_table(f) that creates a truth table for a logical function f. Add a comment acknowledging this source: https://stackoverflow.com/questions/29548744/creating-a-truth-table-for-any-expression-in-python :
def truth_table(f):
    values = [list(x) + [f(*x)] for x in product([False, True], repeat=f.__code__.co_argcount)]
    p = pd.DataFrame(values, columns=(list(f.__code__.co_varnames) + [f.__name__]))
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', None)
    return p


#[6] Define a function analyze_truth_table(f) that calls the previous function to generate the truth table, including the evaluated expression, followed by your categorization of the expression as a tautology, contingency, or contradiction.
def analyze_truth_table(f):
    tt = truth_table(f)
    tt_rows = tt.shape[0]
    tt_cols = tt.shape[1]
    tt_vars = tt_cols - 1
    tt_type = None
    last_col = tt.iloc[:, tt_vars]
    if last_col.all():
        tt_type = "Tautology"
    elif last_col.any():
        tt_type = "Contingency"
    else:
        tt_type = "Contradiction"
    b = "".join(["1" if last_col[i] else "0" for i in range(tt_rows)])[::-1]
    print("Name:", f.__name__, func_body(f))
    print("Rows:", tt_rows, "Cols:", tt_cols, "Vars:", tt_vars, "Type:", tt_type)
    print("binary equivalent", b)
    print(tt)
    print()

    return tt, tt_type, tt_vars, tt_rows, tt_cols, b


def is_equivalent(f1, f2):
    return bi_impl(f1, f2)


#[10] Define a function is_equivalent(f1, f2) that determines if two functions are logically equivalent by building the truth tables for both and comparing outputs, or by evaluating f1 ↔ f2 to be a tautology. Test that it works as expected.

def is_equivalent_tt(f1, f2):
    tt1 = truth_table(f1)
    r1, c1 = tt1.shape[0], tt1.shape[1]
    out1 = tt1.iloc[:, c1 - 1]
    tt2 = truth_table(f2)
    r2, c2 = tt2.shape[0], tt2.shape[1]
    out2 = tt2.iloc[:, c2 - 1]
    return r1 == r2 and c1 == c2 and all([out1[i] == out2[i] for i in range(r1)])


#[7] Apply the analyze function to the sixteen possible functions listed at
#https://en.wikipedia.org/wiki/Truth_table#Truth_table_for_all_binary_logical_operators. Label them f0 thru f15, to match the order in Wikipedia. All sixteen should have two propositional variables p and q, even if the function uses only one or the other. Verify that the output matches what is expected.

def f0_false(p, q):
    return False


def f1_nor(p, q):
    return not (p or q)


def f2_conv_nimply(p, q):
    return not p and q


def f3_not_p(p, q):
    return not p


def f4_nimply(p, q):
    return not impl(p, q)


def f5_not_q(p, q):
    return not q


def f6_xor(p, q):
    return xor(p, q)


def f7_nand(p, q):
    return not (p and q)


def f8_and(p, q):
    return p and q


def f9_xnor(p, q):
    return not xor(p, q)


def f10_q(p, q):
    return q


def f11_impl(p, q):
    return not p or q


def f12_p(p, q):
    return p


def f13_reverse_impl(p, q):
    return not q or p


def f14_or(p, q):
    return p or q


def f15_true(p, q):
    return True


# [8] Apply the analyze function to some logical equivalences, the two parts of De Morgan's Laws.
def dm_law1(p, q):
    return bi_impl(not (p or q), not p and not q)  # ~(p | q) ↔ (~p & ~q)


def dm_law2(p, q):
    return bi_impl(not (p and q), not p or not q)  # ~(p & q) ↔ (~p | ~q)


#[9] Create functions and truth tables for three rules of inference: Modus Ponens, Modus Tollen, Hypothetical Syllogism.

#Modus Ponens: ((p → q) & p) → q
#Modus Tollens: ((p → q) & ~q) → ~p
#Hypothetical Syllogism:  ((p → q) & (q → r)) → (p → r)

def mp(p, q):
    return impl(impl(p, q) and p, q)


def mt(p, q):
    return impl((impl(p, q) and not q), not p)


def hs(p, q, r):
    return impl(impl(p, q) and impl(q, r), impl(p, r))


# [3] Define a function main() which will be the springboard for the execution of all other code in this assignment.
def main():
    funcs = [f, dm_law1, dm_law2, mp, mt, hs]
    for func in funcs:
        analyze_truth_table(func)

    funcs2 = [f0_false, f1_nor, f2_conv_nimply, f3_not_p, f4_nimply, f5_not_q, f6_xor,f7_nand, f8_and, f9_xnor,f10_q,
              f11_impl, f12_p, f13_reverse_impl, f14_or, f15_true]
    for func in funcs2:
        analyze_truth_table(func)



# [4] Add these lines just below the main() function to ensure that importing of this module into another program will not automatically run it.
if __name__ == "__main__":
    main()
