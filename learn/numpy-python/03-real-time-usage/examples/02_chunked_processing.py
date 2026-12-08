"""Example 2: Chunked Processing for Large Datasets"""
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)


def process_large_dataset(file_path, chunk_size=1000):
    """Process a large dataset in chunks to manage memory."""
    total_sum = 0
    total_count = 0

    # Simulate reading chunks from disk
    with open(file_path, 'r') as f:
        while True:
            chunk_data = f.read(chunk_size * 100)  # Read chunk_size * 100 bytes
            if not chunk_data:
                break

            # Parse numbers from chunk (simplified)
            numbers = [float(x) for x in chunk_data.split()[:chunk_size]]
            if not numbers:
                break

            arr = np.array(numbers)
            chunk_sum = np.sum(arr)
            chunk_count = len(arr)

            total_sum += chunk_sum
            total_count += chunk_count

            logging.info(f"Processed chunk: {chunk_count} numbers, running sum: {total_sum}")

    if total_count > 0:
        logging.info(f"Final result: mean = {total_sum / total_count:.4f}")
        return total_sum / total_count
    else:
        logging.warning("No data processed")
        return None


if __name__ == "__main__":
    import tempfile
    import os

    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp:
        tmp.write(" ".join([str(i) for i in range(10000)]))
        tmp_path = tmp.name

    try:
        process_large_dataset(tmp_path, chunk_size=500)
    finally:
        os.unlink(tmp_path)