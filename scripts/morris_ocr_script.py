import glob
import os
import gc
import torch
from PIL import Image
from transformers import LightOnOcrForConditionalGeneration, LightOnOcrProcessor
device = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float32 if device == "mps" else torch.bfloat16
model = LightOnOcrForConditionalGeneration.from_pretrained("lightonai/LightOnOCR-2-1B", torch_dtype=dtype).to(device)
processor = LightOnOcrProcessor.from_pretrained("lightonai/LightOnOCR-2-1B") #bigger model crashes free collab

print(device)

#selecting/creating my output directory
output_dir = "morris_ocr"
#the colab has a makedirs line but because the folder already exists i don't think it's necessary here

#make the loop because we want this stuff to happen for all issues
for year in range(25,46):
    for month in range(1,13):
        #because in the previous step i turned the 01/02/etc into single digits with no 0, i only
        #need one loop this time
        path = f"morris_images/MORRIS_19{year}_{month}/*.jpg"
        images = glob.glob(path)
        images.sort(key=lambda x: int(os.path.basename(x).split('_')[-1].split('.')[0]))
        results = {}

        print(f"Processing issue {year}/{month}.")
        print(f"Found {len(images)} pages to process.")
        for img_path in images:
            print(f"Processing {img_path}...", end="", flush=True)
            try:
                #loading the image
                img = Image.open(img_path).convert("RGB")
                #prepare prompt/conversation
                conv = [{"role": "user", "content": [{"type": "image", "image": img}]}]
                #preprocess image and generate inputs
                inputs = processor.apply_chat_template(
                    conv,
                    add_generation_prompt=True,
                    tokenize=True,
                    return_dict=True,
                    return_tensors="pt"
                )
                #move inputs to target device
                inputs = {k: v.to(device=device, dtype=dtype) if v.is_floating_point() else v.to(device) for k, v in inputs.items()}
                print("In progress.")
                #generate transcription
                with torch.inference_mode():
                    output_ids = model.generate(
                        **inputs,
                        max_new_tokens=512,
                        do_sample=False
                    )

                torch.cuda.synchronize()

                generated_ids = output_ids[0, inputs["input_ids"].shape[1]:]
                transcription = processor.decode(generated_ids, skip_special_tokens=True)

                #saving
                results[img_path] = transcription
                print("Done and saved.")

                #clean up to save memory
                del inputs, output_ids, generated_ids, img, conv
            except Exception as e:
                print(f"Failed: {e}")
                results[img_path] = f"Error: {e}"
            
            #trigger garbage collection and clear cache
            gc.collect()
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        print("\nAll pages processed successfully, saving issue now.")
        output_path = f"morris_ocr/MORRIS_TRANSCRIPTION_19{year}_{month}.md"
        with open(output_path, "w", encoding="utf-8") as f:
            for transcription in results.values():
                f.write(transcription)
                f.write("\n---\n")
        print("Items saved to morris_ocr folder.")