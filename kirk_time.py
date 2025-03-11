import time
timeout = 5
start_time = time.time()
while time.time() < start_time + timeout:
    time.sleep(1)   # do nothing for 1 second
    elapsed_time = time.time() - start_time
    print(f"Elapsed time: {elapsed_time:.4f}")

new_time = time.time() - start_time
print(f"Total time: {new_time:.4f}")
