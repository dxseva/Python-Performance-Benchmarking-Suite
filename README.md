# Python-Performance-Benchmarking-Suite
A collection of **Python performance benchmarking tools** comparing different approaches to common programming tasks.  
This suite demonstrates the performance differences between various Python idioms and built-in functions through practical examples.  
<br><br>
## Key Techniques Demonstrated
The benchmarks showcase several important Python performance concepts:  

• **List Comprehensions vs Traditional Loops** – Comparing the performance characteristics of different iteration patterns.  
• **Functional Programming Approaches** – Using `map()`, `filter()`, and `reduce()` for data processing.  
• **Generator Functions vs List Loading** – Memory-efficient data processing using Python's iterator protocol.  
• **Built-in Collections Optimization** – Leveraging `collections.Counter` for counting operations.  
• **Custom Sorting Algorithms** – Implementation of insertion sort for finding top elements.  
• **Memory Profiling** – Using `resource.getrusage()` for tracking peak memory usage.  
• **Execution Time Measurement** – Precise timing with `timeit.timeit()` for reliable benchmarks.  
<br><br>
## Technologies and Libraries
• **`timeit` module** – Python's built-in benchmarking library for measuring execution time.  
• **`collections.Counter`** – Optimized counting hashmap from Python's standard library.  
• **`functools.reduce`** – Functional programming utility for applying functions cumulatively.  
• **`resource` module** – System resource usage tracking (POSIX systems).  
• **`sys` module** – Command-line argument processing and system-specific parameters.  
<br><br>
## Project Structure
```
src/
├── ex00/
├── ex01/
├── ex02/
├── ex03/
├── ex04/
└── ex05/
```
<br>

• **`src/`** – Root directory containing all benchmark exercises.  
• **`ex00/` – `ex05/`** – Each directory includes a focused benchmark comparing specific Python approaches.  
&nbsp;&nbsp;• **`ex05/`** includes both **generator-based** and **traditional file reading** implementations for memory usage comparison.  
<br><br>
## Benchmark Categories
• **Email Filtering Benchmarks (`ex00`, `ex01`, `ex02`)**  
&nbsp;&nbsp;Compare loop-based filtering, list comprehensions, `map()`/`filter()` functions, and their performance characteristics with different dataset sizes.  
<br>
• **Mathematical Operations (`ex03`)**  
&nbsp;&nbsp;Benchmarks loop-based summation against functional `reduce()` operations for calculating sums of squares.  
<br>
• **Data Counting and Sorting (`ex04`)**  
&nbsp;&nbsp;Compares custom counting/sorting implementations with Python's optimized **`Counter`** class and its `.most_common()` method.  
<br>
• **Memory Usage Patterns (`ex05`)**  
&nbsp;&nbsp;Demonstrates the memory efficiency difference between **generator-based file reading** and **loading entire files into memory**.  
<br><br>
Each benchmark provides **timing data** and, where applicable, **memory usage statistics** to help developers make informed decisions about which approaches to use in their applications.  
