from code_to_test import sort_array, verify_sorted, binary_search_membership, verify_membership

def sort_array_mutation1(A):
    if A is None:
        raise ValueError("Array cannot be None")
    
    #just bubble sort it
    result = A.copy()
    n = len(result)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] < result[j + 1]: #should sort backwards
                result[j], result[j + 1] = result[j + 1], result[j]
    
    return result

def sort_array_mutation2(A):
    if A is None:
        raise ValueError("Array cannot be None")
    
    #just bubble sort it
    result = A.copy()
    n = len(result)
    
    for i in range(n):
        for j in range(0, n - i): # should crash due to out of bounds access
            if result[j] > result[j + 1]: 
                result[j], result[j + 1] = result[j + 1], result[j]
    
    return result

def sort_array_mutation3(A):
    if A is None:
        raise ValueError("Array cannot be None")
    
    #just bubble sort it
    result = A.copy()
    n = len(result)
    
    for i in range(n):
        for j in range(1, n - i - 1): #will not sort first elem
            if result[j] > result[j + 1]: 
                result[j], result[j + 1] = result[j + 1], result[j]
    
    return result


def binary_search_membership_mutation4(A, key):

    if A is None:
        raise ValueError("Array cannot be None")
    
    if len(A) == 0:
        return False
    
    left = 0
    right = len(A) - 2 #will fail if last element
    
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

def integration_mutation6(A, key):
    if A is None:
        raise ValueError("Array cannot be None")
    
    #no sorting 
    return binary_search_membership(A, key)

def membership_unsorted_mut1(A, key):
    if A is None:
        raise ValueError("Array cannot be None")

    sorted = sort_array_mutation1(A)
    if not verify_sorted(A, sorted):
        raise Exception("Array not sorted")

    result = binary_search_membership(A, key)
    if not verify_membership(A, key, result):
        raise Exception("Membership check failed")
    
def membership_unsorted_mut2(A, key):
    if A is None:
        raise ValueError("Array cannot be None")

    sorted = sort_array_mutation2(A)
    if not verify_sorted(A, sorted):
        raise Exception("Array not sorted")

    result = binary_search_membership(A, key)
    if not verify_membership(A, key, result):
        raise Exception("Membership check failed")

def membership_unsorted_mut3(A, key):
    if A is None:
        raise ValueError("Array cannot be None")

    sorted = sort_array_mutation3(A)
    if not verify_sorted(A, sorted):
        raise Exception("Array not sorted")

    result = binary_search_membership(A, key)
    if not verify_membership(A, key, result):
        raise Exception("Membership check failed")
    
def membership_unsorted_mut4(A, key):
    if A is None:
        raise ValueError("Array cannot be None")

    sorted = sort_array(A)
    if not verify_sorted(A, sorted):
        raise Exception("Array not sorted")

    result = binary_search_membership_mutation4(A, key)
    if not verify_membership(A, key, result):
        raise Exception("Membership check failed")
    
def membership_unsorted_mut5(A, key):
    if A is None:
        raise ValueError("Array cannot be None")

    sorted = sort_array(A)
    if not verify_sorted(A, sorted):
        raise Exception("Array not sorted")

    result = binary_search_membership_mutation5(A, key)
    if not verify_membership(A, key, result):
        raise Exception("Membership check failed")
    
