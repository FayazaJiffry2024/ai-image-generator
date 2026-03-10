try:
    import torch
    print("✅ PyTorch imported successfully")
    print(f"Version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    from diffusers import StableDiffusionPipeline
    print("✅ Diffusers imported successfully")
    
    print("🎉 All packages ready! Run: python stable_diffusion_generator.py")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Run: pip install torch diffusers transformers accelerate Pillow")
except Exception as e:
    print(f"❌ Error: {e}")
