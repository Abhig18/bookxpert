import streamlit as st
import requests
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

st.title("Recipe Generator Chatbot")

st.write("Enter ingredients (comma-separated):")
ingredients = st.text_input("Ingredients", "egg, onion, tomato")

if st.button("Get Recipe"):
    logging.info(f"Button clicked. Ingredients entered: {ingredients}")
    if ingredients.strip():
        try:
            logging.info("Sending POST request to recipe API.")
            response = requests.post(
                "http://127.0.0.1:8000/generate-recipe",
                json={"ingredients": ingredients}
            )
            logging.info(f"Received response: {response.status_code}")
            if response.ok:
                recipe = response.json()["recipe"]
                logging.info("Recipe received successfully.")
                st.subheader("Suggested Recipe:")
                st.write(recipe)
            else:
                logging.error(f"API Error: {response.status_code} {response.text}")
                st.error(f"Error: {response.status_code} {response.text}")
        except Exception as e:
            logging.exception("Exception occurred while requesting recipe.")
            st.error(f"An error occurred: {e}")
    else:
        logging.warning("No ingredients entered.")
        st.warning("Please enter some ingredients.")
