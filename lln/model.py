import os
import streamlit as st


from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ---------------------------------
# Load Hugging Face token safely
# ---------------------------------

if "HUGGINGFACEHUB_API_TOKEN" in st.secrets:
    # Running on Streamlit Cloud
    os.environ["HUGGINGFACEHUB_API_TOKEN"] = st.secrets["HUGGINGFACEHUB_API_TOKEN"]
else:
    # Running locally (PyCharm)
    try:
        import secret_key
        os.environ["HUGGINGFACEHUB_API_TOKEN"] = secret_key.HF_TOKEN
    except ImportError:
        raise RuntimeError(
            "Hugging Face token not found.\n"
            "• For local run: create secret_key.py\n"
            "• For Streamlit Cloud: add token in Secrets"
        )


@st.cache_resource
def load_model():
    llm = HuggingFaceEndpoint(
        repo_id="HuggingFaceH4/zephyr-7b-beta",
        task="text-generation",
        max_new_tokens=200,
        temperature=0.2,
    )
    return ChatHuggingFace(llm=llm)

chat_model = load_model()
parser = StrOutputParser()

# chains
name_prompt = ChatPromptTemplate.from_template(
    "Give ONE short restaurant name for {cuisine}. Output only the name."
)
name_chain = name_prompt | chat_model | parser

menu_prompt = ChatPromptTemplate.from_template(
    """
    Create a {diet} {cuisine} restaurant menu.

    Rules:
    - List EXACTLY 15 dishes
    - Dish names only
    - No descriptions
    - No explanations
    - Follow the diet strictly

    Diet rules:
    - Vegetarian: no meat, no fish, no egg
    - Vegan: no animal products at all
    - Non-Vegetarian: meat and fish allowed

    Output as a numbered list.
    """
)
menu_chain = menu_prompt | chat_model | parser
