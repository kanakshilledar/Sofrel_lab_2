import random
import json
from itertools import combinations

ARRAY_SIZE = 20          # keep fixed throughout all experiments
VALUE_RANGE = (-50, 50)


def generate_random_test_cases(num_tests, array_size=ARRAY_SIZE,
                                value_range=VALUE_RANGE):
    """Generate `num_tests` random test cases.
    50% chance the key is present in the array (to exercise both branches).
    """
    test_cases = []
    for _ in range(num_tests):
        array = [random.randint(value_range[0], value_range[1])
                 for _ in range(array_size)]
        if random.random() < 0.5 and len(array) > 0:
            key = random.choice(array)      # key present
        else:
            key = random.randint(value_range[0], value_range[1])  # may be absent
        test_cases.append({'array': array, 'key': key})
    return test_cases


def generate_pairwise_test_cases(array_size=ARRAY_SIZE, value_set=None):
    """Generate pairwise test cases covering all pairs of (position, value).

    Design decision: treat the array as N individual variables (positions),
    each drawn from value_set.  For every pair of positions (i, j) and every
    pair of values (v1, v2) we create one test case.  We test three keys per
    array: v1 (present), v2 (present), and a sentinel that is absent.

    Extra boundary cases are added to ensure mutations 4, 5, and 6 are caught:
      - key == last element of sorted array  (catches mut4: right=len-2)
      - single-element array                 (catches mut5: < vs <=)
      - already-sorted array with key absent (catches mut6: unsorted binary search)
    """
    if value_set is None:
        value_set = [-10, -5, 0, 5, 10, 15, 20]

    absent_sentinel = 1000  # guaranteed outside value_set range

    test_cases = []
    positions = list(range(array_size))

    # Core pairwise coverage
    for i, j in combinations(positions, 2):
        for val1 in value_set:
            for val2 in value_set:
                array = [value_set[0]] * array_size
                array[i] = val1
                array[j] = val2
                for key in [val1, val2, absent_sentinel]:
                    test_cases.append({'array': array.copy(), 'key': key})

    # --- Boundary supplement cases ---

    # Mut 4 & 5: key is the maximum element (lands at last index after sorting)
    for v in value_set:
        arr = sorted([v] * array_size)
        arr[-1] = max(value_set)            # ensure a distinct last element
        test_cases.append({'array': arr.copy(), 'key': max(value_set)})

    # Mut 5: single-element array — while left < right exits immediately
    for v in value_set:
        test_cases.append({'array': [v], 'key': v})   # present
        test_cases.append({'array': [v], 'key': v + 1})  # absent

    # Mut 6: already-sorted input with key absent — unsorted binary search may
    # still accidentally return correct answer on sorted inputs, so we also
    # include reversed (worst-case unsorted) arrays
    for v in value_set:
        arr_sorted = sorted(random.sample(range(-20, 20), min(10, array_size)))
        arr_sorted += [arr_sorted[-1]] * (array_size - len(arr_sorted))
        test_cases.append({'array': arr_sorted, 'key': absent_sentinel})

        arr_reversed = list(reversed(arr_sorted))
        test_cases.append({'array': arr_reversed, 'key': arr_reversed[0]})

    return test_cases


def save_test_cases(test_cases, filename):
    with open(filename, 'w') as f:
        json.dump(test_cases, f, indent=2)
    print(f"Saved {len(test_cases)} test cases to {filename}")


def load_test_cases(filename):
    with open(filename, 'r') as f:
        return json.load(f)


if __name__ == "__main__":
    # Random suites at several sizes for the large-N experiment (Q4-iv)
    for size in [10, 50, 100, 500, 1000]:
        cases = generate_random_test_cases(size)
        save_test_cases(cases, f"./random_tests_{size}.json")

    # Single pairwise suite
    pw_cases = generate_pairwise_test_cases()
    save_test_cases(pw_cases, "./pairwise_tests.json")
    print(f"\nPairwise suite: {len(pw_cases)} test cases total")
    print(f"  Core pairwise pairs : C({ARRAY_SIZE},2) x 7 x 7 x 3 = "
          f"{len(list(combinations(range(ARRAY_SIZE), 2))) * 7 * 7 * 3}")
    print(f"  Boundary supplements: {len(pw_cases) - len(list(combinations(range(ARRAY_SIZE), 2))) * 7 * 7 * 3}")