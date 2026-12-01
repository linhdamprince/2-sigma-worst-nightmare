"""
Extract only the 54 unique build_cat functions from the 4 quant files.
Handle encoding properly and avoid duplicates.
"""
import re
from pathlib import Path

# Define the 54 unique functions we need
UNIQUE_FUNCTIONS = {
    # From quant1.1.txt (24 functions)
    'build_cat_01', 'build_cat_02', 'build_cat_03', 'build_cat_04', 'build_cat_05',
    'build_cat_06', 'build_cat_07', 'build_cat_08', 'build_cat_09', 'build_cat_10',
    'build_cat_11', 'build_cat_12', 'build_cat_13', 'build_cat_14', 'build_cat_15',
    'build_cat_16', 'build_cat_17', 'build_cat_18', 'build_cat_19', 'build_cat_20',
    'build_cat_21', 'build_cat_22', 'build_cat_23', 'build_cat_24',
    
    # From quant1.2.txt (11 functions)
    'build_cat_mr_80', 'build_cat_os_70', 'build_cat_sd_55', 'build_cat_vr_45',
    'build_cat_me_45', 'build_cat_pd_40', 'build_cat_of_45', 'build_cat_ts_35',
    'build_cat_nl_35', 'build_cat_mb_25', 'build_cat_sp_15',
    
    # From quant1.3.txt (9 functions)
    'build_cat_vi_50', 'build_cat_bp_50', 'build_cat_vp_50', 'build_cat_vd_50',
    'build_cat_ad_50', 'build_cat_of_50', 'build_cat_lf_50', 'build_cat_vc_50',
    'build_cat_vpf_50',
    
    # From quant1.4.txt (10 functions - hv_40, rv_25, rb_25 appear twice, use unique)
    'build_cat_hv_40', 'build_cat_rv_25', 'build_cat_rb_25', 'build_cat_vv_50',
    'build_cat_av_50', 'build_cat_vf_50', 'build_cat_vt_50',
}

def extract_function(content, func_name):
    """Extract a single function and its helpers from content."""
    # Find the function definition
    pattern = rf'def {func_name}\s*\('
    match = re.search(pattern, content)
    if not match:
        return None
    
    start_pos = match.start()
    
    # Extract backwards to find any helper functions that precede this function
    # Helper functions start with "def _"
    before_func = content[:start_pos]
    
    # Find the last helper function (def _...)
    helper_pattern = r'\ndef\s+_\w+\s*\('
    helper_matches = list(re.finditer(helper_pattern, before_func))
    
    if helper_matches:
        # Start from the last helper function
        helper_start = helper_matches[-1].start()
        # But check if there's another function between that helper and our target
        other_func_pattern = r'\ndef\s+(?!_)\w+\s*\('
        other_func_matches = list(re.finditer(other_func_pattern, before_func[helper_start:]))
        if other_func_matches:
            # Start from the other function
            func_start = helper_start + other_func_matches[-1].start()
        else:
            func_start = helper_start
    else:
        # No helpers, but check if there's another function before
        other_func_pattern = r'\ndef\s+(?!_)\w+\s*\('
        other_func_matches = list(re.finditer(other_func_pattern, before_func))
        if other_func_matches:
            func_start = other_func_matches[-1].start()
        else:
            func_start = 0
    
    # Extract the function by counting indentation
    # Find where the function ends (next function at same or less indentation)
    func_code = content[func_start:]
    
    # Split by lines and find the end
    lines = func_code.split('\n')
    func_lines = []
    in_function = False
    base_indent = None
    
    for i, line in enumerate(lines):
        if i == 0:
            func_lines.append(line)
            # Get base indentation
            base_indent = len(line) - len(line.lstrip())
            in_function = True
            continue
        
        if not in_function:
            break
            
        # Check if this line is outside the function
        if line.strip() and not line.startswith(' ' * (base_indent + 1)):
            # This line might be the end
            if line.strip().startswith('def ') and not line.strip().startswith('def _'):
                in_function = False
                break
        
        func_lines.append(line)
    
    return '\n'.join(func_lines)

def main():
    base_dir = Path(r"C:\Users\HAI VU\Downloads\New folder (3)")
    cats_dir = base_dir / "cats"
    cats_dir.mkdir(exist_ok=True)
    
    # Read all 4 files
    files = {
        'quant1.1.txt': base_dir / 'quant1.1.txt',
        'quant1.2.txt': base_dir / 'quant1.2.txt',
        'quant1.3.txt': base_dir / 'quant1.3.txt',
        'quant1.4.txt': base_dir / 'quant1.4.txt',
    }
    
    extracted = {}
    
    for file_name, file_path in files.items():
        print(f"Reading {file_name}...")
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        for func_name in UNIQUE_FUNCTIONS:
            if func_name in extracted:
                continue  # Already extracted from another file
            
            func_code = extract_function(content, func_name)
            if func_code:
                extracted[func_name] = func_code
                print(f"  Extracted {func_name}")
    
    # Write each function to its own file
    imports = '''from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output

'''
    
    for func_name, func_code in extracted.items():
        # Convert build_cat_XX to cat_XX
        file_name = func_name.replace('build_', '') + '.py'
        output_path = cats_dir / file_name
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(imports)
            f.write('\n')
            f.write(func_code)
        
        print(f"Saved {file_name}")
    
    print(f"\nTotal extracted: {len(extracted)} functions")
    print(f"Expected: {len(UNIQUE_FUNCTIONS)} functions")
    
    if len(extracted) == len(UNIQUE_FUNCTIONS):
        print("SUCCESS: All functions extracted!")
    else:
        missing = UNIQUE_FUNCTIONS - set(extracted.keys())
        print(f"WARNING: Missing functions: {missing}")

if __name__ == "__main__":
    main()
