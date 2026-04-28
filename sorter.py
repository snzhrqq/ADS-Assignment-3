import random

class Sorter:

    def basic_sort(self, arr: list) -> list:
        arr = arr.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    def advanced_sort(self, arr: list) -> list:
        arr = arr.copy()
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self.advanced_sort(arr[:mid])
        right = self.advanced_sort(arr[mid:])
        return self._merge(left, right)

    def _merge(self, left: list, right: list) -> list:
        result = []
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def print_array(self, arr: list, label: str = "") -> None:
        if label:
            print(f"{label}: ", end="")
        print(arr)

    def generate_random_array(self, size: int) -> list:
        return [random.randint(0, 9999) for _ in range(size)]