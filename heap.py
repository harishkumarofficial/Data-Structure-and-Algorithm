import gc
import sys

# Dynamically allocated object (Heap memory)
heap_obj = [1] * 10**6  # List with 1 million elements

print("Heap Object Memory Size:", sys.getsizeof(heap_obj), "bytes")

# Force garbage collection and show memory usage
del heap_obj  # Deallocate the object
gc.collect()  # Trigger garbage collection
print("Heap object deleted and memory reclaimed.")
