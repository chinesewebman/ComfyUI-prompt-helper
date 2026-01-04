# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

ComfyUI-Prompt-Helper is a custom ComfyUI node that generates professional text-to-image prompts for AI image generation. It provides a structured UI with dropdown choices and text inputs to construct detailed prompts following a professional photography/art prompt format.

## Running Tests

```bash
# Run tests from the project root
cd /Users/apple/study/ComfyUI-prompt-helper

# Test the node directly
python ComfyUI-Prompt-Helper/test_node.py

# Test prompt generation logic
python test_prompt_helper.py

# Quick test
python simple_test.py
python final_test.py
```

## Architecture

### Entry Point (`ComfyUI-Prompt-Helper/__init__.py`)
- Dynamically loads node modules from `nodes/` subdirectory
- Exports `NODE_CLASS_MAPPINGS` and `NODE_DISPLAY_NAME_MAPPINGS` for ComfyUI registration
- Uses `importlib.util` for dynamic module loading

### Core Node (`ComfyUI-Prompt-Helper/nodes/prompt_helper.py`)
- **OpenAIPromptGenerator** - Main node class
  - Returns tuple: `(prompt, negative_prompt)`
  - Category: `prompt_engineering`
  - Always re-executes (`IS_CHANGED` returns `float("inf")`)

### Prompt Construction Logic

The node builds prompts in 4 sections:

1. **Main subject**: `{subject} in a {scene_setting}, {time_day_lighting}, {mood_atmosphere}.`
2. **Camera/composition**: `{composition} - {camera_angle} - {focal_length} - {lens_type} - {depth_field}.`
3. **Style**: `{art_style} with {color_palette}, {texture_detail}, {lighting_style}.`
4. **Technical**: `{reference_artists} - {render_engine} - {aspect_ratio} - {resolution} - {medium_type} - {year_era}.`

Empty parameters are filtered out (only non-empty strings are included).

### API Integration

When `use_ai_refinement=True`, the node sends the constructed prompt to an AI API for refinement:

- **OpenAI provider**: Uses `/chat/completions` endpoint
- **Ollama provider**: Uses `/api/generate` endpoint
- Both providers support custom base URLs and model names

## Adding New Nodes

To add a new node type:

1. Create a new Python file in `ComfyUI-Prompt-Helper/nodes/`
2. Define a class with `INPUT_TYPES()`, `RETURN_TYPES`, `FUNCTION`, and `CATEGORY` class methods
3. In `__init__.py`, add `load_node_module('your_node_name')` and update the mappings

## ComfyUI Node Requirements

All node classes must implement:
- `INPUT_TYPES(cls)` - Returns dict with `required` and `optional` parameter specs
- `RETURN_TYPES` - Tuple of output types (e.g., `("STRING", "STRING")`)
- `FUNCTION` - Name of the execute method (e.g., `"execute"`)
- `CATEGORY` - String for ComfyUI menu organization
- `IS_CHANGED(cls)` - Return `float("inf")` for nodes that should always re-execute
