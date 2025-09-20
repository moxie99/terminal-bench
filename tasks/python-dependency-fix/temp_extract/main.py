#!/usr/bin/env python3
"""
Main application that imports various packages to test dependency resolution.
This file should run without import errors after fixing requirements.txt
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests
from flask import Flask
from sklearn.linear_model import LinearRegression
import seaborn as sns
import plotly.express as px

def main():
    """Main function to test all imports work correctly."""
    print("✓ All imports successful!")
    print("Testing basic functionality...")
    
    # Test numpy
    arr = np.array([1, 2, 3, 4, 5])
    print(f"NumPy array: {arr}")
    
    # Test pandas
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    print(f"Pandas DataFrame shape: {df.shape}")
    
    # Test matplotlib (create a simple plot)
    plt.figure(figsize=(6, 4))
    plt.plot([1, 2, 3, 4], [1, 4, 2, 3])
    plt.title("Test Plot")
    plt.savefig("test_plot.png")
    print("✓ Matplotlib plot created")
    
    # Test requests
    print("✓ Requests module loaded")
    
    # Test flask
    app = Flask(__name__)
    print("✓ Flask app created")
    
    # Test scikit-learn
    model = LinearRegression()
    print("✓ Scikit-learn model created")
    
    # Test seaborn
    print("✓ Seaborn loaded")
    
    # Test plotly
    print("✓ Plotly loaded")
    
    print("\n🎉 All packages working correctly!")

if __name__ == "__main__":
    main()
