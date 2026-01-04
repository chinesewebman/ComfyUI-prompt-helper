import requests
import json
from PIL import Image, ImageDraw, ImageFont
import sys

class OpenAIPromptGenerator:
    CATEGORY = "prompt_engineering"
    DESCRIPTION = "Generate professional text-to-image prompts with AI refinement"
    
    @classmethod
    def IS_CHANGED(cls):
        return float("inf")
    
    RETURN_TYPES = ("STRING", "STRING")
    FUNCTION = "execute"
    
    # Example prompts for quick reference
    EXAMPLE_PROMPTS = {
        "Fantasy Landscape": "A towering crystal citadel atop a misty mountain, dawn lighting, awe-inspiring atmosphere. Panorama composition, high-angle, 24 mm lens, deep DOF. Digital painting with pastel palette, crystalline textures, volumetric light. Inspired by James Gould - rendered in Blender Cycles - 21:9 - 8K - oil-on-canvas style.",
        "Portrait": "Elegant 1920s aristocrat in flapper dress, soft golden hour lighting, contemplative mood. Close-up, eye-level, 85 mm lens, shallow DOF. Photorealistic portrait with muted earth tones, silk texture, Rembrandt lighting. By Richard Avedon - rendered in Unreal Engine - 4:5 - 4K - photograph.",
        "Sci-Fi Vehicle": "Futuristic hover-car slicing through neon-rain cityscape, night lighting, adrenaline-filled. Wide-angle, low-angle, 16 mm lens, shallow DOF. Hyper-realistic render with vibrant neon palette, reflective surfaces, cinematic lighting. Inspired by Syd Mead - Octane - 16:9 - 4K - 3D model."
    }
    
    # Prompt checklist for reference
    PROMPT_CHECKLIST = [
        "Subject - Who/what is it?",
        "Scene - Where?",
        "Time / Lighting - When and how?",
        "Mood - Feeling?",
        "Composition - How arranged?",
        "Camera - Angle, lens, focal length, DOF.",
        "Style - Art movement or medium.",
        "Palette & Texture - Colors and surfaces.",
        "Lighting - Technique.",
        "References - Artists, render engines, era.",
        "Aspect / Resolution - Output specs.",
        "Exclude - Anything to avoid.",
        "Weight - Prioritize components."
    ]
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "subject": ("STRING", {"default": "", "multiline": True, "placeholder": "主要主体/人物 (Main subject/character)"}),
                "scene_setting": ("STRING", {"default": "", "multiline": True, "placeholder": "场景环境 (Scene environment/setting)"}),
                "time_day_lighting": (["", "dawn lighting", "noon lighting", "dusk lighting", "night lighting", "back-lit", "rim lighting", "chiaroscuro"], {"default": "", "tooltip": "时间/光照设置 (Time of day and lighting)"}),
                "mood_atmosphere": (["", "eerie", "joyful", "melancholic", "dynamic", "nostalgic", "tense", "contemplative", "awe-inspiring"], {"default": "", "tooltip": "情绪氛围 (Mood and atmosphere)"}),
                "composition": (["", "rule of thirds", "golden ratio", "close-up", "wide-angle", "panoramic", "portrait", "landscape", "centered"], {"default": "", "tooltip": "构图方式 (Composition style)"}),
                "camera_angle": (["", "low-angle", "high-angle", "eye-level", "Dutch tilt", "bird's-eye", "worm's-eye"], {"default": "", "tooltip": "相机角度 (Camera angle/perspective)"}),
                "focal_length": (["", "24 mm", "35 mm", "50 mm", "85 mm", "200 mm", "macro", "fisheye", "16 mm"], {"default": "", "tooltip": "焦距设置 (Focal length)"}),
                "lens_type": (["", "prime", "zoom", "wide-angle", "telephoto", "macro", "tilt-shift", "anamorphic"], {"default": "", "tooltip": "镜头类型 (Lens type)"}),
                "depth_field": (["", "shallow DOF", "deep DOF", "bokeh", "selective focus", "cinematic DOF"], {"default": "", "tooltip": "景深效果 (Depth of field effect)"}),
                "art_style": (["", "hyper-realism", "watercolor", "oil painting", "anime", "photorealistic", "comic book", "abstract", "digital art", "charcoal"], {"default": "", "tooltip": "艺术风格 (Art style/movement)"}),
                "color_palette": (["", "vibrant neon", "muted earth tones", "monochrome", "pastel", "warm tones", "cool tones", "high contrast"], {"default": "", "tooltip": "色彩调色板 (Color palette)"}),
                "texture_detail": (["", "high-detail", "smooth", "grainy", "brushstroke", "pixelated", "crystalline", "reflective"], {"default": "", "tooltip": "纹理细节 (Texture and detail level)"}),
                "lighting_style": (["", "Rembrandt", "backlight", "volumetric", "HDR", "cinematic", "soft light", "hard light", "ambient"], {"default": "", "tooltip": "光照风格 (Lighting technique/style)"}),
                "reference_artists": ("STRING", {"default": "", "multiline": True, "placeholder": "参考艺术家 (Reference artists/inspirations)"}),
                "render_engine": (["", "Octane", "Blender Cycles", "Unreal Engine", "V-Ray", "Arnold", "Redshift", "Eevee"], {"default": "", "tooltip": "渲染引擎 (Render engine)"}),
                "aspect_ratio": (["", "4:3", "16:9", "3:2", "1:1", "9:16", "21:9", "4:5"], {"default": "", "tooltip": "宽高比 (Aspect ratio)"}),
                "resolution": (["", "4K", "8K", "2048x2048", "high-resolution", "ultra HD", "2K", "1080p"], {"default": "", "tooltip": "分辨率 (Resolution)"}),
                "medium_type": (["", "digital painting", "oil on canvas", "charcoal", "charcoal + ink", "watercolor", "3D model", "photograph"], {"default": "", "tooltip": "媒介类型 (Medium type)"}),
                "year_era": (["", "1920s Art Deco", "1950s retro", "1980s synthwave", "present day", "2050s cyber-future", "medieval", "Renaissance", "futuristic"], {"default": "", "tooltip": "年代/时代 (Year/era/style period)"}),
                "exclude_clauses": ("STRING", {"default": "", "multiline": True, "placeholder": "排除元素 (Elements to exclude from image)"}),
                
                # API Configuration
                "api_base_url": ("STRING", {"default": "https://api.openai.com/v1", "tooltip": "API基础URL (API base URL)"}),
                "api_key": ("STRING", {"default": "", "password": True, "tooltip": "API密钥 (API key - required for OpenAI)"}),
                "model_name": (["gpt-3.5-turbo", "gpt-4", "text-davinci-003", "claude-2", "QwQ", "deepseek-r1", "qwen3", "gpt-oss"], {"default": "gpt-3.5-turbo", "tooltip": "模型选择 (Model selection)"}),
                "custom_model": ("STRING", {"default": "", "placeholder": "输入自定义模型名称 (overrides model selection)", "tooltip": "自定义模型名称 (Custom model name)"}),
                "api_provider": (["openai", "ollama"], {"default": "openai", "tooltip": "API提供商 (API provider - OpenAI or Ollama)"}),
                "ollama_base_url": ("STRING", {"default": "http://localhost:11434", "tooltip": "Ollama基础URL (Ollama base URL - default localhost:11434)"}),
                "use_ai_refinement": ("BOOLEAN", {"default": False, "tooltip": "使用AI优化 (Use AI to refine prompt)"})
            },
            "optional": {
                "weighting_values": ("STRING", {"default": "", "multiline": True, "placeholder": "权重值 (Weighting values - key::value format)"})
            }
        }


    def execute(self, subject, scene_setting, time_day_lighting, mood_atmosphere, composition, camera_angle,
                focal_length, lens_type, depth_field, art_style, color_palette, texture_detail, lighting_style,
                reference_artists, render_engine, aspect_ratio, resolution, medium_type, year_era, exclude_clauses,
                api_base_url, api_key, model_name, custom_model, api_provider, ollama_base_url, use_ai_refinement, weighting_values=""):
        
        # Use custom model if provided, otherwise use selected model
        final_model_name = custom_model.strip() if custom_model and custom_model.strip() else model_name
        
        # Filter out empty values and construct the prompt sections
        prompt_sections = []
        
        # Main subject section
        if subject and scene_setting and time_day_lighting and mood_atmosphere:
            prompt_sections.append(f"{subject} in a {scene_setting}, {time_day_lighting}, {mood_atmosphere}.")
        
        # Camera and composition section
        camera_parts = [comp for comp in [composition, camera_angle, focal_length, lens_type, depth_field] if comp]
        if camera_parts:
            prompt_sections.append(" - ".join(camera_parts) + ".")
        
        # Style and appearance section
        style_parts = [part for part in [art_style, color_palette, texture_detail, lighting_style] if part]
        if style_parts:
            prompt_sections.append(f"{art_style} with {', '.join([p for p in [color_palette, texture_detail, lighting_style] if p])}.")
        
        # Technical and reference section
        tech_parts = [part for part in [reference_artists, render_engine, aspect_ratio, resolution, medium_type, year_era] if part]
        if tech_parts:
            prompt_sections.append(" - ".join(tech_parts) + ".")
        
        # Add exclude clauses if any
        if exclude_clauses and exclude_clauses.strip():
            prompt_sections.append(f"Exclusions: {exclude_clauses}")

        full_prompt = "  ".join(prompt_sections)

        # Apply weighting if provided
        if weighting_values and weighting_values.strip():
            try:
                weighting_dict = {}
                for item in weighting_values.split(","):
                    item = item.strip()
                    if "::" in item:
                        key, value = item.split("::", 1)
                        weighting_dict[key.strip()] = value.strip()
                
                # Apply weights to specific parts of the prompt
                if weighting_dict:
                    weighted_parts = []
                    for part in full_prompt.split():
                        for key, weight in weighting_dict.items():
                            if key.lower() in part.lower():
                                part = f"{part}::{weight}"
                        weighted_parts.append(part)
                    full_prompt = " ".join(weighted_parts)
            except Exception as e:
                print(f"Error applying weighting: {e}")

        # Generate negative prompt if needed
        negative_prompt = ""
        if exclude_clauses and exclude_clauses.strip():
            negative_prompts = []
            for clause in exclude_clauses.split(","):
                clause = clause.strip()
                if clause:
                    negative_prompts.append(f"-{clause}")
            negative_prompt = " ".join(negative_prompts)

        # Use AI API to refine the prompt if enabled
        if use_ai_refinement:
            try:
                if api_provider == "openai":
                    if not api_key.strip():
                        print("OpenAI API key is required but not provided")
                        return (full_prompt, negative_prompt)
                    
                    headers = {
                        "Authorization": f"Bearer {api_key.strip()}",
                        "Content-Type": "application/json"
                    }
                    
                    payload = {
                        "model": final_model_name,
                        "messages": [{
                            "role": "user",
                            "content": f"Refine this image generation prompt to make it more professional and effective. Keep the original structure but enhance the language and details:\n\n{full_prompt}"
                        }],
                        "temperature": 0.7,
                        "max_tokens": 1000
                    }

                    response = requests.post(f"{api_base_url}/chat/completions", headers=headers, json=payload, timeout=30)
                    if response.status_code == 200:
                        response_data = response.json()
                        refined_prompt = response_data["choices"][0]["message"]["content"]
                        full_prompt = refined_prompt.strip()
                    else:
                        print(f"OpenAI API error: {response.status_code} - {response.text}")
                
                elif api_provider == "ollama":
                    # Ollama API endpoint
                    ollama_url = f"{ollama_base_url}/api/generate"
                    
                    payload = {
                        "model": final_model_name,
                        "prompt": f"Refine this image generation prompt to make it more professional and effective. Keep the original structure but enhance the language and details:\n\n{full_prompt}",
                        "stream": False,
                        "options": {
                            "temperature": 0.7
                        }
                    }

                    response = requests.post(ollama_url, json=payload, timeout=30)
                    if response.status_code == 200:
                        response_data = response.json()
                        refined_prompt = response_data["response"]
                        full_prompt = refined_prompt.strip()
                    else:
                        print(f"Ollama API error: {response.status_code} - {response.text}")
                
            except Exception as e:
                print(f"Error calling AI API: {e}")
        
        return (full_prompt, negative_prompt)

    def _create_error_image(self, error_msg: str):
        """Creates an image displaying the error message."""
        img = Image.new('RGB', (512, 512), color='#300000')
        draw = ImageDraw.Draw(img)
        try:
            # Try to load a common cross-platform font
            font_path = "Arial.ttf" if sys.platform == "win32" else "/System/Library/Fonts/Helvetica.ttc"
            font = ImageFont.truetype(font_path, 18)
        except IOError:
            font = ImageFont.load_default()

        # Simple text wrapping
        lines = []
        words = error_msg.split()
        line = ""
        for word in words:
            if len(line + " " + word) < 50:
                line += " " + word
            else:
                lines.append(line.strip())
                line = word
        lines.append(line.strip())
        
        draw.text((10, 10), "Prompt Helper Error:", fill='#ff4444', font=font)
        for i, line in enumerate(lines[:20]): # Limit number of lines
            draw.text((10, 40 + i * 20), line, fill='white', font=font)
            
        return img
