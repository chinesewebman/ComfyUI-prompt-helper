# ComfyUI Prompt Helper

一个专业的 ComfyUI 自定义节点，用于通过结构化控件和 AI 增强功能生成精细的文生图提示词。

## 功能特性

- **结构化提示词构建器** - 使用分类参数表单创建专业提示词
- **预定义选项** - 常见摄影和艺术设置的下拉菜单
- **AI 优化** - 可选的 AI 驱动提示词增强（支持 OpenAI 或 Ollama API）
- **多语言支持** - 界面标签同时支持英文和中文
- **负向提示词生成** - 自动从排除条款生成负向提示词
- **权重支持** - 使用 `key::value` 语法为提示词元素应用自定义权重

## 安装

1. 导航到您的 ComfyUI `custom_nodes` 目录：
```bash
cd path/to/ComfyUI/custom_nodes
```

2. 克隆此仓库：
```bash
git clone https://github.com/your-username/ComfyUI-prompt-helper.git
```

3. 重启 ComfyUI

## 使用方法

### 基础提示词生成

1. 在 ComfyUI 中，右键点击并导航到 `prompt_engineering` → `OpenAI Prompt Generator (Prompt Helper)`

2. 填写所需参数：
   - **主要主体 (Subject)** - 主要主体/人物
   - **场景环境 (Scene Setting)** - 场景环境/设置
   - **时间/光照 (Time/Lighting)** - 一天中的时间和光照条件
   - **情绪氛围 (Mood/Atmosphere)** - 情感基调
   - **构图 (Composition)** - 画面安排（三分法、黄金比例等）
   - **相机角度 (Camera Angle)** - 视角（低角度、高角度等）
   - **焦距 (Focal Length)** - 镜头焦距（24mm、50mm、85mm 等）
   - **镜头类型 (Lens Type)** - 定焦、变焦、广角等
   - **景深 (Depth of Field)** - 景深效果（浅景深、深景深、散景）
   - **艺术风格 (Art Style)** - 艺术流派或媒介
   - **色彩调色板 (Color Palette)** - 色彩方案（鲜艳、柔和、粉彩等）
   - **纹理细节 (Texture Detail)** - 表面特征
   - **光照风格 (Lighting Style)** - 光照技术（伦勃朗光、体积光等）
   - **参考艺术家 (Reference Artists)** - 灵感来源艺术家
   - **渲染引擎 (Render Engine)** - Octane、Blender Cycles、Unreal Engine 等
   - **宽高比 (Aspect Ratio)** - 输出尺寸（16:9、4:3 等）
   - **分辨率 (Resolution)** - 输出质量（4K、8K 等）
   - **媒介类型 (Medium Type)** - 数字绘画、油画、照片等
   - **年代/时代 (Year/Era)** - 时间段或风格时代
   - **排除条款 (Exclude Clauses)** - 要排除的元素（逗号分隔）

3. 节点输出两个值：
   - **Prompt** - 生成的正向提示词
   - **Negative Prompt** - 从排除条款生成

### AI 优化

要启用 AI 驱动的提示词增强：

1. 将 `使用 AI 优化 (Use AI Refinement)` 设置为 `True`
2. 配置 API 设置：
   - **API 提供商 (API Provider)** - 选择 `openai` 或 `ollama`
   - **API 基础 URL (API Base URL)** - OpenAI API 端点（默认：`https://api.openai.com/v1`）
   - **API 密钥 (API Key)** - 您的 OpenAI API 密钥
   - **模型名称 (Model Name)** - 从预设模型中选择或输入自定义模型名称
   - **Ollama 基础 URL (Ollama Base URL)** - 用于 Ollama 提供商（默认：`http://localhost:11434`）

### 权重语法

应用权重以强调特定元素：
```
赛博朋克::1.5, 霓虹灯::2, 武士::1.2
```

## 提示词格式

节点按照以下专业结构构建提示词：

```
[主体] 位于 [场景/环境]，[一天中的时间] 光照，[情绪/情感] 氛围。
[构图] – [相机角度] – [焦距] – [镜头] – [景深]。
[艺术风格] 搭配 [色彩调色板]，[纹理细节]，[光照风格]。
[参考艺术家] – [渲染引擎] – [宽高比] – [分辨率] – [媒介] – [年代/风格]。
```

### 示例输出

```
A cyber-punk samurai standing in a neon-lit Tokyo alley, dusk lighting, tense atmosphere.
Portrait composition, low-angle shot, 50 mm lens, shallow depth of field.
Hyper-realistic digital art with vibrant neon palette, high-detail textures, rim lighting.
Inspired by Syd Mead and Hajime Sorayama – rendered in Octane – 16:9 – 4K – digital – 2024.
```

## 开发

### 运行测试

```bash
# 测试节点
python ComfyUI-Prompt-Helper/test_node.py

# 测试提示词生成
python test_prompt_helper.py
```

### 项目结构

```
ComfyUI-prompt-helper/
├── ComfyUI-Prompt-Helper/
│   ├── __init__.py           # 插件入口
│   ├── test_node.py          # 节点测试
│   └── nodes/
│       └── prompt_helper.py  # 主节点实现
├── test_prompt_helper.py     # 额外测试
├── simple_test.py
├── final_test.py
└── README.md
```

## 系统要求

- Python 3.8+
- ComfyUI
- requests
- Pillow (PIL)

## 许可证

MIT License

## 贡献

欢迎贡献！请随时提交 Pull Request。
