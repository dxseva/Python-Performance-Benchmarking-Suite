import sys
import resource  
import time

def read_csv_lines_generator(file_path):
    with open(file_path, "r") as f:
        for line in f:
            yield line

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 generator.py /path/to/ratings.csv")
        sys.exit(1)

    csv_file = sys.argv[1]

    start_time = time.process_time()

    for line in read_csv_lines_generator(csv_file):
        pass 

    end_time = time.process_time()
    total_time = end_time - start_time

    usage = resource.getrusage(resource.RUSAGE_SELF)
    peak_memory_kb = usage.ru_maxrss

    peak_memory_gb = peak_memory_kb / (1024 ** 2)

    print(f"Peak Memory Usage = {peak_memory_gb:.3f} GB")
    print(f"User Mode Time + System Mode Time = {total_time:.2f}s")
