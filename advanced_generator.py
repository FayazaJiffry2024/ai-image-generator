import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
import warnings
import os
from datetime import datetime
import random

# Suppress warnings
warnings.filterwarnings("ignore")

class AdvancedImageGenerator:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.pipe = None
        self.output_dir = "generated_images"
        
        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Creative presets
        self.presets = {
            "1": {"name": "Photorealistic", "style": "photorealistic, high detail, 8k, professional photography"},
            "2": {"name": "Anime Style", "style": "anime style, manga, cel shading, vibrant colors"},
            "3": {"name": "Oil Painting", "style": "oil painting, classical art, brush strokes, masterpiece"},
            "4": {"name": "Cyberpunk", "style": "cyberpunk, neon lights, futuristic, synthwave"},
            "5": {"name": "Fantasy Art", "style": "fantasy art, magical, ethereal, digital painting"},
            "6": {"name": "Custom Style", "style": ""}
        }
        
        # Negative prompts (things to avoid)
        self.negative_prompts = [
            "blurry, low quality, distorted, bad anatomy, disfigured, ugly, poor quality",
            "text, watermark, signature, username, logo",
            "duplicate, morbid, mutilated, extra fingers, mutated hands",
            "poorly drawn hands, poorly drawn face, mutation, deformed"
        ]
    
    def load_model(self):
        print(f"🎨 Advanced AI Image Generator")
        print(f"📱 Using device: {self.device}")
        if self.device == "cpu":
            print("⚠️  CPU mode detected. Generation will take 2-5 minutes.")
        else:
            print("🚀 GPU detected! Fast generation enabled.")
        
        print("\n📦 Loading Stable Diffusion model...")
        
        # Load model with better scheduler
        self.pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            safety_checker=None,
            requires_safety_checker=False
        )
        
        # Use better scheduler for quality
        self.pipe.scheduler = DPMSolverMultistepScheduler.from_config(self.pipe.scheduler.config)
        self.pipe = self.pipe.to(self.device)
        
        print("✅ Model loaded successfully!")
    
    def show_menu(self):
        print("\n" + "="*50)
        print("🎨 CREATIVE IMAGE GENERATOR")
        print("="*50)
        
        print("\n🎭 Choose a style preset:")
        for key, preset in self.presets.items():
            print(f"   {key}. {preset['name']}")
        
        print("\n⚙️  Advanced Options:")
        print("   7. Batch Generate (multiple images)")
        print("   8. Image Variations (modify existing)")
        print("   9. Help & Tips")
        print("   0. Exit")
    
    def get_user_choice(self):
        while True:
            choice = input("\n👉 Enter your choice (1-9, 0 to exit): ").strip()
            if choice in self.presets or choice in ["7", "8", "9", "0"]:
                return choice
            print("❌ Invalid choice. Please try again.")
    
    def generate_image(self, prompt, style_suffix="", negative_prompt="", num_images=1):
        full_prompt = f"{prompt}, {style_suffix}" if style_suffix else prompt
        
        if not negative_prompt:
            negative_prompt = ", ".join(random.sample(self.negative_prompts, 2))
        
        print(f"\n🎯 Generating: '{full_prompt[:50]}...' ({'GPU' if self.device == 'cuda' else 'CPU'})")
        print("⏳ This will take 2-5 minutes on CPU, 30 seconds on GPU...")
        
        images = []
        for i in range(num_images):
            # Generate with better parameters
            image = self.pipe(
                prompt=full_prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=25,  # Better quality
                guidance_scale=7.5,      # Creativity balance
                width=512,
                height=512
            ).images[0]
            
            # Save with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.output_dir}/image_{timestamp}_{i+1}.png"
            image.save(filename)
            images.append(filename)
            
            print(f"✅ Image {i+1} saved: {filename}")
        
        return images
    
    def batch_generate(self):
        print("\n🔄 BATCH GENERATION MODE")
        prompts = input("📝 Enter prompts (separated by commas): ").split(",")
        prompts = [p.strip() for p in prompts if p.strip()]
        
        style_choice = input("🎨 Use style preset? (1-6, or Enter for none): ").strip()
        style_suffix = self.presets.get(style_choice, {}).get("style", "")
        
        all_images = []
        for i, prompt in enumerate(prompts):
            print(f"\n🎯 Generating image {i+1}/{len(prompts)}")
            images = self.generate_image(prompt, style_suffix)
            all_images.extend(images)
        
        print(f"\n🎉 Batch complete! Generated {len(all_images)} images in '{self.output_dir}' folder.")
        return all_images
    
    def show_help(self):
        print("\n" + "="*50)
        print("📚 CREATIVE TIPS & HELP")
        print("="*50)
        
        print("\n✨ PROMPT WRITING TIPS:")
        print("• Be specific: 'a red sports car' vs 'a car'")
        print("• Add details: 'a red sports car, racing on highway, motion blur'")
        print("• Include style: 'a red sports car, anime style, vibrant colors'")
        print("• Use adjectives: 'beautiful, stunning, epic, dramatic'")
        
        print("\n🎯 CREATIVE PROMPT EXAMPLES:")
        print("• 'a majestic dragon flying over mountains at sunset, fantasy art'")
        print("• 'cyberpunk city street, neon lights, raining, photorealistic'")
        print("• 'cute robot reading a book in library, warm lighting, oil painting'")
        print("• 'futuristic spaceship approaching alien planet, sci-fi, cinematic'")
        
        print("\n⚡ PERFORMANCE TIPS:")
        print("• GPU: 30 seconds per image")
        print("• CPU: 2-5 minutes per image")
        print("• First run loads model, subsequent runs are faster")
        
        print("\n📁 OUTPUT:")
        print(f"• Images saved in '{self.output_dir}' folder")
        print("• Filename format: image_YYYYMMDD_HHMMSS_1.png")
        
        input("\n👉 Press Enter to continue...")
    
    def run(self):
        try:
            self.load_model()
            
            while True:
                self.show_menu()
                choice = self.get_user_choice()
                
                if choice == "0":
                    print("\n👋 Thanks for using Creative Image Generator!")
                    break
                
                elif choice == "7":
                    self.batch_generate()
                
                elif choice == "8":
                    print("\n🔄 IMAGE VARIATION MODE")
                    print("(This would require img2img - coming in next version!)")
                    input("👉 Press Enter to continue...")
                
                elif choice == "9":
                    self.show_help()
                
                else:
                    # Single image generation with preset
                    preset = self.presets[choice]
                    prompt = input(f"\n📝 Describe your {preset['name'].lower()} image: ")
                    
                    if not prompt.strip():
                        print("❌ Prompt cannot be empty!")
                        continue
                    
                    style_suffix = preset["style"] if choice != "6" else input("🎨 Enter custom style: ")
                    
                    self.generate_image(prompt, style_suffix)
                    
                    print(f"\n🎉 Image saved in '{self.output_dir}' folder!")
                    
                    # Ask if user wants to continue
                    again = input("\n🔄 Generate another image? (y/n): ").lower()
                    if again != 'y':
                        print("\n👋 Thanks for using Creative Image Generator!")
                        break
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    generator = AdvancedImageGenerator()
    generator.run()
