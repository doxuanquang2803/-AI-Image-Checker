import torch
import clip
from PIL import Image

# =====================
# Load CLIP
# =====================
device = "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

# Prompt cho CLIP (càng tự nhiên càng tốt)
labels = [
    "a photo of food",
    "a photo of fashion clothing",
    "a photo of electronic devices",
    "a photo of furniture",
    "a photo of cosmetic products",
    "a photo of books",
    "a photo of toys",
    "a photo of shoes",
    "a photo of bags",
    "a photo of watches"
]

# Label hiển thị + so sánh với user chọn
display_labels = [
    "food",
    "fashion",
    "electronics",
    "furniture",
    "cosmetics",
    "book",
    "toy",
    "shoe",
    "bag",
    "watch"
]

text_tokens = clip.tokenize(labels).to(device)

# =====================
# Main classify function
# =====================
def classify_image(image_file, image_type: str):
    image = Image.open(image_file.file).convert("RGB")
    image_input = preprocess(image).unsqueeze(0).to(device)

    with torch.no_grad():
        image_features = model.encode_image(image_input)
        text_features = model.encode_text(text_tokens)

        # cosine similarity + softmax
        similarity = (image_features @ text_features.T).softmax(dim=-1)[0]

    scores = similarity.cpu().numpy().tolist()
    best_index = scores.index(max(scores))

    predicted_label = display_labels[best_index]

    # ✅ FIX QUAN TRỌNG: so match TAI SERVER
    matched = predicted_label.lower() == image_type.lower()

    return {
        "success": True,
        "image_type": image_type,
        "predicted_label": predicted_label,
        "confidence": float(scores[best_index]),
        "matched": matched,
        "all_results": [
            {
                "label": display_labels[i],
                "score": float(scores[i])
            }
            for i in range(len(display_labels))
        ]
    }
