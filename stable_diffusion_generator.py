import torch
from diffusers import StableDiffusionPipeline
import warnings

# Suppress warnings
warnings.filterwarnings("ignore")

print("AI Image Generator (using Stable Diffusion - Free & Local)\n")

try:
    # Check if GPU is available
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    if device == "cpu":
        print("Note: CPU mode will be slower. GPU recommended for faster generation.")
    
    # Load the model (this will download on first run - ~4GB)
    print("Loading Stable Diffusion model...")
    pipe = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
        safety_checker=None,
        requires_safety_checker=False
    )
    
    pipe = pipe.to(device)
    
    # Get user prompt
    prompt = input("Describe the image you want: ")
    
    print("\nGenerating image... (this may take 30-60 seconds on CPU)")
    
    # Generate image
    image = pipe(
        prompt,
        num_inference_steps=20,  # Lower for faster generation
        guidance_scale=7.5
    ).images[0]
    
    # Save image
    output_path = "generated_image.png"
    image.save(output_path)
    
    print(f"\n✅ Image generated and saved as '{output_path}'")
    print(f"📁 Check your folder: {output_path}")
    
except ImportError:
    print("❌ Error: Required packages not installed.")
    print("Install with: pip install torch diffusers transformers accelerate")
    print("For GPU support: pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Make sure you have enough disk space (~5GB)")
    print("2. Check your internet connection for model download")
    print("3. Try running: pip install --upgrade diffusers transformers accelerate")
