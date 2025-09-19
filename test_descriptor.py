#!/usr/bin/env python3
"""
Test script to verify that the Python descriptor configuration is correct.
"""

import yaml
import os

def test_descriptor():
    descriptor_path = "/workspaces/megalinter/megalinter/descriptors/python.megalinter-descriptor.yml"
    
    with open(descriptor_path, 'r') as f:
        descriptor = yaml.safe_load(f)
    
    print("Python Descriptor Analysis:")
    print("=" * 50)
    
    # Check descriptor level file_extensions
    descriptor_extensions = descriptor.get('file_extensions', [])
    print(f"Descriptor level file_extensions: {descriptor_extensions}")
    
    # Check each linter
    linters = descriptor.get('linters', [])
    for linter in linters:
        linter_name = linter.get('linter_name', 'unknown')
        linter_extensions = linter.get('file_extensions', None)
        
        print(f"\nLinter: {linter_name}")
        if linter_extensions is not None:
            print(f"  Custom file_extensions: {linter_extensions}")
        else:
            print(f"  Uses descriptor file_extensions: {descriptor_extensions}")
    
    # Specific check for ruff linters
    ruff_linters = [l for l in linters if 'ruff' in l.get('linter_name', '')]
    print("\nRuff Linters Analysis:")
    print("-" * 30)
    for linter in ruff_linters:
        linter_name = linter.get('linter_name', 'unknown')
        linter_extensions = linter.get('file_extensions', None)
        print(f"{linter_name}: {linter_extensions}")
        
        # Verify that ruff linters include .pyi and .ipynb
        if linter_extensions and '.pyi' in linter_extensions and '.ipynb' in linter_extensions:
            print(f"  ✓ {linter_name} correctly includes .pyi and .ipynb")
        elif linter_extensions:
            print(f"  ✗ {linter_name} missing .pyi or .ipynb")
        else:
            print(f"  ✗ {linter_name} uses descriptor extensions (no .pyi/.ipynb)")

if __name__ == "__main__":
    test_descriptor()