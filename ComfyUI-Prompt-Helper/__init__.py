"""Plugin entry for ComfyUI-Prompt-Helter.

Provides prompt engineering nodes for generating professional text-to-image prompts.
"""

__version__ = "1.0.0"

import os
import sys
import importlib.util

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

def load_node_module(module_rel_path: str):
    """Load a node module dynamically from nodes/ subpath.

    module_rel_path: e.g. "prompt_helper" (without .py)
    """
    module_fs_path = os.path.join(current_dir, 'nodes', f'{module_rel_path}.py')
    module_name = module_rel_path.replace('/', '.')
    spec = importlib.util.spec_from_file_location(module_name, module_fs_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

# Load Prompt Helper nodes
prompt_helper_module = load_node_module('prompt_helper')

OpenAIPromptGenerator = prompt_helper_module.OpenAIPromptGenerator

NODE_CLASS_MAPPINGS = {
    "prompt_helper:openai_prompt_generator": OpenAIPromptGenerator,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "prompt_helper:openai_prompt_generator": "OpenAI Prompt Generator (Prompt Helper)",
}

__all__ = [
    '__version__',
    'NODE_CLASS_MAPPINGS',
    'NODE_DISPLAY_NAME_MAPPINGS',
    'OpenAIPromptGenerator',
]
