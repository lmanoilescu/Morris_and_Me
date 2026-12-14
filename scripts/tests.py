from PIL import Image
import torch
import time

from transformers import LightOnOcrForConditionalGeneration, LightOnOcrProcessor

device = "cuda"
dtype = torch.float16

print("Loading model...", flush=True)

model = LightOnOcrForConditionalGeneration.from_pretrained(
    "lightonai/LightOnOCR-2-1B",
    torch_dtype=dtype
).to(device)

print("Model loaded!", flush=True)

processor = LightOnOcrProcessor.from_pretrained(
    "lightonai/LightOnOCR-2-1B"
)

img_path = "morris_images/MORRIS_1925_1/MORRIS_1925_1_2.jpg"

print("Loading image...", flush=True)

img = Image.open(img_path).convert("RGB")

print("Image dimensions:", img.size, flush=True)

conv = [{
    "role": "user",
    "content": [{"type": "image", "image": img}]
}]

print("Preprocessing...", flush=True)

inputs = processor.apply_chat_template(
    conv,
    add_generation_prompt=True,
    tokenize=True,
    return_dict=True,
    return_tensors="pt"
)

print("Preprocessing complete.", flush=True)

inputs = {
    k: v.to(device=device, dtype=dtype) if v.is_floating_point()
    else v.to(device)
    for k, v in inputs.items()
}

print("Starting generation...", flush=True)

start = time.time()

with torch.inference_mode():
    output_ids = model.generate(
        **inputs,
        max_new_tokens=512,
        do_sample=False
    )

torch.cuda.synchronize()

print(f"Generation finished in {time.time()-start:.2f}s")

print(processor.decode(
    output_ids[0, inputs["input_ids"].shape[1]:],
    skip_special_tokens=True
))