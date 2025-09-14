import os
import logging
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import torch

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use absolute path for model directory
MODEL_PATH = os.path.abspath("task_2/t5-finetuned-recipes/checkpoint-1875")
logger.info(f"Loading model from {MODEL_PATH}")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
logger.info(f"Using device: {device}")

model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH, local_files_only=True).to(device)
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True)

app = FastAPI()

class RecipeRequest(BaseModel):
    ingredients: str

@app.post("/generate-recipe")
def generate_recipe(request: RecipeRequest):
    logger.info(f"Received ingredients: {request.ingredients}")
    input_text = f"Suggest recipe with the ingredients: {request.ingredients}"
    inputs = tokenizer(input_text, return_tensors="pt").to(device)
    output = model.generate(**inputs, max_length=256)
    recipe = tokenizer.decode(output[0], skip_special_tokens=True)
    logger.info(f"Generated recipe: {recipe}")
    return {"recipe": recipe}