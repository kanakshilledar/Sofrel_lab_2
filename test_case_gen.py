import random
import json
from itertools import combinations


def generate_random_test_cases(num_tests, array_size, value_range=(-50, 50)):
   
    test_cases = []
    
    for _ in range(num_tests):
        array = [random.randint(value_range[0], value_range[1]) 
                 for _ in range(array_size)]
        
        if random.random() < 0.5 and len(array) > 0:
            key = random.choice(array)
        else:
            key = random.randint(value_range[0], value_range[1])
        
        test_cases.append({
            'array': array,
            'key': key
        })
    
    return test_cases

def generate_pairwise_test_cases(array_size, value_set=None):
    
    if value_set is None:
        value_set = [-10, -5, 0, 5, 10, 15, 20] #k is 7 here default val is -10
    
    test_cases = []
    
    positions = list(range(array_size))
    
    for i, j in combinations(positions, 2):
        for val1 in value_set:
            for val2 in value_set:
                array = [value_set[0]] * array_size  
                array[i] = val1
                array[j] = val2
                
                #test present as val 1 val 2 and absent (is 1000 too hard codey)
                for key in [val1, val2, 1000]:
                    test_cases.append({
                        'array': array.copy(),
                        'key': key
                    })
    
    
    return test_cases


def save_test_cases(test_cases, filename):
    with open(filename, 'w') as f:
        json.dump(test_cases, f, indent=2)
    print(f"Saved {len(test_cases)} test cases to {filename}")


def load_test_cases(filename):
    with open(filename, 'r') as f:
        return json.load(f)


if __name__ == "__main__":

    sizes = [10, 50, 100, 500, 1000]
    array_size = 20  
    
    for size in sizes:
        test_cases = generate_random_test_cases(size, array_size)
        filename = f"./random_tests_{size}.json"
        save_test_cases(test_cases, filename)

    test_cases = generate_pairwise_test_cases(array_size)
    filename = "./pairwise_tests.json"
    save_test_cases(test_cases, filename)
    
    print(f"\nGenerated {len(test_cases)} pairwise test cases")