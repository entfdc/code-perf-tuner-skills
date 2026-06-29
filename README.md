# Skills

Skills are folders of instructions, scripts, and resources that teach AI assistants how to complete specific tasks in a repeatable way. Each skill is self-contained in its own folder with a `SKILL.md` file containing the instructions and metadata.

## About This Repository

This repository contains custom skills for code performance tuning and optimization. These skills range from automatic bottleneck analysis to generating optimized code with benchmark comparisons.

## Included Skills

### code-perf-tuner
Analyzes code performance bottlenecks and generates optimization solutions with benchmark comparisons.

**Capabilities:**
- Deep performance analysis (time/space complexity, hotspots, memory leaks)
- Multi-dimensional optimization strategies (algorithm, caching, concurrency, memory, I/O)
- Production-ready optimized code generation
- Benchmark comparison with statistical significance

**Trigger Scenarios:**
- "优化这段代码性能" / "optimize this code performance"
- "这个函数太慢了" / "this function is too slow"
- "减少内存占用" / "reduce memory usage"

## Creating a Basic Skill

Skills are simple to create - just a folder with a `SKILL.md` file containing YAML frontmatter and instructions:

```markdown
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---

# My Skill Name

[Add your instructions here]

## Examples
- Example usage 1

## Guidelines
- Guideline 1
```

## License

MIT
