import time
from sorter import Sorter
from searcher import Searcher

class Experiment:

    def __init__(self):
        self.sorter = Sorter()
        self.searcher = Searcher()

    def measure_sort_time(self, arr: list, sort_type: str) -> int:
        start = time.perf_counter_ns()
        if sort_type == "basic":
            self.sorter.basic_sort(arr)
        elif sort_type == "advanced":
            self.sorter.advanced_sort(arr)
        end = time.perf_counter_ns()
        return end - start

    def measure_search_time(self, arr: list, target: int) -> int:
        start = time.perf_counter_ns()
        self.searcher.search(arr, target)
        end = time.perf_counter_ns()
        return end - start

    def run_all_experiments(self) -> None:
        sizes = {
            "Small  (10)  ": 10,
            "Medium (100) ": 100,
            "Large  (1000)": 1000,
        }

        print("=" * 65)
        print("       Algorithm performance analysis")
        print("       Insertion Sort vs Merge Sort vs Binary Search")
        print("=" * 65)

        print("\nEXPERIMENT 1: Sorting random arrays")
        print("-" * 65)
        print(f"{'Size':<18} {'Insertion Sort':>20} {'Merge Sort':>20}")
        print("-" * 65)
        for label, size in sizes.items():
            arr = self.sorter.generate_random_array(size)
            t_basic = self.measure_sort_time(arr, "basic")
            t_advanced = self.measure_sort_time(arr, "advanced")
            print(f"{label:<18} {t_basic:>16} ns    {t_advanced:>16} ns")

        print("\nEXPERIMENT 2: Sorting sorted arrays")
        print("-" * 65)
        print(f"{'Size':<18} {'Insertion Sort':>20} {'Merge Sort':>20}")
        print("-" * 65)
        for label, size in sizes.items():
            arr = sorted(self.sorter.generate_random_array(size))
            t_basic = self.measure_sort_time(arr, "basic")
            t_advanced = self.measure_sort_time(arr, "advanced")
            print(f"{label:<18} {t_basic:>16} ns    {t_advanced:>16} ns")

        print("\nEXPERIMENT 3: Binary Search performance")
        print("-" * 65)
        print(f"{'Size':<18} {'Target found':>15} {'Time':>20}")
        print("-" * 65)
        for label, size in sizes.items():
            arr = sorted(self.sorter.generate_random_array(size))
            target = arr[size // 2]
            t_search = self.measure_search_time(arr, target)
            idx = self.searcher.search(arr, target)
            print(f"{label:<18} {'index='+str(idx):>15} {t_search:>16} ns")

        print("\n" + "=" * 65)
        print("  Analysis summary ")
        print("=" * 65)
        print("""
  Insertion Sort  -> O(n^2) avg/worst, O(n) best (sorted input)
  Merge Sort      -> O(n log n) always
  Binary Search   -> O(log n) always (requires sorted array)
        """)
        print("=" * 65)