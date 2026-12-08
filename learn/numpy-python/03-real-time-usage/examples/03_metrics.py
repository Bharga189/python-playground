"""Example 3: Monitoring and Metrics"""
import numpy as np
import time
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')


class ArrayProcessor:
    """Processor with built-in observability."""

    def __init__(self, name):
        self.name = name
        self.process_count = 0
        self.total_time = 0.0

    def process(self, arr):
        start = time.time()
        result = np.sum(arr ** 2)  # Example computation
        elapsed = time.time() - start

        self.process_count += 1
        self.total_time += elapsed

        # Log metrics
        logging.info(
            f"[{self.name}] process #{self.process_count}: "
            f"array shape={arr.shape}, sum_sq={result:.2f}, "
            f"time={elapsed*1000:.2f}ms, "
            f"avg_time={self.total_time/self.process_count*1000:.2f}ms"
        )
        return result


if __name__ == "__main__":
    processor = ArrayProcessor("numpy-prod")

    for i in range(5):
        arr = np.random.rand(100, 100)
        processor.process(arr)

    logging.info(f"[{processor.name}] Total processes: {processor.process_count}, "
                 f"total time: {processor.total_time:.2f}s")