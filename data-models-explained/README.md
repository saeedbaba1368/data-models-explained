# Data Models Explained

> A practical guide to understanding data models, based on Chapter 2 of "Designing Data-Intensive Applications" by Martin Kleppmann.

## 🎯 What is this repo about?

Data models are the foundation of every software application. They don't just affect *how* you write code — they affect *how you think* about problems.

This repository breaks down:

- What data models are and why they matter
- The different layers of data representation (from real world → hardware)
- Trade-offs between relational, document, and graph models
- How to choose the right model for your use case

## 🧱 The 5 Layers of Data Models

| Layer | Description | Example |
|-------|-------------|---------|
| 1 | Real world | People, products, payments |
| 2 | Your app's model | Python objects, data structures |
| 3 | Database model | SQL tables, JSON documents, graphs |
| 4 | Storage format | Bytes in memory/disk/network |
| 5 | Hardware | Electrical currents, light pulses |

Each layer hides the complexity of the layer below it — this is how database engineers and app developers can work independently.

## ⚖️ Trade-offs at a Glance

| Data Model | Strengths | Weaknesses |
|------------|-----------|-------------|
| **Relational (SQL)** | Strong consistency, joins, ACID transactions | Rigid schema, complex hierarchies |
| **Document (NoSQL)** | Flexible schema, JSON-friendly, horizontal scaling | Poor joins, eventual consistency |
| **Graph** | Connected data, relationship-first queries | Overkill for simple data, steeper learning curve |

## 🚀 Quick Start

```bash
git clone https://github.com/YOUR_USERNAME/data-models-explained.git
cd data-models-explained