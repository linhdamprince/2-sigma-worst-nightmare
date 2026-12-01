"""
Extract and clean the 51 unique build_cat functions.
Clean invalid characters (U+EC02, U+2013, etc.) from the extracted code.
"""
import re
from pathlib import Path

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
    
    # From quant1.4.txt (10 functions)
    'build_cat_hv_40', 'build_cat_rv_25', 'build_cat_rb_25', 'build_cat_vv_50',
    'build_cat_av_50', 'build_cat_vf_50', 'build_cat_vt_50',
}

def clean_code(code):
    """Remove invalid characters from code."""
    # Remove characters in range U+EC00 to U+ECFF (private use area)
    code = re.sub(r'[\uec00-\uecff]', '', code)
    # Replace U+2013 (en dash) with hyphen
    code = code.replace('\u2013', '-')
    # Remove other non-printable characters (except common ones)
    code = ''.join(c for c in code if c.isprintable() or c in '\n\t\r ')
    return code

def extract_function_simple(content, func_name):
    """Extract function by finding it and going until next def."""
    pattern = rf'^def {func_name}\s*\('
    match = re.search(pattern, content, re.MULTILINE)
    if not match:
        return None
    
    start_pos = match.start()
    
    # Find all function definitions after this one
    all_def_pattern = r'^def\s+\w+\s*\('
    all_matches = [(m.start(), m.group()) for m in re.finditer(all_def_pattern, content, re.MULTILINE)]
    
    next_pos = len(content)
    for pos, def_line in all_matches:
        if pos > start_pos:
            if 'def _' in def_line:
                continue
            next_pos = pos
            break
    
    func_code = content[start_pos:next_pos].strip()
    return func_code

def main():
    base_dir = Path(r"C:\Users\HAI VU\Downloads\New folder (3)")
    cats_dir = base_dir / "cats"
    
    # Clear existing cats
    for f in cats_dir.glob("cat_*.py"):
        f.unlink()
    
    cats_dir.mkdir(exist_ok=True)
    
    # Read all 4 files with utf-8-sig encoding to handle BOM
    files = {
        'quant1.1.txt': base_dir / 'quant1.1.txt',
        'quant1.2.txt': base_dir / 'quant1.2.txt',
        'quant1.3.txt': base_dir / 'quant1.3.txt',
        'quant1.4.txt': base_dir / 'quant1.4.txt',
    }
    
    extracted = {}
    
    for file_name, file_path in files.items():
        print(f"Reading {file_name}...")
        with open(file_path, 'r', encoding='utf-8-sig', errors='replace') as f:
            content = f.read()
        
        for func_name in UNIQUE_FUNCTIONS:
            if func_name in extracted:
                continue
            
            func_code = extract_function_simple(content, func_name)
            if func_code:
                # Clean the code
                func_code = clean_code(func_code)
                extracted[func_name] = func_code
                print(f"  Extracted {func_name}")
    
    # Write each function to its own file
    imports = '''from __future__ import annotations

import numpy as np
import pandas as pd

from helpers import EPS, sanitize_output

'''
    
    for func_name, func_code in extracted.items():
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
        print("SUCCESS: All functions extracted and cleaned!")
    else:
        missing = UNIQUE_FUNCTIONS - set(extracted.keys())
        print(f"WARNING: Missing functions: {missing}")

if __name__ == "__main__":
    main()
