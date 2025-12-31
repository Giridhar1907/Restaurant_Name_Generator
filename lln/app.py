import streamlit as st

from model import name_chain, menu_chain
from cleaners import clean_restaurant_name, clean_menu
from styles import load_styles

st.set_page_config(page_title="Restaurant Menu Generator", page_icon="🍽️")
load_styles()


# HEADER
st.markdown("""
<div class="header">
    <h1>Restaurant Menu Generator</h1>
    <p>Create a restaurant name and a curated 15-item menu instantly</p>
</div>
""", unsafe_allow_html=True)

# INPUTS
col1, col2 = st.columns([4, 1])

with col1:
    cuisine = st.selectbox(
        "Choose a cuisine",
        [
            "Indian", "Italian", "Chinese", "Mexican", "Thai", "Japanese",
            "Korean", "Mediterranean", "Middle Eastern", "American",
            "French", "Spanish", "Vietnamese", "Greek", "Lebanese"
        ]
    )

    diet = st.radio(
        "Diet preference",
        ["Any", "Vegetarian", "Vegan", "Non-Vegetarian"],
        horizontal=True
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    generate = st.button("Generate Menu")

# OUTPUT
if generate:
    with st.spinner("Crafting something delicious..."):
        raw_name = name_chain.invoke({"cuisine": cuisine})
        restaurant_name = clean_restaurant_name(raw_name)

        diet_value = diet if diet != "Any" else "regular"

        raw_menu = menu_chain.invoke({
            "cuisine": cuisine,
            "diet": diet_value
        })
        dishes = clean_menu(raw_menu)

    st.markdown(f'<div class="restaurant">{restaurant_name}</div>', unsafe_allow_html=True)
    st.markdown('<div class="menu-label">Menu</div>', unsafe_allow_html=True)

    for i, dish in enumerate(dishes, start=1):
        st.markdown(f'<div class="menu-item">{i}. {dish}</div>', unsafe_allow_html=True)

# END CONTAINER
st.markdown('</div>', unsafe_allow_html=True)
