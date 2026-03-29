from fastapi import FastAPI, UploadFile, Form
from clip_service import classify_image

app = FastAPI()

@app.post("/analyze")
async def analyze_image(
    image: UploadFile,
    image_type: str = Form(...)
):
    try:
        result = classify_image(image, image_type)
        return result
    except Exception as e:
        return {
            "error": "internal_error",
            "message": str(e)
        }
