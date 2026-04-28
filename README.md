# Assignment 3: Sorting and Searching Algorithm Analysis

## A. Project Overview

This project implements and compares three fundamental algorithms:
- **Insertion Sort** (basic sorting) — O(n²)
- **Merge Sort** (advanced sorting) — O(n log n)
- **Binary Search** (searching) — O(log n)

The goal is to measure execution time across different array sizes and input types, and verify whether real-world results match theoretical Big-O expectations.

---

## B. Algorithm Descriptions

### 1. Insertion Sort (Basic Sort)
Iterates through the array. For each element, it finds the correct position among the already-sorted elements to its left and inserts it there — like sorting a hand of cards.

- **Best case**: O(n) — when the array is already sorted
- **Average/Worst case**: O(n²)

### 2. Merge Sort (Advanced Sort)
Divide and conquer. Recursively splits the array in half, sorts each half, then merges the two sorted halves back together.

- **All cases**: O(n log n)
- Uses extra memory for the merge step

### 3. Binary Search
Works like looking up a word in a dictionary. Checks the middle element, then discards the half that can't contain the target. **Requires a sorted array.**

- **All cases**: O(log n)
- Returns the index of the target, or -1 if not found

---

## C. Experimental Results

### Experiment 1: Sorting RANDOM arrays

| Array Size | Insertion Sort | Merge Sort |
|------------|---------------|------------|
| Small (10) | ~3,500 ns | ~9,000 ns |
| Medium (100) | ~100,000 ns | ~105,000 ns |
| Large (1000) | ~13,000,000 ns | ~1,300,000 ns |

### Experiment 2: Sorting SORTED arrays

| Array Size | Insertion Sort | Merge Sort |
|------------|---------------|------------|
| Small (10) | ~2,900 ns | ~11,000 ns |
| Medium (100) | ~7,000 ns | ~79,000 ns |
| Large (1000) | ~64,000 ns | ~940,000 ns |

### Experiment 3: Binary Search

| Array Size | Result | Time |
|------------|--------|------|
| Small (10) | index=5 | ~1,800 ns |
| Medium (100) | index=50 | ~1,100 ns |
| Large (1000) | index=500 | ~3,200 ns |

---

## D. Screenshots

<img width="1363" height="877" alt="Screenshot 2026-04-28 231625" src="https://github.com/user-attachments/assets/9945a8c7-bc02-4776-a7db-b3641564b058" />
<img width="1422" height="509" alt="Screenshot 2026-04-28 231706" src="https://github.com/user-attachments/assets/7ef0ce7c-d6bd-4262-bb30-b280442aa916" />
<img width="1326" height="844" alt="image" src="https://github.com/user-attachments/assets/6e3144c7-ace2-4dec-83f0-fe616170178a" />
<img width="1589" height="916" alt="image" src="https://github.com/user-attachments/assets/0ba002fb-3cbd-4ef4-9888-dc9e8591be19" />



---

## E. Analysis Questions

**Which sorting algorithm performed faster?**  
For large random arrays, Merge Sort is ~10x faster due to O(n log n) vs O(n²). For already-sorted arrays, Insertion Sort is significantly faster because it only needs one pass — O(n) best case.

**How does performance change with input size?**  
Insertion Sort degrades quadratically (1000 elements took ~200x longer than 100). Merge Sort degrades much more slowly (logarithmically). Binary Search barely changes at all — searching 1000 elements takes almost the same time as 10.

**How does sorted vs unsorted data affect performance?**  
Insertion Sort improves dramatically on sorted data (O(n) instead of O(n²)). Merge Sort is unaffected — it always performs O(n log n). This is Insertion Sort's key advantage for nearly-sorted data.

**Do results match expected Big-O?**  
Yes. The ~10x improvement of Merge Sort at n=1000 matches the theoretical ratio of n²/n log n. Binary Search times barely increase across sizes, confirming O(log n).

**Why does Binary Search require a sorted array?**  
Binary Search works by eliminating half the remaining elements each step. This only works if elements are in order — otherwise you can't know which half contains the target.

---

## E. Reflection

Working on this project made the difference between O(n²) and O(n log n) very concrete. On paper, these are just mathematical expressions, but seeing Insertion Sort take 13 million nanoseconds while Merge Sort finishes in 1.3 million on the same 1000-element array makes the gap feel real.

The most surprising finding was Insertion Sort's behavior on sorted arrays — it actually beat Merge Sort by over 10x at n=1000 in that case. This shows that Big-O "worst case" analysis doesn't tell the whole story. Choosing the right algorithm depends on what you know about your data.

---

## Project Structure

```
assignment3-sorting-searching/
├── src/
│   ├── sorter.py
│   ├── searcher.py
│   ├── experiment.py
│   └── main.py
├── docs/
│   └── screenshots/
├── README.md
└── .gitignore
```

## How to Run

```bash
cd src
python main.py
```

