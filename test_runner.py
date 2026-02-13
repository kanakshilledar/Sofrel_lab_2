

import json
import sys
from code_to_test import verify_membership, verify_sorted
from mutations import membership_unsorted_mut1, membership_unsorted_mut2, membership_unsorted_mut3, membership_unsorted_mut4, membership_unsorted_mut5, integration_mutation6


def load_test_cases(filename):
    """Load test cases from JSON file"""
    with open(filename, 'r') as f:
        return json.load(f)



def run_test_suite(mutation_func, test_cases):
    
    tests_executed = 0
    
    for i, test_case in enumerate(test_cases):
            
        tests_executed += 1
        array = test_case['array']
        key = test_case['key']
        
        try:
            mutation_func(array, key)
                
        except Exception as e:
            # Error found (exception/crash)
            return tests_executed, True, f"Exception: {str(e)}"
        
        # print(f"Completed {tests_executed} test cases")
    
    # Ran all tests without finding error
    return tests_executed, False, None


def benchmark_all_mutations():
    """
    Benchmark all mutations against random and pairwise testing.
    Generate the comparison table.
    """
    print("=" * 80)
    print("BENCHMARKING MUTATIONS: Random vs Pairwise Testing")
    print("=" * 80)
    
    # Load test suites
    random_tests_500 = load_test_cases('./random_tests_1000.json')
    pairwise_tests = load_test_cases('./pairwise_tests.json')
    
    print(f"\nTest Suite Sizes:")
    print(f"  Random: {len(random_tests_500)} tests")
    print(f"  Pairwise: {len(pairwise_tests)} tests")
    print()
    
    # Results table
    results = []
    
    mutations = [membership_unsorted_mut1, membership_unsorted_mut2, membership_unsorted_mut3, membership_unsorted_mut4, membership_unsorted_mut5, integration_mutation6]

    for mutation_id in range(6):
        mutation_func = mutations[mutation_id]
        
        print(f"\nTesting Mutation {mutation_id + 1}")
        print("-" * 80)
        
        # Test with random (using 1000 test suite, running multiple times)
        print("  Running random tests...")
        random_count, random_found, random_msg = run_test_suite(
            mutation_func, random_tests_500
        )
        
        
        # Test with pairwise (single run since it's deterministic)
        print("  Running pairwise tests...")
        pairwise_count, pairwise_found, pairwise_msg = run_test_suite(
            mutation_func, pairwise_tests
        )
        
        # Store results
        results.append({
            'mutation_id': mutation_id,
            'random_count': random_count if random_found else "Not found",
            'random_error_found': random_found,
            'pairwise_min': pairwise_count if pairwise_found else "Not found",
            'pairwise_error_found': pairwise_found,
            'random_error_msg': random_msg,
            'pairwise_error_msg': pairwise_msg
        })
        
        print(f"  Random: {'%.1f' % random_count if random_found else 'Not found'}")
        print(f"  Error: {random_msg}")
        print(f"  Pairwise: {pairwise_count if pairwise_found else 'Not found'}")
        print(f"  Error: {pairwise_msg}")
    
    return results


def print_results_table(results):
    """Print results in a formatted table"""
    print("\n" + "=" * 80)
    print("RESULTS TABLE: Number of Test Cases to Find Each Error")
    print("=" * 80)
    print()
    print(f"{'Mutation':<10} {'Random (avg)':<15} {'Pairwise (min)':<15}")
    print("-" * 80)
    
    for r in results:
        mutation_label = f"Mut {r['mutation_id']}"
        random_val =  str(r['random_count'])
        pairwise_val = str(r['pairwise_min'])
        
        print(f"{mutation_label:<10} {random_val:<15} {pairwise_val:<15}")


benchmark_all_mutations()