"""
OpenMC API Verification Script

This script helps verify that an OpenMC API call or class
exists and shows its signature and documentation.

Usage: Run this script and provide the class/function name to verify.

Environment variables:
- openmc_path: Path to OpenMC source (optional)
- docs_path: Path to documentation (optional, defaults to openmc_path/docs/source)
- examples_path: Path to examples (optional, defaults to openmc_path/examples)
"""

import sys
import openmc

def print_class_info(cls):
    """Print information about an OpenMC class."""
    print(f"\n{'='*60}")
    print(f"Class: {cls.__name__}")
    print(f"{'='*60}")
    print(f"Module: {cls.__module__}")
    print(f"Docstring:\n{cls.__doc__}\n")
    print("Attributes:")
    for attr in dir(cls):
        if not attr.startswith('_'):
            print(f"  - {attr}")

def print_function_info(func):
    """Print information about an OpenMC function."""
    print(f"\n{'='*60}")
    print(f"Function: {func.__name__}")
    print(f"{'='*60}")
    print(f"Module: {func.__module__}")
    print(f"Signature: {func.__code__.co_varnames[:func.__code__.co_argcount]}")
    print(f"Docstring:\n{func.__doc__}\n")

def search_openmc(query):
    """Search for OpenMC classes or functions matching query."""
    query = query.lower()
    results = []

    # Search in openmc module
    for name in dir(openmc):
        if query in name.lower():
            obj = getattr(openmc, name)
            if not name.startswith('_'):
                results.append((name, obj))

    return results

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python verify_api.py <class_or_function_name>")
        print("\nExample: python verify_api.py Material")
        print("         python verify_api.py Sphere")
        print("\nOr search: python verify_api.py search <query>")
        sys.exit(1)

    if sys.argv[1] == 'search':
        if len(sys.argv) < 3:
            print("Usage: python verify_api.py search <query>")
            sys.exit(1)
        query = sys.argv[2]
        results = search_openmc(query)
        print(f"\nFound {len(results)} matches for '{query}':")
        for name, obj in results:
            obj_type = 'Class' if isinstance(obj, type) else 'Function/Other'
            print(f"  [{obj_type}] {name}")
    else:
        name = sys.argv[1]
        if hasattr(openmc, name):
            obj = getattr(openmc, name)
            if isinstance(obj, type):
                print_class_info(obj)
            else:
                print_function_info(obj)
        else:
            print(f"'{name}' not found in openmc module.")
            print("\nTry 'python verify_api.py search <query>' to find similar names.")
