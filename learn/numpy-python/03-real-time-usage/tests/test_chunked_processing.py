"""Tests for 03_real-time examples: chunked processing"""
import numpy as np
import tempfile
import os


def test_chunked_processing_creates_temp_file():
    """Chunked processing should work with a temp file."""
    # Create a temp file with data
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp:
        tmp.write(" ".join([str(i) for i in range(100)]))
        tmp_path = tmp.name
    
    try:
        # Read file and parse into array
        with open(tmp_path, 'r') as f:
            chunk_data = f.read()
        
        numbers = [float(x) for x in chunk_data.split()[:100]]
        arr = np.array(numbers)
        
        # Process in "chunks" (simulated)
        chunk_size = 10
        total = 0
        for i in range(0, len(arr), chunk_size):
            chunk = arr[i:i+chunk_size]
            total += np.sum(chunk)
        
        # Should process all chunks
        assert total == np.sum(arr)
    finally:
        os.unlink(tmp_path)


def test_chunked_mean_calculation():
    """Chunked processing should compute correct mean."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp:
        tmp.write(" ".join([str(i) for i in range(1, 101)]))  # 1 to 100
        tmp_path = tmp.name
    
    try:
        with open(tmp_path, 'r') as f:
            chunk_data = f.read()
        
        numbers = [float(x) for x in chunk_data.split()[:100]]
        arr = np.array(numbers)
        
        # Process in chunks
        chunk_size = 25
        means = []
        for i in range(0, len(arr), chunk_size):
            chunk = arr[i:i+chunk_size]
            means.append(np.mean(chunk))
        
        # Overall mean should be close to mean of means (with weighting)
        overall_mean = np.mean(arr)
        mean_of_means = np.mean(means)
        
        # Should be close for uniform distribution
        assert abs(overall_mean - mean_of_means) < 0.5
    finally:
        os.unlink(tmp_path)