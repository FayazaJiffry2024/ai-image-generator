# 🎨 AI Image Generator

A powerful, free, and local AI image generator using Stable Diffusion. Create stunning images without API costs or internet connection!

## ✨ Features

- 🆓 **100% Free** - No API costs, no subscriptions
- 🏠 **Local Generation** - Works completely offline
- 🎨 **Multiple Styles** - Photorealistic, Anime, Oil Painting, Cyberpunk, Fantasy
- 🚀 **Fast Generation** - GPU support for 30-second generation
- 📁 **Organized Output** - Timestamped images in dedicated folder
- 🔄 **Batch Processing** - Generate multiple images at once
- 🎯 **User-Friendly** - Interactive menu with helpful tips
- ⚡ **High Quality** - Advanced Stable Diffusion pipeline

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- ~5GB disk space for model files

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-image-generator.git
cd ai-image-generator
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the generator**
```bash
python advanced_generator.py
```

## 📦 Dependencies

```txt
torch
diffusers
transformers
accelerate
Pillow
```

## 🎯 Usage

### Basic Usage
```bash
python advanced_generator.py
```

### Menu Options
1. **Photorealistic** - Realistic photo-style images
2. **Anime Style** - Manga and anime art
3. **Oil Painting** - Classical painting style
4. **Cyberpunk** - Neon-lit futuristic scenes
5. **Fantasy Art** - Magical and ethereal artwork
6. **Custom Style** - Define your own artistic style
7. **Batch Generate** - Create multiple images from multiple prompts
8. **Image Variations** - Create variations of existing images (coming soon)
9. **Help & Tips** - Creative guidance and prompt examples

## 🎨 Creative Prompt Examples

### Photorealistic
```
a majestic lion in african savanna at sunset, photorealistic, high detail, 8k
```

### Anime Style
```
magical girl with glowing sword, anime style, vibrant colors, dynamic pose
```

### Oil Painting
```
peaceful lake with mountains, oil painting, classical art, masterpiece
```

### Cyberpunk
```
futuristic city street, neon lights, flying cars, cyberpunk, synthwave
```

### Fantasy Art
```
dragon sleeping on treasure hoard, fantasy art, magical, ethereal, glowing
```

## 📁 Output Structure

```
ai-image-generator/
├── generated_images/
│   ├── image_20260305_154512_1.png
│   ├── image_20260305_155023_1.png
│   └── ...
├── advanced_generator.py
├── stable_diffusion_generator.py
├── check_setup.py
├── requirements.txt
└── README.md
```

## ⚡ Performance

| Device | Generation Time | Quality |
|--------|----------------|---------|
| GPU (CUDA) | ~30 seconds | High |
| CPU | 2-5 minutes | High |

### First Run
- Downloads ~4.27GB model files (one-time only)
- Subsequent runs load model from cache

## 🛠️ Advanced Features

### Batch Generation
Generate multiple images from multiple prompts in one session:
```
📝 Enter prompts (separated by commas): 
a red sports car, a blue ocean sunset, a green forest path
```

### Negative Prompts
Automatically applies negative prompts to avoid:
- Blurry or low-quality images
- Distorted anatomy
- Watermarks and text
- Poorly drawn features

### Custom Styling
Create your own artistic styles by combining prompts:
```
📝 Describe your image: futuristic robot
🎨 Enter custom style: steampunk, brass gears, victorian era
```

## 🔧 Configuration

### GPU Support
If you have an NVIDIA GPU, ensure CUDA is installed:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Model Cache
Models are cached in:
- Windows: `C:\Users\{username}\.cache\huggingface\hub\`
- Linux/Mac: `~/.cache/huggingface/hub/`

## 🐛 Troubleshooting

### Common Issues

**"CUDA is not available"**
- Solution: Install CUDA-enabled PyTorch or use CPU mode (works fine!)

**"Out of memory"**
- Solution: Use CPU mode or close other GPU applications

**"Model download fails"**
- Solution: Check internet connection for first download, retry later

**"Generation is slow"**
- Solution: This is normal for CPU mode. GPU recommended for speed.

### Performance Tips
- Close unnecessary applications when using CPU mode
- GPU users will see 10x faster generation
- First run is always slowest due to model download

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Ideas for Contributions
- [ ] Image-to-image generation
- [ ] Additional style presets
- [ ] Web interface
- [ ] More model options
- [ ] Batch processing improvements

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Stable Diffusion](https://stability.ai/) - AI model
- [Hugging Face](https://huggingface.co/) - Model hosting
- [Diffusers Library](https://github.com/huggingface/diffusers) - Python library

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section
2. Ensure all dependencies are installed
3. Verify you have enough disk space (~5GB)
4. Create an issue on GitHub

---

**Made with ❤️ by [Your Name]**

⭐ If this project helped you, consider giving it a star on GitHub!
