import torch
from diffusers import StableDiffusionPipeline
from PIL import Image, ImageDraw, ImageFont
import os

# Load Stable Diffusion optimized for CPU
model_id = "runwayml/stable-diffusion-v1-5"

# Use float32 for CPU compatibility
pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float32)
pipe = pipe.to("cpu")

def create_visual(prompt, top_text="", bottom_text=""):
    # num_inference_steps=20 makes it faster on CPU (standard is 50)
    image = pipe(prompt, num_inference_steps=20).images[0]
    draw = ImageDraw.Draw(image)
    
    # Ensure you have impact.ttf in the same folder, or change to "arial.ttf"
    try:
        font = ImageFont.truetype("impact.ttf", 45)
    except:
        font = ImageFont.load_default()
        
    w, h = image.size
    
    # Helper to draw text with outline
    def draw_text_with_outline(text, pos):
        x, y = pos
        # Draw outline (Black)
        for adj in range(-2, 3):
            draw.text((x+adj, y), text, font=font, fill="black", anchor="mm")
            draw.text((x, y+adj), text, font=font, fill="black", anchor="mm")
        # Draw main text (White)
        draw.text((x, y), text, font=font, fill="white", anchor="mm")

    if top_text:
        draw_text_with_outline(top_text.upper(), (w/2, 50))
    if bottom_text:
        draw_text_with_outline(bottom_text.upper(), (w/2, h-50))
    
    return image