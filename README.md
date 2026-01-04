# ComfyUI Prompt Helper

A professional ComfyUI custom node for generating refined text-to-image prompts with structured controls and AI-powered enhancement.

## Features

- **Structured Prompt Builder** - Create professional prompts using a guided form with categorized parameters
- **Pre-defined Options** - Dropdown menus for common photographic and artistic settings
- **AI Refinement** - Optional AI-powered prompt enhancement via OpenAI or Ollama APIs
- **Multi-language Support** - Interface labels in both English and Chinese
- **Negative Prompt Generation** - Automatically generates negative prompts from exclusion clauses
- **Weighting Support** - Apply custom weights to prompt elements using `key::value` syntax

## Installation

1. Navigate to your ComfyUI `custom_nodes` directory:
```bash
cd path/to/ComfyUI/custom_nodes
```

2. Clone this repository:
```bash
git clone https://github.com/your-username/ComfyUI-prompt-helper.git
```

3. Restart ComfyUI

## Usage

### Basic Prompt Generation

1. In ComfyUI, right-click and navigate to `prompt_engineering` → `OpenAI Prompt Generator (Prompt Helper)`

2. Fill in the desired parameters:
   - **Subject** - Main subject/character
   - **Scene Setting** - Environment/setting
   - **Time/Lighting** - Time of day and lighting conditions
   - **Mood/Atmosphere** - Emotional tone
   - **Composition** - Frame arrangement (rule of thirds, golden ratio, etc.)
   - **Camera Angle** - Perspective (low-angle, high-angle, etc.)
   - **Focal Length** - Lens focal length (24mm, 50mm, 85mm, etc.)
   - **Lens Type** - Prime, zoom, wide-angle, etc.
   - **Depth of Field** - DOF effect (shallow, deep, bokeh)
   - **Art Style** - Art movement or medium
   - **Color Palette** - Color scheme (vibrant, muted, pastel, etc.)
   - **Texture Detail** - Surface characteristics
   - **Lighting Style** - Lighting technique (Rembrandt, volumetric, etc.)
   - **Reference Artists** - Artists for inspiration
   - **Render Engine** - Octane, Blender Cycles, Unreal Engine, etc.
   - **Aspect Ratio** - Output dimensions (16:9, 4:3, etc.)
   - **Resolution** - Output quality (4K, 8K, etc.)
   - **Medium Type** - Digital painting, oil on canvas, photograph, etc.
   - **Year/Era** - Time period or style era
   - **Exclude Clauses** - Elements to exclude (comma-separated)

3. The node outputs two values:
   - **Prompt** - The generated positive prompt
   - **Negative Prompt** - Generated from exclude clauses

### AI Refinement

To enable AI-powered prompt enhancement:

1. Set `Use AI Refinement` to `True`
2. Configure API settings:
   - **API Provider** - Choose `openai` or `ollama`
   - **API Base URL** - OpenAI API endpoint (default: `https://api.openai.com/v1`)
   - **API Key** - Your OpenAI API key
   - **Model Name** - Select from preset models or enter custom model name
   - **Ollama Base URL** - For Ollama provider (default: `http://localhost:11434`)

### Weighting Syntax

Apply weights to emphasize specific elements:
```
cyberpunk::1.5, neon::2, samurai::1.2
```

## Prompt Format

The node constructs prompts following this professional structure:

```
[Subject] in a [Scene/Setting], [Time of Day] lighting, [Mood/Emotion] atmosphere.
[Composition] – [Camera Angle] – [Focal Length] – [Lens] – [Depth of Field].
[Art Style] with [Color Palette], [Texture Detail], [Lighting Style].
[Reference Artists] – [Render Engine] – [Aspect Ratio] – [Resolution] – [Medium] – [Year/Style].
```

### Example Output

```
A cyber-punk samurai standing in a neon-lit Tokyo alley, dusk lighting, tense atmosphere.
Portrait composition, low-angle shot, 50 mm lens, shallow depth of field.
Hyper-realistic digital art with vibrant neon palette, high-detail textures, rim lighting.
Inspired by Syd Mead and Hajime Sorayama – rendered in Octane – 16:9 – 4K – digital – 2024.
```

## Development

### Running Tests

```bash
# Test the node
python ComfyUI-Prompt-Helper/test_node.py

# Test prompt generation
python test_prompt_helper.py
```

### Project Structure

```
ComfyUI-prompt-helper/
├── ComfyUI-Prompt-Helper/
│   ├── __init__.py           # Plugin entry point
│   ├── test_node.py          # Node tests
│   └── nodes/
│       └── prompt_helper.py  # Main node implementation
├── test_prompt_helper.py     # Additional tests
├── simple_test.py
├── final_test.py
└── README.md
```

## Requirements

- Python 3.8+
- ComfyUI
- requests
- Pillow (PIL)

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
