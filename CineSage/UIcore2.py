from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Optional, List
from langchain_core.output_parsers import PydanticOutputParser

from langchain_google_genai import ChatGoogleGenerativeAI

st.set_page_config(page_title="Movie Extractor", page_icon="🎬", layout="centered")


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


model = get_model()


class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages(
    [('system', """
        Extract movie information from the paragraph
            {format_instructions}
        """),
     ('human', '{paragraph}')
     ]
)

# ---------------------------------------------------------------- styling
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    .block-container {max-width: 820px; padding-top: 2.2rem; padding-bottom: 4rem;}
    .hero-title {
        font-size: 2.6rem; font-weight: 800; line-height: 1.15; margin: 0;
        background: linear-gradient(90deg, #F59E0B, #EF4444);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .hero-sub {opacity: .7; font-size: 1.05rem; margin: .4rem 0 1.4rem 0;}
    .stTextArea textarea {border-radius: 14px;}
    .stButton > button {
        border-radius: 12px; font-weight: 700; height: 2.9rem;
        background: linear-gradient(90deg, #F59E0B, #EF4444);
        color: #fff; border: none;
    }
    .stButton > button:hover {color: #fff; filter: brightness(1.08);}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- UI
st.markdown('<p class="hero-title">🎬 Movie Extractor</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-sub">Paste a paragraph about a movie and get its details as structured output.</p>',
    unsafe_allow_html=True,
)

para = st.text_area(
    "Enter your text:",
    height=220,
    placeholder="Paste a paragraph describing a movie...",
)

extract = st.button("Extract Movie Info", use_container_width=True)

if extract:
    if not para.strip():
        st.warning("Please enter some text first.")
    else:
        final_prompt = prompt.invoke(
            {"paragraph": para,
             "format_instructions": parser.get_format_instructions()}
        )
        with st.spinner("Extracting..."):
            response = model.invoke(final_prompt)

        try:
            movie_data = parser.parse(response.text)
        except Exception:
            st.error("Could not parse the model's response into the movie format.")
            st.code(response.text)
        else:
            st.markdown("### Result")
            with st.container(border=True):
                st.subheader(movie_data.title)

                c1, c2, c3 = st.columns(3)
                c1.caption("Release Year")
                c1.markdown(
                    f"**{movie_data.release_year}**"
                    if movie_data.release_year is not None
                    else "**Not specified**"
                )
                c2.caption("Rating")
                c2.markdown(
                    f"**{movie_data.rating}**"
                    if movie_data.rating is not None
                    else "**Not specified**"
                )
                c3.caption("Director")
                c3.markdown(f"**{movie_data.director or 'Not specified'}**")

                st.caption("Genre")
                st.markdown(
                    " ".join(f"`{g}`" for g in movie_data.genre) or "Not specified"
                )

                st.caption("Cast")
                st.markdown(", ".join(movie_data.cast) or "Not specified")

                st.caption("Summary")
                st.write(movie_data.summary)