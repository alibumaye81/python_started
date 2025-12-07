import time

start_time = time.time()
timeout = 5  # seconds

while time.time() - start_time < timeout:
    print("Waiting for 5 seconds...")
    time.sleep(1)  # Sleep for 1 second
    elapsed_time = time.time() - start_time
    print(f"Elapsed time: {elapsed_time:.2f} seconds")

elapsed_time = time.time() - start_time
print(f"Total elapsed time: {elapsed_time:.4f} seconds")
print("Timeout reached!")
