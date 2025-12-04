#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Setup configuration for STGCN-Landslide-Prediction
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="STGCN-Landslide-Prediction",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Spatio-Temporal Graph Convolutional Networks for InSAR-based Landslide Displacement Prediction",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/STGCN-Landslide-Prediction",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "License :: OSI Approved :: BSD License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.6",
    install_requires=[
        "tensorflow-gpu==1.14.0",
        "numpy==1.21.6",
        "pandas==1.3.5",
        "scipy==1.5.4",
        "scikit-learn==1.0.2",
        "matplotlib==3.5.3",
        "h5py==2.10.0",
    ],
    extras_require={
        "dev": [
            "pytest>=3.7",
            "pytest-cov",
            "black",
            "flake8",
        ],
        "visualization": [
            "seaborn==0.12.2",
            "bokeh==2.4.3",
        ],
        "optimization": [
            "optuna==4.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            # Add command-line entry points here if needed
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
