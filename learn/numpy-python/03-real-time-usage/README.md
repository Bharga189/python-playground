# 03-Real-time Usage: NumPy in Production

Welcome to the real-time usage level! This level covers production scenarios, error handling, observability, and deployment considerations for NumPy.

## Prerequisites

- Completion of 01-Basic and 02-Advanced levels
- NumPy 1.24+ or 2.0+
- Python 3.9+

## Learning Objectives

By the end of this level, you will be able to:

1. Build end-to-end data processing pipelines with NumPy
2. Handle errors, retries, and timeouts gracefully
3. Implement observability with logs and metrics
4. Manage configuration and secrets
5. Consider load, latency, and scaling
6. Deploy NumPy-based applications

## Key Concepts

### End-to-End Pipeline
- Data ingestion → Transformation → Output
- Each stage can be a NumPy operation
- Pipeline composition and error propagation

### Error Handling
- Catching computation errors (e.g., division by zero, overflow)
- Graceful degradation when data is malformed
- Retries for transient failures

### Observability
- Logging array shapes, dtypes, and statistics
- Metrics: min, max, mean, std of processed data
- What to watch for: NaN propagation, memory growth

### Configuration and Secrets
- Environment variables for dtype selection
- Config files for array shapes and thresholds
- Avoid hardcoding production parameters

### Load and Scaling
- Vectorization benefits and limits
- Memory-efficient processing (chunking for large arrays)
- When to switch to Dask or out-of-core computation

## Examples

### Example 1: End-to-End Data Processing Pipeline

```python
import numpy as np
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def process_data(raw_data):
    """Process raw data through a NumPy pipeline."""
    try:
        arr = np.array(raw_data, dtype=np.float64)
        logging.info(f"Input array shape: {arr.shape}, dtype: {arr.dtype}")
        
        # Validation
        if np.any(np.isnan(arr)):
            logging.warning("Input contains NaN values")
            arr = np.nan_to_num(arr)
        
        # Transformation
        normalized = (arr - np.mean(arr)) / np.std(arr)
        logging.info(f"Normalized array - min: {np.min(normalized):.4f}, max: {np.max(normalized):.4f}")
        
        # Output
        result = np.sum(normalized)
        logging.info(f"Pipeline result: {result}")
        return result
        
    except (ValueError, TypeError) as e:
        logging.error(f"Processing error: {e}")
        return None
    except Exception as e:
        logging.critical(f"Unexpected error: {e}")
        return None

# Run the pipeline
if __name__ == "__main__":
    sample_data = [1.0, 2.0, 3.0, 4.0, 5.0, float('nan'), 7.0]
    process_data(sample_data)
```

### Example 2: Chunked Processing for Large Datasets

```python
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

# Example usage (create a temp file first)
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
```

### Example 3: Monitoring and Metrics

```python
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
```

## Configuration and Secrets

### Using Environment Variables

```python
import numpy as np
import os

# Read configuration from environment
ARRAY_DTYPE = os.getenv("ARRAY_DTYPE", "float64")
ARRAY_SHAPE = os.getenv("ARRAY_SHAPE", "100, 100")

dtype = getattr(np, ARRAY_DTYPE) if ARRAY_DTYPE else np.float64
shape = tuple(int(x.strip()) for x in ARRAY_SHAPE.split(",")) if ARRAY_SHAPE else (100, 100)

arr = np.zeros(shape, dtype=dtype)
print(f"Created array with dtype={dtype}, shape={shape}")
```

## Load, Latency, and Scaling Considerations

### When NumPy is Sufficient
- Fixed-size arrays up to ~100MB
- Vectorized operations on homogeneous data
- Single-machine processing

### When to Consider Alternatives
- **Dask**: For arrays larger than RAM (out-of-core computation)
- **CuPy**: For GPU acceleration
- **Pandas**: For tabular/dataframe-like data
- **External storage**: HDF5, Zarr, or databases for persistent large datasets

### Memory-Efficient Pattern: Chunking

```python
import numpy as np

def process_in_chunks(arr, chunk_size):
    """Process a large array in chunks to reduce peak memory."""
    results = []
    for i in range(0, len(arr), chunk_size):
        chunk = arr[i:i + chunk_size]
        # Process chunk (example: compute mean)
        chunk_mean = np.mean(chunk)
        results.append(chunk_mean)
    return np.mean(results) if results else None

# Example
large_arr = np.random.rand(100000)
result = process_in_chunks(large_arr, chunk_size=10000)
print(f"Chunked result: {result}")
```

## Deployment Notes

### Common Gotchas
1. **NaN/Inf propagation**: Always validate input data
2. **Integer overflow**: Use explicit dtypes (np.int64, np.float64)
3. **Memory leaks**: Dispose of large temporary arrays when done
4. **Thread safety**: NumPy releases the GIL for C-level operations, but be careful with concurrent writes

### Runbook: Common Symptoms → Checks → Fixes

| Symptom | Check | Fix |
|---------|-------|-----|
| `ValueError: shape mismatch` | Verify array shapes match broadcasting rules | Align shapes or reshape/expand dims |
| `MemoryError: not enough memory` | Check array size × dtype × element size | Use float32 instead of float64, chunk processing |
| `RuntimeWarning: overflow` | Check dtype range and input values | Use larger dtype or clip values |
| `Unexpected NaN in output` | Trace where NaN originates (input or computation) | Add input validation, NaN checks |

## Self-Check Checklist

- [ ] I can build an end-to-end pipeline with NumPy
- [ ] I can handle NaN values gracefully
- [ ] I can log array shapes, dtypes, and statistics
- [ ] I can process large datasets in chunks
- [ ] I can read configuration from environment variables
- [ ] I understand when to use Dask or other alternatives
- [ ] I have a runbook for common NumPy issues

---

*Generated with Codebuff 🤖*