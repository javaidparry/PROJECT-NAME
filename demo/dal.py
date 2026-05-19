import torch
from diffusers import StableDiffusionPipeline

# Load pre-trained model
model_id = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16
)

pipe = pipe.to("cuda")  # use GPU if available

# Text prompt
prompt = "A futuristic city at sunset, ultra realistic, cinematic lighting"

# Generate image
image = pipe(prompt).images[0]

# Save image
image.show()
image.save("stable_diffusion_output.png")

print("Image generated successfully!")