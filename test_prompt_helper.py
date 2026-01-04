#!/usr/bin/env python3
"""
Test script for the OpenAIPromptGenerator class
"""

import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the module directly since it's not a package
import importlib.util

spec = importlib.util.spec_from_file_location("prompt_helper", "prompt-helper.py")
prompt_helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prompt_helper)
OpenAIPromptGenerator = prompt_helper.OpenAIPromptGenerator

def test_basic_functionality():
    """Test basic prompt generation without API calls"""
    print("Testing basic prompt generation...")
    
    # Create an instance
    generator = OpenAIPromptGenerator()
    
    # Test with sample data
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
    
    print("Generated Prompt:")
    print(result["prompt"])
    print("\nNegative Prompt:")
    print(result["negative_prompt"])
    print("\n" + "="*50)

def test_with_weighting():
    """Test prompt generation with weighting"""
    print("Testing prompt generation with weighting...")
    
    generator = OpenAIPromptGenerator()
    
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
    
    print("Generated Prompt with Weighting:")
    print(result["prompt"])
    print("\n" + "="*50)

def test_empty_values():
    """Test with empty values"""
    print("Testing with empty values...")
    
    generator = OpenAIPromptGenerator()
    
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
    
    print("Generated Prompt (Empty):")
    print(repr(result["prompt"]))
    print("\n" + "="*50)

if __name__ == "__main__":
    print("Testing OpenAIPromptGenerator...\n")
    test_basic_functionality()
    test_with_weighting()
    test_empty_values()
    print("All tests completed!")
