# Optimization Plan Template

## Summary
- **Target**: {function/module name}
- **Goals**: {performance goals}
- **Constraints**: {constraints like memory limits, thread safety}

## Strategy Details

### Strategy 1: {Strategy Name}

**Category**: {algorithm/caching/concurrency/memory/io/language-specific}

**Problem**: {what problem this solves}

**Solution**: {how it works}

**Implementation**:
```
[optimized code snippet]
```

**Verification**:
- [ ] Preserves original semantics
- [ ] Handles all edge cases
- [ ] Thread-safe (if applicable)

**Expected Impact**:
| Metric | Before | After | Improvement |
|--------|--------|-------|-------------|
| Time | {value} | {value} | {factor} |
| Space | {value} | {value} | {factor} |

**Trade-offs**:
- {trade-off 1}
- {trade-off 2}

---

### Strategy 2: {Strategy Name}

[Same structure as above]

## Combined Optimization

### Execution Order
1. {strategy to apply first}
2. {strategy to apply second}
3. ...

### Final Optimized Code
```
[complete optimized function]
```

## Rollback Plan

If issues occur:
1. {step 1}
2. {step 2}

## Validation Checklist

- [ ] All unit tests pass
- [ ] Benchmark shows improvement
- [ ] No regression in other metrics
- [ ] Code review completed
- [ ] Documentation updated
