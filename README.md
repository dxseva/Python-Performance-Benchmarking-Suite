# Python-Performance-Benchmarking-Suite
A collection of Python performance benchmarking tools comparing different approaches to common programming tasks. This suite demonstrates the performance differences between various Python idioms and built-in functions through practical examples.

Key Techniques Demonstrated
The benchmarks showcase several important Python performance concepts:

List comprehensions vs traditional loops - Comparing the performance characteristics of different iteration patterns
Functional programming approaches - Using map(), filter(), and reduce() for data processing
Generator functions vs list loading - Memory-efficient data processing using Python's iterator protocol
Built-in collections optimization - Leveraging collections.Counter for counting operations
Custom sorting algorithms - Implementation of insertion sort for finding top elements
Memory profiling - Using resource.getrusage() for tracking peak memory usage
Execution time measurement - Precise timing with timeit.timeit() for reliable benchmarks

Technologies and Libraries

timeit module - Python's built-in benchmarking library for measuring execution time
collections.Counter - Optimized counting hashmap from Python's standard library
functools.reduce - Functional programming utility for applying functions cumulatively
resource module - System resource usage tracking (POSIX systems)
sys module - Command-line argument processing and system-specific parameters

Project Structure
```
src/
├── ex00/
├── ex01/
├── ex02/
├── ex03/
├── ex04/
└── ex05/
```

Each ex## directory contains a focused benchmark comparing specific Python approaches. The ex05 directory includes both generator-based and traditional file reading implementations for memory usage comparison.
Benchmark Categories
Email Filtering Benchmarks (ex00, ex01, ex02)
Compare loop-based filtering, list comprehensions, map/filter functions, and their performance characteristics with different dataset sizes.
Mathematical Operations (ex03)
Benchmarks loop-based summation against functional reduce operations for calculating sums of squares.
Data Counting and Sorting (ex04)
Compares custom counting/sorting implementations with Python's optimized Counter class and its most_common() method.
Memory Usage Patterns (ex05)
Demonstrates the memory efficiency difference between generator-based file reading and loading entire files into memory.
Each benchmark provides timing data and, where applicable, memory usage statistics to help developers make informed decisions about which approaches to use in their applications.
