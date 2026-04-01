import time
import numpy as np

# Create 1 Million numbers
size = 1_000_000

# -------- Python List --------
python_list = list(range(size))

start = time.time()
squared_list = [x * 2 for x in python_list]
end = time.time()

list_time = end - start
print("Python List Time:", list_time)


# -------- NumPy Array --------
numpy_array = np.arange(size)

start = time.time()
squared_array = numpy_array * 2
end = time.time()

numpy_time = end - start
print("NumPy Array Time:", numpy_time)


# -------- Comparison --------
print("\nSpeed Difference:", list_time / numpy_time, "times faster")