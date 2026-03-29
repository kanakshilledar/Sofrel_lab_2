from code_to_test import sort_array, verify_sorted, binary_search_membership, verify_membership


# ---------------------------------------------------------------------------
# Mutated sort functions (injected into program i)
# ---------------------------------------------------------------------------

def sort_array_mutation1(A):
    """Mutation 1 (sort): comparison flipped — sorts descending instead of ascending."""
    if A is None:
        raise ValueError("Array cannot be None")
    result = A.copy()
    n = len(result)
    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] < result[j + 1]:   # BUG: < instead of >
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


def sort_array_mutation2(A):
    """Mutation 2 (sort): inner loop bound is n-i instead of n-i-1
       — causes IndexError on any array with 2+ elements."""
    if A is None:
        raise ValueError("Array cannot be None")
    result = A.copy()
    n = len(result)
    for i in range(n):
        for j in range(0, n - i):           # BUG: off-by-one, accesses result[n]
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


def sort_array_mutation3(A):
    """Mutation 3 (sort): inner loop starts at 1 instead of 0
       — first element is never compared, so the minimum is never bubbled to front."""
    if A is None:
        raise ValueError("Array cannot be None")
    result = A.copy()
    n = len(result)
    for i in range(n):
        for j in range(1, n - i - 1):      # BUG: starts at 1, skips index 0
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


# ---------------------------------------------------------------------------
# Mutated binary search functions (injected into program ii)
# ---------------------------------------------------------------------------

def binary_search_membership_mutation4(A, key):
    """Mutation 4 (binary search): right initialised to len-2 instead of len-1
       — last element is never reachable."""
    if A is None:
        raise ValueError("Array cannot be None")
    if len(A) == 0:
        return False
    left = 0
    right = len(A) - 2                     # BUG: last element excluded
    while left <= right:
        x = (left + right) // 2
        if key < A[x]:
            right = x - 1
        elif key > A[x]:
            left = x + 1
        else:
            return True
    return False


def binary_search_membership_mutation5(A, key):
    """Mutation 5 (binary search): loop condition is < instead of <=
       — single-element arrays and boundary elements are missed."""
    if A is None:
        raise ValueError("Array cannot be None")
    if len(A) == 0:
        return False
    left = 0
    right = len(A) - 1
    while left < right:                    # BUG: should be left <= right
        x = (left + right) // 2
        if key < A[x]:
            right = x - 1
        elif key > A[x]:
            left = x + 1
        else:
            return True
    return False


# ---------------------------------------------------------------------------
# Integration mutation (injected between program i and ii)
# ---------------------------------------------------------------------------

def sort_array_mutation6(A):
    """Mutation 6 (integration): returns the ORIGINAL unsorted array instead
       of a sorted copy — binary search then operates on unsorted data."""
    if A is None:
        raise ValueError("Array cannot be None")
    return A.copy()                        # BUG: no sorting performed


# ---------------------------------------------------------------------------
# Combined program (iii) wrappers — one per mutation
# Each raises an exception when the oracle detects a wrong result,
# which test_runner.py treats as "error found".
# ---------------------------------------------------------------------------

def membership_unsorted_mut1(A, key):
    """Uses sort mutation 1 (descending sort) — verify_sorted catches it."""
    if A is None:
        raise ValueError("Array cannot be None")
    sorted_arr = sort_array_mutation1(A)
    if not verify_sorted(A, sorted_arr):
        raise Exception("Mut1: sort produced wrong order")
    result = binary_search_membership(sorted_arr, key)
    if not verify_membership(A, key, result):
        raise Exception("Mut1: membership result wrong")


def membership_unsorted_mut2(A, key):
    """Uses sort mutation 2 (index out of bounds) — raises IndexError."""
    if A is None:
        raise ValueError("Array cannot be None")
    sorted_arr = sort_array_mutation2(A)   # crashes on len >= 2
    if not verify_sorted(A, sorted_arr):
        raise Exception("Mut2: sort produced wrong order")
    result = binary_search_membership(sorted_arr, key)
    if not verify_membership(A, key, result):
        raise Exception("Mut2: membership result wrong")


def membership_unsorted_mut3(A, key):
    """Uses sort mutation 3 (skips index 0) — verify_sorted catches it."""
    if A is None:
        raise ValueError("Array cannot be None")
    sorted_arr = sort_array_mutation3(A)
    if not verify_sorted(A, sorted_arr):
        raise Exception("Mut3: sort produced wrong order")
    result = binary_search_membership(sorted_arr, key)
    if not verify_membership(A, key, result):
        raise Exception("Mut3: membership result wrong")


def membership_unsorted_mut4(A, key):
    """Uses binary search mutation 4 (right = len-2) — verify_membership
       catches it when key is the last element of the sorted array."""
    if A is None:
        raise ValueError("Array cannot be None")
    sorted_arr = sort_array(A)
    if not verify_sorted(A, sorted_arr):
        raise Exception("Mut4: sort produced wrong order")
    result = binary_search_membership_mutation4(sorted_arr, key)
    if not verify_membership(A, key, result):
        raise Exception("Mut4: membership result wrong")


def membership_unsorted_mut5(A, key):
    """Uses binary search mutation 5 (< instead of <=) — verify_membership
       catches it when key is the only or boundary element."""
    if A is None:
        raise ValueError("Array cannot be None")
    sorted_arr = sort_array(A)
    if not verify_sorted(A, sorted_arr):
        raise Exception("Mut5: sort produced wrong order")
    result = binary_search_membership_mutation5(sorted_arr, key)
    if not verify_membership(A, key, result):
        raise Exception("Mut5: membership result wrong")


def integration_mutation6(A, key):
    """Uses integration mutation 6: 'sort' returns unsorted array, so binary
       search runs on unsorted data — verify_membership catches wrong results."""
    if A is None:
        raise ValueError("Array cannot be None")
    # sort_array_mutation6 returns A unsorted — binary search may give wrong answer
    sorted_arr = sort_array_mutation6(A)
    # NOTE: we do NOT call verify_sorted here (the unsorted array trivially
    # passes verify_sorted for already-sorted inputs), so we rely on the
    # membership oracle to detect failures on inputs where unsorted binary
    # search produces the wrong answer.
    result = binary_search_membership(sorted_arr, key)
    if not verify_membership(A, key, result):
        raise Exception("Mut6: integration error — binary search on unsorted data gave wrong result")