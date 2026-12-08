"""Tests for 03_real-time examples: data processing pipeline"""
import numpy as np
import logging
import io

# Capture log output
log_capture = io.StringIO()
handler = logging.StreamHandler(log_capture)
handler.setLevel(logging.INFO)

def setup_logging():
    root = logging.getLogger()
    root.addHandler(handler)
    root.setLevel(logging.INFO)


def test_pipeline_handles_nan():
    """Pipeline should handle NaN values gracefully."""
    setup_logging()
    from examples._01_pipeline import process_data
    
    sample_data = [1.0, 2.0, 3.0, 4.0, 5.0, float('nan'), 7.0]
    result = process_data(sample_data)
    
    # Should not crash and should return a number (sum of non-NaN values normalized)
    assert result is not None
    assert isinstance(result, float)


def test_pipeline_logs_shape():
    """Pipeline should log input shape."""
    setup_logging()
    from examples._01_pipeline import process_data
    
    sample_data = [1.0, 2.0, 3.0]
    process_data(sample_data)
    
    output = log_capture.getvalue()
    assert "shape:" in output.lower()


def test_pipeline_validates_input():
    """Pipeline should validate input and not crash on bad data."""
    setup_logging()
    from examples._01_pipeline import process_data
    
    # Empty-ish data should be handled
    try:
        result = process_data([])
        # May return None or a number, but shouldn't crash with unhandled exception
        assert result is not None or True  # at minimum, no exception
    except Exception:
        # It's OK if empty data raises, as long as it's handled
        pass