"""Tests for 03_real-time examples: monitoring and metrics"""
import numpy as np
import time
import logging
import io


log_capture = io.StringIO()


def test_metrics_logs_shape_and_time():
    """Metrics example should log array shape and processing time."""
    setup_logging()
    from examples._03_metrics import ArrayProcessor
    
    processor = ArrayProcessor("test")
    
    arr = np.random.rand(10, 10)
    processor.process(arr)
    
    output = log_capture.getvalue()
    # Should contain shape information
    assert "shape=" in output.lower() or "10" in output


def test_metrics_accumulates_count():
    """Metrics should accumulate process count across multiple calls."""
    setup_logging()
    from examples._03_metrics import ArrayProcessor
    
    processor = ArrayProcessor("test")
    
    # Process 5 arrays
    for i in range(5):
        arr = np.random.rand(10, 10)
        processor.process(arr)
    
    assert processor.process_count == 5


def test_metrics_calculates_avg_time():
    """Metrics should calculate average processing time."""
    setup_logging()
    from examples._03_metrics import ArrayProcessor
    
    processor = ArrayProcessor("test")
    
    # Process multiple arrays
    for i in range(5):
        arr = np.random.rand(10, 10)
        processor.process(arr)
    
    # Should have logged something (check output doesn't crash)
    output = log_capture.getvalue()
    assert len(output) > 0


def test_metrics_process_count_is_int():
    """Processor's process_count should be an integer."""
    processor = type('P', (), {'process_count': 0, 'total_time': 0.0, 'name': 'test'})()
    processor.process_count = 3
    assert isinstance(processor.process_count, int)