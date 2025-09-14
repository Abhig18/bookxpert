# BookXpert Assignment

## Index
- [Task 1: Username Matching Tool](#task-1-username-matching-tool)
  - [Components](#components)
  - [Functionalities](#functionalities)
  - [Usage](#usage)
- [Task 2: Local LLM Integration & Chatbot](#task-2-local-llm-integration--chatbot)
  - [Setup Instructions](#setup-instructions)
  - [How to Run the Project](#how-to-run-the-project)
  - [Sample Input & Expected Output](#sample-input--expected-output)
  - [Notes](#notes)

---

# Task 1: Username Matching Tool

This project provides a command-line tool for matching user-inputted names against a dataset of names using two different approaches: fuzzy string matching (RapidFuzz) and semantic similarity (Sentence Transformers).

## Components

### 1. RapidFuzzMatcher
Uses the [RapidFuzz](https://github.com/maxbachmann/RapidFuzz) library to perform fuzzy string matching. It compares the user input to each name in the dataset and returns the closest matches based on string similarity.

**Key Method:**
- `get_matches(user_input, dataset, limit=10)`: Returns the top `limit` matches from the dataset, each with a similarity score.

### 2. SentenceTransformerMatcher
Uses the [Sentence Transformers](https://www.sbert.net/) library to compute semantic similarity between the user input and dataset names. It encodes both the input and dataset into vector embeddings and computes cosine similarity.

**Key Methods:**
- `__init__()`: Loads the pre-trained `all-MiniLM-L6-v2` model.
- `get_matches(user_input, dataset, limit=10)`: Returns the top `limit` semantically similar names from the dataset, each with a similarity score.

### 3. main() Function
The entry point for the script. It:
- Loads the dataset of names from the `dataset.txt` file.
- Prompts the user to enter a username.
- Asks the user to choose between RapidFuzz or Sentence Transformer approach.
- Displays the best match and the top 10 matches with their scores.

## Functionalities

- **Fuzzy Matching:** Uses character-based similarity scoring to identify names in the dataset that most closely resemble the user input, even if there are spelling mistakes, typos, or minor variations in the text.
- **Similarity Matching:** Leverages sentence embeddings and cosine similarity to find names that are contextually or semantically related to the user input, capturing deeper relationships beyond surface-level spelling.
- **User Interaction:** Command-line interface for input and output.

## Usage

### Prerequisites

- Install the required packages (see `task_1/requirements.txt`):
```bash
pip install -r task_1/requirements.txt
```
- Ensure your names dataset is present in a file named `dataset.txt` in the `task_1` directory. Each name should be on a separate line.

### Running the Script

From the `task_1` directory, run:

```bash
python main.py
```

### Example Interaction

```
Enter a username: Geeta
Choose an approach:
1. RapidFuzz (Fuzzy Matching)
2. Sentence Transformer (Similarity Matching)
Enter your choice (1 or 2): 1
Best match for 'Geeta': Geetha with score 91.0
Top 10 matches:
 - Geetha: 91.00
 - Geeta: 90.00
 - Gita: 86.00
 ...
```

---

# Task 2: Local LLM Integration & Chatbot

## Setup Instructions

1. **Clone the repository and navigate to the project root:**
   ```sh
   git clone <your-repo-url>
   cd bookxpert
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```sh
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # Or
   source .venv/bin/activate  # On Linux/Mac
   ```

3. **Install dependencies:**
   ```sh
   pip install -r task_2/requirements.txt
   ```
   - For GPU support, install the correct PyTorch version for your CUDA version from https://pytorch.org/get-started/locally/

4. **Set up Hugging Face access (if required):**
   - In the `task_2` directory, create a `.env` file and add your Hugging Face token:
     ```
     HF_TOKEN=your_huggingface_token
     ```
   - Or run:
     ```sh
     hf auth login
     ```

5. **Fine-tune the model (optional, if not using provided checkpoints):**
   - Open and run `task_2/model_finetuning.ipynb` to train and save your model.

## How to Run the Project

1. **Start the FastAPI backend:**
   - From the project root (`bookxpert`), run:
     ```sh
     uvicorn task_2.api:app --reload
     ```
   - The API will be available at `http://127.0.0.1:8000/generate-recipe`

2. **Start the Streamlit UI:**
   - In a new terminal, from the project root, run:
     ```sh
     streamlit run task_2/streamlit_app.py
     ```
   - Open the provided local URL in your browser.

## Sample Input & Expected Output

- **Sample Input (UI or API):**
  ```json
  {
    "ingredients": "egg, onion, tomato, salt, pepper"
  }
  ```

- **Sample Output:**
  ```json
  {
    "recipe": "Scrambled eggs with onion and tomato: Beat eggs, chop onion and tomato. Sauté onion and tomato in a pan, add eggs, salt, and pepper. Cook until set. Serve hot."
  }
  ```

- **UI Example:**
  - Enter: `egg, onion, tomato, salt, pepper`
  - Click "Get Recipe"
  - The chatbot will display a generated recipe based on the ingredients.

## Notes
- Make sure your model directory (e.g., `task_2/t5-finetuned-recipes/checkpoint-1875`) exists and is referenced correctly in `api.py`.
- For best results, use a GPU and a supported version of PyTorch.
- If you encounter errors, check the logs in your terminal for troubleshooting.
