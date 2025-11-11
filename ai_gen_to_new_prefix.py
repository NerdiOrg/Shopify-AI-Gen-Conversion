#!/usr/bin/env python3
"""
Script to replace 'ai_gen' with 'new_prefix' in all files and filenames.

Usage:
    python dev/ai_gen_to_new_prefix.py

This script will:
1. Replace all occurrences of 'ai_gen' with 'new_prefix' in file contents
2. Rename files that have 'ai_gen' in their filename to use 'new_prefix' instead
"""

import os
import sys
from pathlib import Path

# Directories to exclude from search
EXCLUDED_DIRS = {'.git', 'node_modules', '.cache', '__pycache__', 'dev'}

# File extensions to search (empty means all text files)
# Add more extensions if needed
TEXT_EXTENSIONS = {
    '.liquid', '.json', '.js', '.css', '.html', '.md', '.txt',
    '.yml', '.yaml', '.xml', '.svg', '.py', '.sh'
}


def is_text_file(filepath):
    """Check if file should be processed based on extension."""
    return filepath.suffix in TEXT_EXTENSIONS or not filepath.suffix


def should_skip_directory(directory):
    """Check if directory should be skipped."""
    return any(excluded in directory.parts for excluded in EXCLUDED_DIRS)


def replace_in_file(filepath):
    """Replace 'ai_gen' with 'new_prefix' in file contents."""
    try:
        # Read file with UTF-8 encoding
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if replacement is needed
        if 'ai_gen' not in content:
            return False
        
        # Replace all occurrences
        new_content = content.replace('ai_gen', 'new_prefix')
        
        # Write back to file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        return True
    except Exception as e:
        print(f"Error processing file {filepath}: {e}")
        return False


def rename_files_with_ai_gen(root_dir):
    """Rename all files that have 'ai_gen' in their filename."""
    renamed_files = []
    
    # Collect all files that need renaming first
    files_to_rename = []
    for root, dirs, files in os.walk(root_dir):
        # Skip excluded directories
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]
        
        for filename in files:
            if 'ai_gen' in filename:
                old_path = Path(root) / filename
                new_filename = filename.replace('ai_gen', 'new_prefix')
                new_path = Path(root) / new_filename
                files_to_rename.append((old_path, new_path))
    
    # Rename files
    for old_path, new_path in files_to_rename:
        try:
            old_path.rename(new_path)
            renamed_files.append((str(old_path), str(new_path)))
            print(f"Renamed: {old_path} -> {new_path.name}")
        except Exception as e:
            print(f"Error renaming {old_path}: {e}")
    
    return renamed_files


def main():
    """Main function to perform replacement and renaming."""
    # Get the repository root (parent of dev folder)
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    
    print("=" * 60)
    print("ai_gen to new_prefix Replacement Script")
    print("=" * 60)
    print(f"Repository root: {repo_root}")
    print()
    
    # Step 1: Replace in file contents
    print("Step 1: Replacing 'ai_gen' with 'new_prefix' in file contents...")
    print("-" * 60)
    
    modified_files = []
    for root, dirs, files in os.walk(repo_root):
        # Skip excluded directories
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]
        
        for filename in files:
            filepath = Path(root) / filename
            
            # Skip non-text files
            if not is_text_file(filepath):
                continue
            
            # Try to replace content
            if replace_in_file(filepath):
                modified_files.append(str(filepath.relative_to(repo_root)))
                print(f"Modified: {filepath.relative_to(repo_root)}")
    
    print()
    print(f"Total files modified: {len(modified_files)}")
    print()
    
    # Step 2: Rename files
    print("Step 2: Renaming files with 'ai_gen' in filename...")
    print("-" * 60)
    
    renamed_files = rename_files_with_ai_gen(repo_root)
    
    print()
    print(f"Total files renamed: {len(renamed_files)}")
    print()
    
    # Summary
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    print(f"Files with content modified: {len(modified_files)}")
    print(f"Files renamed: {len(renamed_files)}")
    print()
    print("Done!")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

