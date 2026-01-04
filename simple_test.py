#!/usr/bin/env python3
"""
Simple test script for the OpenAIPromptGenerator class
"""

import importlib.util
import sys

# Import the module
spec = importlib.util.spec_from_file_location("prompt_helper", "prompt-helper.py")
prompt_helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prompt_helper)
OpenAIPromptGenerator = prompt_helper.OpenAIPromptGenerator

print("Testing OpenAIPromptGenerator class...")

# Test if we can create an instance
try:
    generator = OpenAIPromptGenerator()
    print("✓ Instance created successfully")
except Exception as e:
    print(f"✗ Error creating instance: {e}")
    sys.exit(1)

# Test INPUT_TYPES
try:
    input_types = OpenAIPromptGenerator.INPUT_TYPES()
    print("✓ INPUT_TYPES() method works")
    print(f"  Required inputs: {len(input_types.get('required', {}))}")
    print(f"  Optional inputs: {len(input_types.get('optional', {}))}")
except Exception as e:
    print(f"✗ Error in INPUT_TYPES: {e}")
    sys.exit(1)

# Test OUTPUT_TYPES
try:
    output_types = OpenAIPromptGenerator.OUTPUT_TYPES()
    print("✓ OUTPUT_TYPES() method works")
    print(f"  Outputs: {list(output_types.keys())}")
except Exception as e:
    print(f"✗ Error in OUTPUT_TYPES: {e}")
    sys.exit(1)

print("\nAll basic tests passed!")
