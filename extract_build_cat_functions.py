#!/usr/bin/env python3
"""
Script to extract all build_cat functions from quant files.
"""

import re
import os
from pathlib import Path

# Define the directory containing the quant files
source_dir = Path(r"C:\Users\HAI VU\Downloads\New folder (3)")
output_dir = source_dir / "cats"

# Create output directory if it doesn't exist
output_dir.mkdir(exist_ok=True)

# Standard imports to include in each extracted file
STANDARD_IMPORTS = """from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output
"""

def extract_function_body(content, func_name):
    """
    Extract the complete function body from the start of the function definition.
    Returns the function code including the def line and all its body.
    """
    # Find the function definition
    func_pattern = rf'def {func_name}\('
    func_match = re.search(func_pattern, content)
    
    if not func_match:
        return None
    
    start_pos = func_match.start()
    
    # Parse the function body by tracking indentation
    lines = content[start_pos:].split('\n')
    
    # First line is the def line
    def_line = lines[0]
    # Extract indentation from def line
    def_indent = len(def_line) - len(def_line.lstrip())
    
    function_lines = [def_line]
    
    # Process subsequent lines
    for line in lines[1:]:
        # If we hit a line with less or equal indentation (and not empty/whitespace),
        # the function has ended
        if line.strip() and not line.strip().startswith('#'):
            current_indent = len(line) - len(line.lstrip())
            if current_indent <= def_indent:
                break
        function_lines.append(line)
    
    return '\n'.join(function_lines)

def extract_helper_functions(content, main_func_name):
    """
    Extract helper functions that are used before the main build_cat function.
    These are typically defined with _ prefix.
    """
    # Find the position of the main function
    main_func_pattern = rf'def {main_func_name}\('
    main_match = re.search(main_func_pattern, content)
    
    if not main_match:
        return []
    
    main_start = main_match.start()
    
    # Look for helper functions before the main function
    # Helper functions typically start with underscore
    helper_pattern = r'^def _[a-zA-Z_][a-zA-Z0-9_]*\('
    
    helpers = []
    lines_before_main = content[:main_start].split('\n')
    
    current_helper = None
    for i, line in enumerate(lines_before_main):
        if re.match(helper_pattern, line):
            # Start of a new helper function
            if current_helper:
                helpers.append('\n'.join(current_helper))
            current_helper = [line]
        elif current_helper:
            current_helper.append(line)
    
    # Don't forget the last helper
    if current_helper:
        helpers.append('\n'.join(current_helper))
    
    return helpers

def process_file(file_path):
    """
    Process a single quant file and extract all build_cat functions.
    """
    print(f"\nProcessing: {file_path.name}")
    
    # Read the entire file
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all build_cat function definitions
    build_cat_pattern = r'def (build_cat_[a-zA-Z0-9_]+)\('
    matches = re.finditer(build_cat_pattern, content)
    
    functions_found = []
    for match in matches:
        func_name = match.group(1)
        functions_found.append(func_name)
        print(f"  Found: {func_name}")
    
    if not functions_found:
        print(f"  No build_cat functions found in {file_path.name}")
        return 0, []
    
    # Extract each function
    extracted = []
    for func_name in functions_found:
        # Extract helper functions if any
        helpers = extract_helper_functions(content, func_name)
        
        # Extract the main function
        func_body = extract_function_body(content, func_name)
        
        if func_body:
            # Convert function name to file name
            # build_cat_XX -> cat_XX.py
            if func_name.startswith('build_cat_'):
                cat_name = func_name.replace('build_cat_', 'cat_')
                output_file = output_dir / f"{cat_name}.py"
            else:
                output_file = output_dir / f"{func_name}.py"
            
            # Build the complete file content
            file_content = STANDARD_IMPORTS + '\n\n'
            
            # Add helper functions if any
            if helpers:
                file_content += '\n\n'.join(helpers) + '\n\n'
            
            # Add the main function
            file_content += func_body + '\n'
            
            # Write to file
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(file_content)
            
            extracted.append((func_name, output_file))
            print(f"  Extracted: {func_name} -> {output_file.name}")
        else:
            print(f"  ERROR: Could not extract body for {func_name}")
    
    return len(functions_found), extracted

def main():
    """Main function to process all quant files."""
    print("=" * 60)
    print("Extracting build_cat functions from quant files")
    print("=" * 60)
    
    # Define the quant files
    quant_files = [
        source_dir / "quant1.1.txt",
        source_dir / "quant1.2.txt",
        source_dir / "quant1.3.txt",
        source_dir / "quant1.4.txt",
    ]
    
    total_functions = 0
    all_extracted = []
    errors = []
    
    for file_path in quant_files:
        if not file_path.exists():
            print(f"ERROR: File not found: {file_path}")
            errors.append(f"File not found: {file_path}")
            continue
        
        try:
            count, extracted = process_file(file_path)
            total_functions += count
            all_extracted.extend(extracted)
        except Exception as e:
            print(f"ERROR processing {file_path.name}: {e}")
            errors.append(f"{file_path.name}: {e}")
    
    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total build_cat functions extracted: {total_functions}")
    print(f"Total files created: {len(all_extracted)}")
    print(f"Output directory: {output_dir}")
    
    if errors:
        print(f"\nErrors encountered: {len(errors)}")
        for error in errors:
            print(f"  - {error}")
    else:
        print("\nNo errors encountered!")
    
    # List all extracted functions
    print("\nExtracted functions:")
    for func_name, output_file in all_extracted:
        print(f"  {func_name} -> {output_file.name}")

if __name__ == "__main__":
    main()
