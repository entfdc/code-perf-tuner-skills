"""
Benchmark Template for Performance Comparison
Supports Python. Adapt for other languages.
"""

import time
import statistics
import tracemalloc
from typing import Callable, List, Dict, Any
from dataclasses import dataclass
from contextlib import contextmanager


@dataclass
class BenchmarkResult:
    """Stores benchmark results for a single function."""
    name: str
    times_ms: List[float]
    peak_memory_mb: float
    avg_memory_mb: float
    
    @property
    def mean_time_ms(self) -> float:
        return statistics.mean(self.times_ms)
    
    @property
    def median_time_ms(self) -> float:
        return statistics.median(self.times_ms)
    
    @property
    def stdev_time_ms(self) -> float:
        return statistics.stdev(self.times_ms) if len(self.times_ms) > 1 else 0
    
    @property
    def min_time_ms(self) -> float:
        return min(self.times_ms)
    
    @property
    def max_time_ms(self) -> float:
        return max(self.times_ms)
    
    @property
    def p95_time_ms(self) -> float:
        sorted_times = sorted(self.times_ms)
        idx = int(len(sorted_times) * 0.95)
        return sorted_times[min(idx, len(sorted_times) - 1)]
    
    @property
    def throughput_ops_per_sec(self) -> float:
        return 1000.0 / self.mean_time_ms if self.mean_time_ms > 0 else float('inf')


@contextmanager
def measure_memory():
    """Context manager to measure peak memory usage."""
    tracemalloc.start()
    yield
    tracemalloc.stop()


def benchmark(
    func: Callable,
    *args,
    iterations: int = 100,
    warmup: int = 10,
    name: str = None
) -> BenchmarkResult:
    """
    Benchmark a function with given arguments.
    
    Args:
        func: Function to benchmark
        *args: Arguments to pass to function
        iterations: Number of iterations to run
        warmup: Number of warmup iterations (not counted)
        name: Name for the benchmark
    
    Returns:
        BenchmarkResult with timing and memory stats
    """
    if name is None:
        name = func.__name__
    
    # Warmup runs
    for _ in range(warmup):
        result = func(*args)
        # Prevent optimization by using result
        _ = result
    
    # Memory measurement
    tracemalloc.start()
    mem_sample_before = tracemalloc.take_snapshot()
    
    # Timing measurement
    times = []
    for _ in range(iterations):
        start = time.perf_counter()
        result = func(*args)
        end = time.perf_counter()
        times.append((end - start) * 1000)  # Convert to ms
        # Prevent optimization
        _ = result
    
    mem_sample_after = tracemalloc.take_snapshot()
    peak_memory = tracemalloc.get_traced_memory()[1] / (1024 * 1024)  # MB
    tracemalloc.stop()
    
    # Calculate average memory from top differences
    top_stats = mem_sample_after.compare_to(mem_sample_before, 'lineno')
    avg_memory = sum(stat.size for stat in top_stats[:5]) / (1024 * 1024) if top_stats else 0
    
    return BenchmarkResult(
        name=name,
        times_ms=times,
        peak_memory_mb=peak_memory,
        avg_memory_mb=avg_memory
    )


def compare_benchmarks(
    original_func: Callable,
    optimized_func: Callable,
    *args,
    iterations: int = 100,
    warmup: int = 10
) -> Dict[str, Any]:
    """
    Compare original and optimized functions.
    
    Returns:
        Dictionary with comparison results
    """
    original_result = benchmark(
        original_func, *args,
        iterations=iterations,
        warmup=warmup,
        name="Original"
    )
    
    optimized_result = benchmark(
        optimized_func, *args,
        iterations=iterations,
        warmup=warmup,
        name="Optimized"
    )
    
    # Calculate improvements
    time_improvement = (
        original_result.mean_time_ms / optimized_result.mean_time_ms
        if optimized_result.mean_time_ms > 0 else float('inf')
    )
    
    memory_improvement = (
        original_result.peak_memory_mb / optimized_result.peak_memory_mb
        if optimized_result.peak_memory_mb > 0 else float('inf')
    )
    
    return {
        "original": original_result,
        "optimized": optimized_result,
        "time_improvement": time_improvement,
        "memory_improvement": memory_improvement,
        "summary": {
            "original_time_ms": original_result.mean_time_ms,
            "optimized_time_ms": optimized_result.mean_time_ms,
            "original_memory_mb": original_result.peak_memory_mb,
            "optimized_memory_mb": optimized_result.peak_memory_mb,
            "speedup": f"{time_improvement:.2f}x",
            "memory_reduction": f"{memory_improvement:.2f}x"
        }
    }


def print_comparison(results: Dict[str, Any]):
    """Pretty print benchmark comparison results."""
    orig = results["original"]
    opt = results["optimized"]
    
    print("=" * 70)
    print("BENCHMARK COMPARISON RESULTS")
    print("=" * 70)
    
    print(f"\n{'Metric':<25} {'Original':<15} {'Optimized':<15} {'Improvement':<15}")
    print("-" * 70)
    print(f"{'Mean Time (ms)':<25} {orig.mean_time_ms:<15.4f} {opt.mean_time_ms:<15.4f} {results['time_improvement']:<15.2f}x")
    print(f"{'Median Time (ms)':<25} {orig.median_time_ms:<15.4f} {opt.median_time_ms:<15.4f}")
    print(f"{'Std Dev (ms)':<25} {orig.stdev_time_ms:<15.4f} {opt.stdev_time_ms:<15.4f}")
    print(f"{'Min Time (ms)':<25} {orig.min_time_ms:<15.4f} {opt.min_time_ms:<15.4f}")
    print(f"{'Max Time (ms)':<25} {orig.max_time_ms:<15.4f} {opt.max_time_ms:<15.4f}")
    print(f"{'P95 Time (ms)':<25} {orig.p95_time_ms:<15.4f} {opt.p95_time_ms:<15.4f}")
    print(f"{'Throughput (ops/s)':<25} {orig.throughput_ops_per_sec:<15.2f} {opt.throughput_ops_per_sec:<15.2f}")
    print(f"{'Peak Memory (MB)':<25} {orig.peak_memory_mb:<15.4f} {opt.peak_memory_mb:<15.4f} {results['memory_improvement']:<15.2f}x")
    
    print("\n" + "=" * 70)
    print(f"OVERALL: {results['summary']['speedup']} faster, {results['summary']['memory_reduction']} less memory")
    print("=" * 70)


# Example usage:
if __name__ == "__main__":
    # Define original function
    def original_fib(n):
        if n <= 1:
            return n
        return original_fib(n - 1) + original_fib(n - 2)
    
    # Define optimized function
    def optimized_fib(n):
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    # Run comparison
    results = compare_benchmarks(
        original_fib,
        optimized_fib,
        30,
        iterations=10,
        warmup=2
    )
    
    print_comparison(results)
