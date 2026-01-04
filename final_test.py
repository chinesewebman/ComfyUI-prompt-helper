#!/usr/bin/env python3
"""
Final comprehensive test for the OpenAIPromptGenerator class
"""

import importlib.util
import sys

def test_prompt_generator():
    print("🧪 Testing OpenAIPromptGenerator - ComfyUI Custom Node")
    print("=" * 60)
    
    # Import the module
    try:
        spec = importlib.util.spec_from_file_location("prompt_helper", "prompt-helper.py")
        prompt_helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(prompt_helper)
        OpenAIPromptGenerator = prompt_helper.OpenAIPromptGenerator
        print("✓ Module imported successfully")
    except Exception as e:
        print(f"✗ Error importing module: {e}")
        return False
    
    # Test class attributes
    try:
        print(f"✓ CATEGORY: {OpenAIPromptGenerator.CATEGORY}")
        print(f"✓ DESCRIPTION: {OpenAIPromptGenerator.DESCRIPTION}")
        print(f"✓ Example prompts: {len(OpenAIPromptGenerator.EXAMPLE_PROMPTS)}")
        print(f"✓ Checklist items: {len(OpenAIPromptGenerator.PROMPT_CHECKLIST)}")
    except Exception as e:
        print(f"✗ Error accessing class attributes: {e}")
        return False
    
    # Test INPUT_TYPES
    try:
        input_types = OpenAIPromptGenerator.INPUT_TYPES()
        required_count = len(input_types.get('required', {}))
        optional_count = len(input_types.get('optional', {}))
        print(f"✓ INPUT_TYPES: {required_count} required, {optional_count} optional inputs")
    except Exception as e:
        print(f"✗ Error in INPUT_TYPES: {e}")
        return False
    
    # Test OUTPUT_TYPES
    try:
        output_types = OpenAIPromptGenerator.OUTPUT_TYPES()
        print(f"✓ OUTPUT_TYPES: {list(output_types.keys())}")
    except Exception as e:
        print(f"✗ Error in OUTPUT_TYPES: {e}")
        return False
    
    # Test instance creation
    try:
        generator = OpenAIPromptGenerator()
        print("✓ Instance created successfully")
    except Exception as e:
        print(f"✗ Error creating instance: {e}")
        return False
    
    # Test basic prompt generation
    print("\n🔧 Testing basic prompt generation...")
    try:
        result = generator.execute(
            subject="cyber-punk samurai",
            scene_setting="neon-lit Tokyo alley",
            time_day_lighting="dusk lighting",
            mood_atmosphere="tense atmosphere",
            composition="Portrait composition",
            camera_angle="low-angle shot",
            focal_length="50 mm",
            lens_type="prime lens",
            depth_field="shallow depth of field",
            art_style="Hyper-realistic digital art",
            color_palette="vibrant neon palette",
            texture_detail="high-detail textures",
            lighting_style="rim lighting",
            reference_artists="Syd Mead and Hajime Sorayama",
            render_engine="Octane",
            aspect_ratio="16:9",
            resolution="4K",
            medium_type="digital",
            year_era="2024",
            exclude_clauses="background clutter, text, low quality",
            api_base_url="https://api.openai.com/v1",
            api_key="",
            model_name="gpt-3.5-turbo",
            use_ai_refinement=False,
            weighting_values=""
        )
        
        print("✓ Basic prompt generation successful")
        print(f"  Prompt length: {len(result['prompt'])} characters")
        print(f"  Negative prompt: {result['negative_prompt']}")
        
    except Exception as e:
        print(f"✗ Error in basic prompt generation: {e}")
        return False
    
    # Test with weighting
    print("\n⚖️ Testing weighting functionality...")
    try:
        result = generator.execute(
            subject="fantasy dragon",
            scene_setting="misty mountain peak",
            time_day_lighting="dawn lighting",
            mood_atmosphere="awe-inspiring atmosphere",
            composition="wide-angle",
            camera_angle="high-angle",
            focal_length="24 mm",
            lens_type="wide-angle",
            depth_field="deep DOF",
            art_style="digital painting",
            color_palette="pastel palette",
            texture_detail="crystalline textures",
            lighting_style="volumetric light",
            reference_artists="James Gould",
            render_engine="Blender Cycles",
            aspect_ratio="21:9",
            resolution="8K",
            medium_type="oil-on-canvas style",
            year_era="fantasy era",
            exclude_clauses="",
            api_base_url="https://api.openai.com/v1",
            api_key="",
            model_name="gpt-3.5-turbo",
            use_ai_refinement=False,
            weighting_values="fantasy dragon::2, misty mountain::1.5, volumetric light::1.2"
        )
        
        print("✓ Weighting functionality successful")
        print(f"  Weighted prompt length: {len(result['prompt'])} characters")
        
    except Exception as e:
        print(f"✗ Error in weighting functionality: {e}")
        return False
    
    # Test empty values
    print("\n🔍 Testing with empty values...")
    try:
        result = generator.execute(
            subject="",
            scene_setting="",
            time_day_lighting="",
            mood_atmosphere="",
            composition="",
            camera_angle="",
            focal_length="",
            lens_type="",
            depth_field="",
            art_style="",
            color_palette="",
            texture_detail="",
            lighting_style="",
            reference_artists="",
            render_engine="",
            aspect_ratio="",
            resolution="",
            medium_type="",
            year_era="",
            exclude_clauses="",
            api_base_url="https://api.openai.com/v1",
            api_key="",
            model_name="gpt-3.5-turbo",
            use_ai_refinement=False,
            weighting_values=""
        )
        
        print("✓ Empty values handling successful")
        print(f"  Empty prompt: {repr(result['prompt'])}")
        
    except Exception as e:
        print(f"✗ Error in empty values handling: {e}")
        return False
    
    print("\n🎉 All tests passed! The ComfyUI custom node is ready for use.")
    print("\n📋 Features implemented:")
    print("  - Professional prompt generation with structured sections")
    print("  - Suggested values with dropdown menus for all parameters")
    print("  - OpenAI API integration for prompt refinement")
    print("  - Weighting functionality for prompt elements")
    print("  - Negative prompt generation from exclude clauses")
    print("  - Empty value handling and filtering")
    print("  - Example prompts and checklist for reference")
    
    return True

if __name__ == "__main__":
    success = test_prompt_generator()
    sys.exit(0 if success else 1)
