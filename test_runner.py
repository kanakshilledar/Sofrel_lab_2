import json
import random
import statistics
from code_to_test import verify_membership, verify_sorted
from mutations import (
    membership_unsorted_mut1,
    membership_unsorted_mut2,
    membership_unsorted_mut3,
    membership_unsorted_mut4,
    membership_unsorted_mut5,
    integration_mutation6,
)

RANDOM_RUNS = 30   # number of shuffled runs to average for random testing

MUTATION_DESCRIPTIONS = [
    "Mut 1 — Sort comparison flipped (< instead of >): bubble sort produces descending order.",
    "Mut 2 — Sort inner loop bound n-i instead of n-i-1: IndexError on arrays of length >= 2.",
    "Mut 3 — Sort inner loop starts at 1 instead of 0: minimum element never bubbled to front.",
    "Mut 4 — Binary search right=len-2 instead of len-1: last element of sorted array unreachable.",
    "Mut 5 — Binary search loop condition < instead of <=: single-element / boundary lookups fail.",
    "Mut 6 — Integration: 'sort' returns unsorted copy, binary search operates on unsorted data.",
]


def load_test_cases(filename):
    with open(filename, 'r') as f:
        return json.load(f)


def run_test_suite(mutation_func, test_cases):
    """Run test cases in order until the first failure.
    Returns (tests_executed, error_found, error_message).
    """
    for i, test_case in enumerate(test_cases, start=1):
        array = test_case['array']
        key = test_case['key']
        try:
            mutation_func(array, key)
        except Exception as e:
            return i, True, str(e)
    return len(test_cases), False, None


def benchmark_random(mutation_func, test_cases, runs=RANDOM_RUNS):
    """Run the random suite `runs` times with a fresh shuffle each time.
    Returns the average number of test cases executed before the error is found,
    or None if the error was never found in any run.
    """
    detections = []
    not_found_runs = 0
    for _ in range(runs):
        shuffled = test_cases.copy()
        random.shuffle(shuffled)
        count, found, _ = run_test_suite(mutation_func, shuffled)
        if found:
            detections.append(count)
        else:
            not_found_runs += 1

    if not detections:
        return None, not_found_runs
    return statistics.mean(detections), not_found_runs


def benchmark_pairwise(mutation_func, test_cases):
    """Run pairwise suite once (deterministic).
    Returns the minimum (first) test case index that finds the error, or None.
    """
    count, found, msg = run_test_suite(mutation_func, test_cases)
    if found:
        return count, msg
    return None, None


def benchmark_all_mutations():
    print("=" * 72)
    print("BENCHMARKING: Random (avg over 30 runs) vs Pairwise (min)")
    print("=" * 72)

    random_tests = load_test_cases('./random_tests_1000.json')
    pairwise_tests = load_test_cases('./pairwise_tests.json')

    print(f"\nRandom suite : {len(random_tests)} tests  "
          f"(shuffled {RANDOM_RUNS}x for averaging)")
    print(f"Pairwise suite: {len(pairwise_tests)} tests\n")

    mutations = [
        membership_unsorted_mut1,
        membership_unsorted_mut2,
        membership_unsorted_mut3,
        membership_unsorted_mut4,
        membership_unsorted_mut5,
        integration_mutation6,
    ]

    results = []
    for idx, (mut_func, description) in enumerate(
            zip(mutations, MUTATION_DESCRIPTIONS), start=1):

        print(f"  Testing Mutation {idx}: {description.split('—')[0].strip()}")

        avg, not_found = benchmark_random(mut_func, random_tests)
        pw_min, pw_msg = benchmark_pairwise(mut_func, pairwise_tests)

        random_str  = f"{avg:.1f}" if avg is not None else "Not found"
        pairwise_str = str(pw_min) if pw_min is not None else "Not found"

        if not_found > 0:
            random_str += f" ({not_found}/{RANDOM_RUNS} runs: not found)"

        results.append({
            'id':          idx,
            'description': description,
            'random_avg':  random_str,
            'pairwise_min': pairwise_str,
        })

    return results


def print_results_table(results):
    print("\n" + "=" * 72)
    print("RESULTS TABLE")
    print("=" * 72)
    col_w = 22
    print(f"\n{'Mutation':<10} {'Random (avg tests)':<{col_w}} {'Pairwise (min tests)':<{col_w}}")
    print("-" * (10 + col_w * 2))
    for r in results:
        print(f"{'Mut ' + str(r['id']):<10} {r['random_avg']:<{col_w}} {r['pairwise_min']:<{col_w}}")

    print("\nMutation descriptions:")
    for r in results:
        print(f"  Mut {r['id']}: {r['description']}")


if __name__ == "__main__":
    results = benchmark_all_mutations()
    print_results_table(results)