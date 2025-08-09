"""
Test script to verify the environment and provide solutions
"""
import sys
import subprocess

print("=== Environment Test ===")
print(f"Python version: {sys.version}")
print(f"Python executable: {sys.executable}")

# Test if we can import basic packages
try:
    import numpy as np
    print("✓ NumPy imported successfully")
except ImportError as e:
    print(f"✗ NumPy import failed: {e}")

try:
    import cv2
    print("✓ OpenCV imported successfully")
except ImportError as e:
    print(f"✗ OpenCV import failed: {e}")

# Test TensorFlow
try:
    import tensorflow as tf
    print("✓ TensorFlow imported successfully")
    print(f"TensorFlow version: {tf.__version__}")
except ImportError as e:
    print(f"✗ TensorFlow import failed: {e}")

# Test Keras
try:
    from tensorflow import keras
    print("✓ Keras imported successfully")
except ImportError as e:
    print(f"✗ Keras import failed: {e}")

print("\n=== Solutions ===")
print("1. Install Python 3.11 (recommended)")
print("2. Use Google Colab for cloud-based ML")
print("3. Use TensorFlow Lite with converted model")
