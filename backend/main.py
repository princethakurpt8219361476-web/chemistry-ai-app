from fastapi import FastAPI, UploadFile, File
import pytesseract
from PIL import Image
import io
import openai

app = FastAPI()

openai.api_key = "YOUR_API_KEY"

@app.get("/")
def home():
    return {"message": "Chemistry AI Backend Running"}

@app.post("/solve/")
async def solve(file: UploadFile = File(...)):
    
    contents = await file.read()
    image = Image.open(io.BytesIO(contents))

    # OCR (image → text)
    text = pytesseract.image_to_string(image)

    # AI solve
    prompt = f"""
    Solve this chemistry question: {text}
    Give step-by-step explanation.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    result = response['choices'][0]['message']['content']

    return {
        "detected_text": text,
        "answer": result
    }
