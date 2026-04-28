from sorter import Sorter
from searcher import Searcher
from experiment import Experiment

def main():
    sorter = Sorter()
    searcher = Searcher()
    experiment = Experiment()

    print ("=" * 65)
    print (" Algorithm demonstration (small array)")
    print ("=" * 65)

    demo_arr = sorter.generate_random_array(10)

    sorter.print_array(demo_arr, "Original array")
    sorted_basic = sorter.basic_sort(demo_arr)
    sorter.print_array(sorted_basic, "Insertion sort")

    sorted_advanced = sorter.advanced_sort(demo_arr)
    sorter.print_array(sorted_advanced, "Merge sort      ")
    print()

    sorted_arr = sorted_advanced
    target = sorted_arr[5]

    result_idx = searcher.search(sorted_arr, target)
    print(f"Binary Search: looking for {target} → found at index {result_idx}")

    missing = searcher.search(sorted_arr, -999)

    print(f"Binary Search: looking for -999 → result: {missing} (not found)")

    print()
    experiment.run_all_experiments()

if __name__ == "__main__":
    main()