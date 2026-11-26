"""Setup configuration for Rpwlist."""

from pathlib import Path

from setuptools import find_packages, setup

BASE_DIR = Path(__file__).resolve().parent
README = (BASE_DIR / "README.md").read_text(encoding="utf-8")


setup(
    name="rpwlist",
    version="1.0.0",
    author="Raj Gautam",
    author_email="",
    description="Rpwlist - Red-Team & Pen-Testing Password List Generator",
    long_description=README,
    long_description_content_type="text/markdown",
    url="https://github.com/Rg100152/Rpwlist",
    project_urls={
        "Source": "https://github.com/Rg100152/Rpwlist",
        "Tracker": "https://github.com/Rg100152/Rpwlist/issues",
    },
    license="MIT",
    packages=find_packages(),
    include_package_data=True,
    install_requires=["colorama>=0.4.6"],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "rpwlist=rpwlist.main:main",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console",
        "Intended Audience :: Information Technology",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Security",
        "Topic :: Utilities",
    ],
    keywords="password wordlist pentesting red-team cybersecurity cli",
)
