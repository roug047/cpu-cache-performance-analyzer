# CPU Cache Performance Analysis Framework

## Overview

A Python-based CPU cache simulator developed to analyze memory hierarchy performance under different cache organizations and memory access patterns.

The framework supports direct-mapped and set-associative cache architectures, evaluates cache efficiency using hit rate, miss rate, and Average Memory Access Time (AMAT), and models a two-level cache hierarchy (L1/L2) to study memory access behavior.

---

## Features

### Cache Architectures

* Direct-Mapped Cache
* 2-Way Set Associative Cache
* LRU (Least Recently Used) Replacement Policy

### Performance Metrics

* Cache Hit Rate
* Cache Miss Rate
* Average Memory Access Time (AMAT)
* Global Cache Hit Rate

### Memory Hierarchy Simulation

* L1 Cache
* L2 Cache
* Main Memory Access Modeling

### Workload Analysis

* Sequential Access Pattern
* Random Access Pattern
* Locality-Based Access Pattern
* Strided Access Pattern

### Visualization

* Cache Size vs Hit Rate
* Cache Size vs AMAT

---

## Technologies Used

* Python
* NumPy
* Matplotlib

---

## Project Structure

```text
cpu-cache-performance-analyzer/

├── cache_simulator.py
├── cache_comparison.png
├── amat_comparison.png
├── requirements.txt
└── README.md
```

---

## Cache Size Analysis

The simulator evaluates cache performance across multiple cache capacities:

* 8 entries
* 16 entries
* 32 entries
* 64 entries
* 128 entries

Key observations:

* Larger cache capacities significantly improve hit rate.
* Increasing cache capacity reduces AMAT.
* Associative caches provide improved performance at larger cache sizes by reducing conflict misses.

---

## Workload Evaluation

Four memory access patterns were evaluated:

| Workload   | Description                      |
| ---------- | -------------------------------- |
| Sequential | Consecutive memory accesses      |
| Random     | Uniformly random memory accesses |
| Locality   | Frequently reused memory region  |
| Strided    | Fixed-stride memory accesses     |

Results showed strong dependence of cache efficiency on workload locality.

Sequential and strided workloads achieved near-perfect hit rates, while random workloads produced significantly lower cache efficiency.

---

## Two-Level Cache Hierarchy

The simulator models:

CPU → L1 Cache → L2 Cache → Main Memory

Example Results:

* L1 Hit Rate: 32.68%
* L2 Hit Rate: 69.76%
* Global Hit Rate: 79.64%
* AMAT: 28.09 cycles

This demonstrates the effectiveness of multi-level cache hierarchies in reducing expensive main memory accesses.

---

## Sample Visualizations

### Cache Size vs Hit Rate

![Cache Size vs Hit Rate](cache_comparison.png)

### Cache Size vs Average Memory Access Time (AMAT)

![Cache Size vs AMAT](amat_comparison.png)

## Key Findings

* Cache hit rate improved from approximately 8% to over 80% as cache capacity increased.
* Larger caches significantly reduced Average Memory Access Time.
* Locality-aware workloads achieved substantially higher cache efficiency than random workloads.
* Two-level cache hierarchies reduced overall memory access latency and achieved nearly 80% global hit rate.

---

## Future Improvements

* 4-Way Set Associative Cache
* Additional Replacement Policies (FIFO, Random)
* Multi-Core Cache Modeling
* Cache Coherency Simulation
* Trace-Driven Workload Analysis

---

## Author

Harshjit Singh

B.Tech Electronics and Communication Engineering

Interest Areas:

* Computer Architecture
* CPU Performance Analysis
* VLSI Design
* Hardware Acceleration
* High-Performance Computing
