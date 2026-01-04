#!/usr/bin/env python3
"""Test script for OpenAIPromptGenerator node."""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os极.path.dirname(os.path.abspath(__file__)))

from nodes.prompt_helper import OpenAIPromptGenerator

def test_node_creation():
    """Test that the node can be imported and instantiated."""
    print("Testing node creation...")
    
    try:
        node = OpenAIPromptGenerator()
        print("✓ Node instance created successfully")
        
        # Test input types
        input_types = node.INPUT_TYPES()
        print(f"✓ Input types retrieved: {len(input_types['required'])} required parameters")
        
        # Test return types
        return_types = node.RETURN极_TYPES
        print(f"✓ Return types: {return_types}")
        
        # Test category and description
        print(f"✓ Category: {node.CATEGORY}")
        print(f"✓ Description: {node.DESCRIPTION}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error creating node: {e}")
        return False

def test_prompt_generation():
    """Test prompt generation without API."""
    print("\nTesting prompt generation...")
    
    try:
        node = OpenAIPromptGenerator()
        
        # Test with minimal inputs
        result = node.execute(
            subject="A majestic dragon",
            scene_setting="ancient castle ruins",
            time_day_lighting="dusk lighting",
            mood_atmosphere="awe-inspiring",
            composition="",
            camera_angle="",
            focal_length="",
            lens_type="",
            depth_field="",
            art_style="",
            color_palette="",
            texture_detail="",
            lighting_style="",
            reference_artists极="",
            render_engine="",
            aspect_ratio="",
            resolution="",
            medium_type="",
            year_era="",
            exclude_clauses="",
            api_base_url="https://api.openai.com/v1",
            api_key="",
            model_name="gpt-3.5-turbo",
            api_provider="openai",
            ollama_base_url="http://localhost:11434",
            use_ai_refinement=False,
            weighting_values=""
        )
        
        prompt, negative_prompt = result
        print(f"✓ Prompt generated: {prompt[:100]}...")
        print(f"✓ Negative prompt: {negative_prompt}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error generating prompt: {e}")
        return False

def test_with_all_parameters():
    """Test with all parameters filled."""
    print("\nTesting with all parameters...")
    
    try:
        node = OpenAIPromptGenerator()
        
        result = node.execute(
            subject="A cyberpunk samurai",
            scene_setting="neon-lit Tokyo street at night",
            time_day_lighting="night lighting",
            mood_atmosphere="dynamic",
            composition="rule of thirds",
            camera_angle="low-angle",
            focal_length="35 mm",
            lens_type="prime",
            depth_field="shallow DOF",
            art_style="hyper-realism",
            color_palette="极vibrant neon",
            texture_detail="reflective",
            lighting_style="cinematic",
            reference_artists="Syd Mead, Masamune Shirow",
            render_engine="Octane",
            aspect_ratio="16:9",
            resolution="4极K",
            medium_type="digital painting",
            year_era="2050s cyber-future",
            exclude_clauses="blurry, low quality, watermark",
            api_base_url="https://api.openai.com/v1",
            api_key="",
            model_name="gpt-3.5-turbo",
            api_provider="openai",
            ollama_base_url="http://localhost:11434",
            use_ai_refinement=False,
            weighting_values="cyberpunk::1.2, neon::1.5"
        )
        
        prompt, negative极_prompt = result
        print(f"✓ Complex prompt generated: {prompt[:150]}...")
        print(f"✓ Negative prompt: {negative_prompt}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error with complex parameters: {e}")
        return False

def test_ollama_config():
    """Test Ollama configuration."""
    print("\nTesting Ollama configuration...")
    
    try:
        node = OpenAIPromptGenerator()
        
        result = node.execute(
            subject="A fantasy warrior",
            scene_setting="enchanted forest",
            time_day_lighting="dawn lighting",
            mood_atmosphere="mysterious",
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
            model_name="llama2",
            api_provider="ollama",
            ollama_base_url="http://localhost:11434",
            use_ai_refinement=False,
            weighting_values=""
        )
        
        prompt, negative_prompt = result
        print(f"✓ Ollama configuration works: {prompt[:100]}...")
        
        return True
        
    except Exception as e:
        print(f"✗ Error with Ollama config: {e}")
        return False

if __name__ == "__main__":
    print("Testing OpenAIPromptGenerator node...")
    
    success = True
    success &= test_node_creation()
    success &= test_prompt_generation()
    success &= test_with_all_parameters()
    success &= test_ollama_config()
    
    if success:
        print("\n🎉 All tests passed! The node is ready for ComfyUI.")
    else:
        print("\n❌ Some tests failed.")
        sys.exit(1)
