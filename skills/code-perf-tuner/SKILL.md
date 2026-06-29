---
name: "code-perf-tuner"
description: "Analyzes code performance bottlenecks and generates optimization solutions with benchmark comparisons. Invoke when user asks to optimize code performance, speed up functions, or reduce memory usage."
---

# Code Performance Tuner (代码性能自动调优)

This skill performs deep performance analysis on code, automatically generates applicable optimization strategies, and produces benchmark comparisons between original and optimized versions.

## Trigger Scenarios

- User says: "优化这段代码性能" / "optimize this code performance"
- User says: "这个函数太慢了" / "this function is too slow"
- User says: "减少内存占用" / "reduce memory usage"
- User asks for algorithm optimization or complexity reduction
- User needs caching/concurrency/vectorization strategies

## Workflow

### Phase 1: Performance Analysis

Analyze the provided code across these dimensions:

1. **Time Complexity**
   - Identify Big-O complexity of algorithms
   - Locate nested loops, redundant computations
   - Flag inefficient data structure operations

2. **Space Complexity**
   - Detect unnecessary object creation
   - Identify memory leaks potential
   - Analyze allocation patterns

3. **Hotspot Identification**
   - Pinpoint bottleneck functions/lines
   - Identify I/O blocking operations
   - Detect cache-unfriendly access patterns

4. **Resource Usage**
   - CPU-intensive operations
   - Memory allocation frequency
   - Garbage collection pressure points

Use the analysis template in `templates/performance-analysis.md`.

### Phase 2: Optimization Strategy Generation

Based on analysis, generate specific optimization strategies from these categories:

#### 1. Algorithm Optimization
- Replace O(n²) with O(n log n) or O(n) alternatives
- Use appropriate data structures (hash maps, sets, trees)
- Apply dynamic programming or greedy approaches
- Eliminate redundant calculations

#### 2. Caching & Memoization
- Implement LRU/MRU caches for repeated computations
- Add function-level memoization
- Use flyweight pattern for shared objects
- Cache intermediate results

#### 3. Concurrency & Parallelism
- Identify embarrassingly parallel sections
- Apply thread pools or async/await patterns
- Use SIMD vectorization where applicable
- Implement producer-consumer patterns

#### 4. Memory Optimization
- Object pooling for frequently allocated objects
- StringBuilder vs String concatenation
- Lazy initialization
- Reduce boxing/unboxing overhead

#### 5. I/O & System Optimizations
- Batch operations instead of single calls
- Buffered I/O streams
- Reduce system calls
- Async I/O patterns

#### 6. Language-Specific Optimizations
- Python: list comprehensions, generators, numpy vectorization
- Java: streams, StringBuilder, primitive collections
- C++: move semantics, constexpr, template metaprogramming
- JavaScript: avoid closures in loops, typed arrays

Use the optimization plan template in `templates/optimization-plan.md`.

### Phase 3: Optimized Code Generation

Generate production-ready optimized code that:

1. **Preserves Semantics**: Function behavior remains identical
2. **Is Well-Documented**: Comments explain why optimization works
3. **Handles Edge Cases**: Maintains error handling and boundary conditions
4. **Follows Style Guidelines**: Matches original code style
5. **Includes Configuration**: Makes tuning parameters adjustable

For each optimization, provide:
- Original code section (marked)
- Optimized code section (marked)
- Explanation of the optimization technique
- Expected performance gain

### Phase 4: Benchmark Comparison

Generate benchmark code using the template in `templates/benchmark-template.py` (adapt for target language).

Benchmark must include:

1. **Metrics**
   - Execution time (mean, median, p95, p99)
   - Memory usage (peak, average)
   - Throughput (ops/sec)
   - Scalability (performance vs input size)

2. **Test Cases**
   - Small input (baseline)
   - Medium input (typical)
   - Large input (stress test)
   - Edge cases (empty, single element, maximum)

3. **Comparison Format**
   | Metric | Original | Optimized | Improvement |
   |--------|----------|-----------|-------------|
   | Time (ms) | 1000 | 100 | 10x faster |
   | Memory (MB) | 512 | 128 | 4x less |

4. **Statistical Significance**
   - Minimum 10 iterations
   - Warm-up runs
   - Standard deviation reporting

## Output Format

```markdown
# Performance Optimization Report

## 1. Original Code Analysis
- Complexity: O(n²) time, O(n) space
- Bottlenecks: [identified hotspots]
- Issues: [specific problems]

## 2. Optimization Strategies
1. [Strategy name]: [description]
2. [Strategy name]: [description]

## 3. Optimized Code
```language
[optimized code]
```

## 4. Benchmark Results
| Metric | Original | Optimized | Improvement |
|--------|----------|-----------|-------------|
| ... | ... | ... | ... |

## 5. Trade-offs & Recommendations
- [Trade-off considerations]
- [When to apply/not apply]
```

## Constraints

- Always preserve original functionality
- Do not optimize prematurely - focus on measurable bottlenecks
- Consider readability vs performance trade-offs
- Include fallback to original implementation if needed
- Warn about thread-safety implications for concurrent optimizations
