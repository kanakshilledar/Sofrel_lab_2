def sort_array(A):
    if A is None:
        raise ValueError("Array cannot be None")
    result = A.copy()
    n = len(result)
    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


def verify_sorted(A, result):
    """Oracle from Q2 sorting postcondition:
       - same length as input
       - elements in ascending order
       - result is a permutation of input
    """
    if A is None or result is None:
        return False
    if len(A) != len(result):
        return False
    for i in range(len(result) - 1):
        if result[i] > result[i + 1]:
            return False
    # permutation check: every value appears same number of times
    if sorted(A) != sorted(result):
        return False
    return True


def binary_search_membership(A, key):
    if A is None:
        raise ValueError("Array cannot be None")
    if len(A) == 0:
        return False
    left = 0
    right = len(A) - 1
    while left <= right:
        x = (left + right) // 2
        if key < A[x]:
            right = x - 1
        elif key > A[x]:
            left = x + 1
        else:
            return True
    return False


def verify_membership(A, key, result):
    """Oracle from Q2 membership postcondition:
       result <==> (exists i such that A[i] == key)
    """
    if A is None:
        return False
    key_exists = key in A
    return result == key_exists


def membership_unsorted(A, key):
    """Program (iii): membership on unsorted array.
       Sorts first, then runs binary search on the SORTED array.
    """
    if A is None:
        raise ValueError("Array cannot be None")
    # FIX: was passing A (unsorted) to binary_search — must pass sorted_arr
    sorted_arr = sort_array(A)
    if not verify_sorted(A, sorted_arr):
        raise Exception("Sort verification failed")
    result = binary_search_membership(sorted_arr, key)   # <-- fixed
    if not verify_membership(A, key, result):
        raise Exception("Membership check failed")
    return result


if __name__ == "__main__":
    test_arrays_sorting = [
        [5, 2, 8, 1, 9],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [1],
        [],
        [3, 3, 3, 3],
        [10, -5, 3, 0, 7]
    ]

    for arr in test_arrays_sorting:
        result = sort_array(arr)
        is_valid = verify_sorted(arr, result)
        print(f"Input: {arr}")
        print(f"Output: {result}")
        print(f"Valid: {is_valid}\n")

    test_arrays_membership = [
        ([1, 2, 3, 4, 5], 3, True),
        ([1, 2, 3, 4, 5], 6, False),
        ([1, 2, 3, 4, 5], 1, True),
        ([1, 2, 3, 4, 5], 5, True),
        ([1, 2, 3, 4, 5], 0, False),
        ([], 1, False),
        ([5], 5, True),
        ([5], 3, False),
        ([1, 3, 5, 7, 9, 11], 7, True),
        ([1, 3, 5, 7, 9, 11], 8, False)
    ]

    for arr, key, expected in test_arrays_membership:
        result = binary_search_membership(arr, key)
        is_valid = verify_membership(arr, key, result)
        print(f"Array: {arr}, Key: {key}")
        print(f"Result: {result}, Expected: {expected}, Valid: {is_valid}\n")