import torch
from transformers import (
    BlipProcessor,
    BlipForConditionalGeneration,
    AutoTokenizer,
    AutoModelForCausalLM
)
from PIL import Image
device = "cuda" if torch.cuda.is_available() else "cpu"
caption_processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-large"
)
caption_model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-large"
).to(device)
model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=torch.float32,
    device_map="cpu"
)

def generate_captions(image_paths):
    captions = []

    for path in image_paths:
        with Image.open(path) as img:
            image = img.convert("RGB")
        # Generate multiple captions with different prompts for richer description
        details = []
        for prompt_text in ["a photo of", "the image shows", "in this image"]:
            prompted = caption_processor(image, text=prompt_text, return_tensors="pt").to(device)
            out = caption_model.generate(**prompted, max_new_tokens=60)
            details.append(caption_processor.decode(out[0], skip_special_tokens=True))
        caption = ". ".join(set(details))
        captions.append(caption)

    return captions

def generate_story(image_paths, genre):

    captions = generate_captions(image_paths)

    image_description = ' '.join(captions)
    prompt = (
        f"The following is an exact description of an image: {image_description}\n"
        f"Write a detailed {genre} story strictly about the subjects and scene described above. "
        f"Every character, animal, and setting in the story must come directly from the image description. "
        f"Do not introduce anything not mentioned in the description."
    )
    formatted_prompt = f"<|system|>\nYou are a creative storyteller. You ONLY write stories based strictly on the image description given. Never invent new characters or scenes.</s>\n<|user|>\n{prompt}</s>\n<|assistant|>"

    inputs = tokenizer(formatted_prompt, return_tensors="pt", truncation=True, max_length=512).to(device)

    outputs = model.generate(
        **inputs,
        max_new_tokens=400,
        temperature=0.85,
        top_p=0.92,
        top_k=50,
        do_sample=True,
        repetition_penalty=1.3,
        no_repeat_ngram_size=3,
        pad_token_id=tokenizer.eos_token_id
    )

    full_output = tokenizer.decode(outputs[0], skip_special_tokens=True)
    story = full_output.split("<|assistant|>")[-1].strip()
    return story
