# Development Scripts

This folder contains utility scripts for managing the RealCozy Shopify theme.

## Available Scripts

### ai_gen_to_new_prefix

Replaces all instances of `ai_gen` with `new_prefix` throughout the repository.

**What it does:**
- Finds all occurrences of `ai_gen` in file contents and replaces them with `new_prefix`
- Renames any files that have `ai_gen` in their filename to use `new_prefix` instead
- Preserves all other code, text, and filename parts

**Usage:**

```bash
# Using Python directly
python3 dev/ai_gen_to_new_prefix.py

# Or using the bash wrapper
./dev/ai_gen_to_new_prefix.sh
```

**Example:**
- File `blocks/ai_gen_block_123.liquid` → `blocks/new_prefix_block_123.liquid`
- Content with `ai_gen_id` → `new_prefix_id`

**Excluded directories:**
- `.git`
- `node_modules`
- `.cache`
- `__pycache__`
- `dev` (this folder)

**File types processed:**
- `.liquid`, `.json`, `.js`, `.css`, `.html`, `.md`, `.txt`
- `.yml`, `.yaml`, `.xml`, `.svg`, `.py`, `.sh`

---

## Adding New Scripts

When adding new dev scripts to this folder:
1. Create the script with appropriate shebang (`#!/usr/bin/env python3` or `#!/bin/bash`)
2. Make it executable: `chmod +x dev/your_script.sh`
3. Document it in this README
4. Add appropriate error handling and user feedback

