"""
Memory diagnostics for the AI Tutor backend
Run this to see what's using memory
"""
import os
import sys
import tracemalloc

# Start tracing before imports
tracemalloc.start()

# Import all modules (this simulates what happens when the backend starts)
print("=" * 50)
print("Backend Startup Diagnostics")
print("=" * 50)

# Check Python version
print(f"\n1. Python Version: {sys.version}")

# Get current and peak memory after imports
current, peak = tracemalloc.get_traced_memory()
print(f"\n2. Memory after basic imports:")
print(f"   Current: {current / 1024 / 1024:.2f} MB")
print(f"   Peak: {peak / 1024 / 1024:.2f} MB")

# Now import the heavy modules
print("\n3. Importing FastAPI and dependencies...")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
current, peak = tracemalloc.get_traced_memory()
print(f"   Current: {current / 1024 / 1024:.2f} MB")

print("\n4. Importing SQLModel...")
from sqlmodel import Session, select, SQLModel
current, peak = tracemalloc.get_traced_memory()
print(f"   Current: {current / 1024 / 1024:.2f} MB")

print("\n5. Importing vector store (this loads ML models)...")
from .vector_store import get_store
current, peak = tracemalloc.get_traced_memory()
print(f"   Current: {current / 1024 / 1024:.2f} MB")

# Initialize the vector store
print("\n6. Initializing vector store...")
store = get_store()
current, peak = tracemalloc.get_traced_memory()
print(f"   Current: {current / 1024 / 1024:.2f} MB")
print(f"   Peak: {peak / 1024 / 1024:.2f} MB")

# Check if FAISS index is loaded
if store.index is not None:
    print(f"\n7. Vector index loaded: {len(store.metadata)} documents")
else:
    print("\n7. No vector index loaded (will be built on first seed)")

# Print top memory allocations
print("\n" + "=" * 50)
print("Top 10 Memory Allocations:")
print("=" * 50)
snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')
for i, stat in enumerate(top_stats[:10], 1):
    print(f"{i}. {stat}")

tracemalloc.stop()
print("\n" + "=" * 50)
print("Diagnostics complete!")
print("=" * 50)
