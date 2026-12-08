"""Example 02: Basic import metrics and monitoring

This example demonstrates how to collect and report basic import metrics,
including success/failure counts and import latency.
"""

import time
import importlib
import logging
from collections import defaultdict

logging.basicConfig(level=logging.INFO, format="%(message)s")

# Metrics state
metrics = {
    "imports_attempted": 0,
    "imports_succeeded": 0,
    "imports_failed": 0,
    "import_latency": [],  # list of (module, latency_ms)
    "errors": [],
}
metrics_lock = __import__("threading").Lock() if __import__("threading") else None


def record_import(module_name, latency_ms, success=True):
    """Record import metrics."""
    with metrics_lock if metrics_lock else __import__("contextlib").nullcontext():
        metrics["import_latency"].append(latency_ms)
        if success:
            metrics["imports_succeeded"] += 1
        else:
            metrics["imports_failed"] += 1
            metrics["errors"].append(module_name)


def safe_import_with_metrics(module_name):
    """Import a module and record metrics."""
    metrics["imports_attempted"] += 1
    start = time.time()
    try:
        mod = importlib.import_module(module_name)
        latency = (time.time() - start) * 1000  # ms
        record_import(module_name, latency, success=True)
        return mod
    except ModuleNotFoundError as e:
        latency = (time.time() - start) * 1000
        record_import(module_name, latency, success=False)
        logging.error(f"Failed to import {module_name}: {e}")
        return None


if __name__ == "__main__":
    # Test importing various modules
    modules = ["os", "json", "nonexistent_module_xyz", "collections", "math"]
    
    for mod_name in modules:
        safe_import_with_metrics(mod_name)
    
    # Report metrics
    m = metrics
    print(f"\n=== Import Metrics Report ===")
    print(f"Total attempts: {m['imports_attempted']}")
    print(f"Succeeded: {m['imports_succeeded']}")
    print(f"Failed: {m['imports_failed']}")
    
    if m["errors"]:
        print(f"\nErrors ({len(m['errors'])}):")
        for e in m["errors"]:
            print(f"  - {e}")
    
    if m["import_latency"]:
        avg_latency = sum(m["import_latency"]) / len(m["import_latency"])
        print(f"\nAverage import latency: {avg_latency:.2f} ms")