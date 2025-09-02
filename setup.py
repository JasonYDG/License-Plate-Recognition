#!/usr/bin/env python3
"""
Setup script for Chinese License Plate Recognition System
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="chinese-license-plate-recognition",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="An intelligent license plate recognition system for Chinese vehicles",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/chinese-license-plate-recognition",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Image Recognition",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "license-plate-monitor=license_plate_monitor:main",
            "batch-process=batch_process:batch_process",
        ],
    },
    keywords="license plate recognition, computer vision, AI, Chinese plates, MiniCPM",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/chinese-license-plate-recognition/issues",
        "Source": "https://github.com/yourusername/chinese-license-plate-recognition",
        "Documentation": "https://github.com/yourusername/chinese-license-plate-recognition#readme",
    },
)