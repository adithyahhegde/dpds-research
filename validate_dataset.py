#!/usr/bin/env python3
"""Backward-compatible entry point; delegates to manifest-aware safe validation."""
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).with_name("validate_dataset_safe.py")), run_name="__main__")
