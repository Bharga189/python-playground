"""Example 1: End-to-End Data Processing Pipeline"""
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


if __name__ == "__main__":
    sample_data = [1.0, 2.0, 3.0, 4.0, 5.0, float('nan'), 7.0]
    process_data(sample_data)