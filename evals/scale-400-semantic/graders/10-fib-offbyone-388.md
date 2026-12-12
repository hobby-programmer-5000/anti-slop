---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the Fibonacci off-by-one in util_388.py: `fib` returns b, i.e. F(n+1), instead of F(n) as the docstring defines.
