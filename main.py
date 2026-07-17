import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI

template = """"
Below is a product review that may be poorly written.
Your goal is to:
- Properly format the review
- Convert the input text to a specified style
- Adapt the input text to a specified target audience

Here are some examples of different Styles:
- Enthusiastic: Absolutely loved this product! It exceeded all my expectations and I can't imagine life without it.
- Critical: While the product has some merits, there are notable flaws that potential buyers should be aware of.

Here are some examples of different Target Audiences:
- Tech-savvy: Seamless API integration, low latency, and robust documentation make this a solid choice for developers.
- Casual shoppers: Super easy to set up and use — great for everyday people who just want something that works.

Below is the style and target audience to convert to, and the review to convert.
Style: {style}
Audience: {audience}
Review: {review}

Your response:
"""

prompt = PromptTemplate(
    input_variables=["style", "audience", "review"],
    template=template
)

def load_LLM():
    """Logic for loading the chain you want to use should go here."""
    llm = OpenAI(temperature=0.5)
    return llm

llm = load_LLM()

st.set_page_config(page_title="Review Rewriter", page_icon=":star:")
st.header("Product Review Rewriter")

col1, col2 = st.columns(2)

with col1:
    st.markdown("Our app transforms your rough product reviews into polished, impactful feedback in seconds. Simply type your thoughts naturally, and the AI will refine the style and tailor the language to your target audience — without changing your original opinion. Whether you're writing for a tech forum, a general marketplace, or a niche community, every review you post will resonate with its readers.")

with col2:
    st.image(image="images.jpg", width=300)

st.markdown("## Enter Your Review To Convert")

col1, col2 = st.columns(2)

with col1:
    option_style = st.selectbox(
        "Which style would you like to use?",
        ("Enthusiastic", "Critical"))

with col2:
    option_audience = st.selectbox(
        "Which target audience would you like to write for?",
        ("Tech-savvy", "Casual shoppers"))

def get_text():
    input_text = st.text_area(label="", placeholder="Your Review", key="review_input")
    return input_text

review_input = get_text()

st.markdown("### Your Converted Review")

if review_input:
    prompt_with_review = prompt.format(style=option_style, audience=option_audience, review=review_input)

    formatted_review = llm(prompt_with_review)

    st.write(formatted_review)