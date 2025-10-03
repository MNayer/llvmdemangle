# setup.py

from setuptools import setup, find_packages, Extension
from subprocess import run, CalledProcessError
import sys
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

def get_llvm_config(args):
    """Safely run llvm-config and return its output as a list of strings."""
    try:
        # llvm-config expects arguments as separate strings
        cmd = ["llvm-config"] + args
        res = run(cmd, capture_output=True, text=True, check=True)
        return res.stdout.strip().split()
    except (FileNotFoundError, CalledProcessError) as e:
        print(f"Error running 'llvm-config': {e}", file=sys.stderr)
        print("Please ensure that LLVM development tools are installed and 'llvm-config' is in your PATH.", file=sys.stderr)
        sys.exit(1)

# Get LLVM CXX flags, LD flags, and demangle library
extra_compile_args = get_llvm_config(["--cxxflags"])
extra_link_args = get_llvm_config(["--ldflags"]) + get_llvm_config(["--libs", "demangle"])

# Cython extension
extensions = [
    Extension(
        "llvmdemangle.demangle",
        ["src/llvmdemangle/demangle.pyx"],
        language="c++",
        extra_compile_args=extra_compile_args,
        extra_link_args=extra_link_args,
    ),
]

setup(
    name="llvm-demangle",
    version="0.0.1",
    description="Python wrapper around llvm::demangle.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    license="0BSD",
    author="MNayer",
    author_email="marie.nayer@web.de",
    packages=find_packages("src"),
    package_dir={"": "src"},
    url="https://github.com/MNayer/llvmdemangle",
    keywords="demangling c++ cxx cpp",
    install_requires=[
        "click",
    ],
    ext_modules=extensions,
    entry_points={
        "console_scripts": [
            "demangle = llvmdemangle.tools:demangle",
        ],
    },
)