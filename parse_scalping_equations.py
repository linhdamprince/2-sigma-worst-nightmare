"""
Parses and implements equations from the text file
Usage: python parse_scalping_equations.py
"""
import re
import os
from pathlib import Path

def extract_category_blocks(text):
    """Extract category code blocks from text file"""
    pattern = r'cats/(\w+)/(\w+)\.py'
    blocks = {}
    current_cat = None
    current_file = None
    current_code = []

    for line in text.split('\n'):
        # Detect new category
        match = re.match(r'cats/(\w+)/(\w+)\.py', line)
        if match:
            # Save previous category
            if current_cat and current_code:
                blocks[f"{current_cat}/{current_file}"] = '\n'.join(current_code)
            current_cat = match.group(1)
            current_file = match.group(2)
            current_code = []
        else:
            current_code.append(line)

    # Save last category
    if current_cat and current_code:
        blocks[f"{current_cat}/{current_file}"] = '\n'.join(current_code)

    return blocks

def save_category_files(blocks, output_dir):
    """Save each category to its own file"""
    output_path = Path(output_dir) / 'cats'
    b1_dir = output_path / 'cats' / 'b1'
    b1_dir.mkdir(parents=True, exist_ok=True)

    for key, code in blocks.items():
        cat_name, file_name = key.split('/')
        file_path = b1_dir / f"{file_name}.py"
        file_path.write_text(code)
        print(f"Saved: {file_path}")

if __name__ == "__main__":
    # Read the text file
    text_file = Path("C:/Users/HAI VU/Downloads/500 Equations for Momentum _ Velocity.txt")
    with open(text_file, 'r', encoding='utf-8') as f:
        text = f.read()

    blocks = extract_category_blocks(text)
    print(f"Found {len(blocks)} category blocks")

    # Save to cats/b1/
    save_category_files(blocks, "C:/Users/HAI VU/Downloads/New folder (3)")
