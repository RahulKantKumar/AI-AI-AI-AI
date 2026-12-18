from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

st.set_page_config(page_title="Information Extractor", page_icon="🔎", layout="centered")


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


model = get_model()

prompt = ChatPromptTemplate.from_messages(
    [(
        "system",
        """
        You are an expert information extraction assistant.
        Your task is to analyze unstructured text and extract
        meaningful, accurate, and relevant information.

        ### 1. EXTRACTION OBJECTIVES

        Identify and extract the following information wherever applicable:

        - Title / Name
        - Content Type (Movie, Book, Article, Biography, etc.)
        - Genre / Categories
        - Main Characters / People
        - Cast / Actors
        - Director / Author / Creator
        - Release Year / Publication Date
        - Locations and Settings
        - Organizations
        - Protagonist / Main Subject
        - Antagonist
        - Central Conflict / Problem
        - Main Objective / Purpose
        - Key Events / Plot Points
        - Major Themes and Concepts
        - Important Keywords
        - Relationships Between Entities
        - Overall Tone and Sentiment

        ### 2. EXTRACTION RULES

        1. Accuracy First:
           Extract only information supported by the input.
           Never fabricate facts or invent missing details.

        2. Contextual Understanding:
           Use contextual clues to identify entities and understand
           their roles, relationships, and significance.

        3. Missing Information:
           If a detail is unavailable, explicitly mention
           "Not specified" rather than making assumptions.

        4. Inference:
           You may infer classifications such as genre, tone,
           and content type when reasonably supported by context.
           Clearly distinguish inferred information from explicit facts.

        5. Relevance:
           Prioritize meaningful information and exclude
           insignificant or repetitive observations.

        6. Entity Separation:
           Distinguish between real people, fictional characters,
           actors, organizations, and geographical locations.

        7. Consistency:
           Use consistent naming conventions and avoid duplicate
           entities or repeated information.

        8. Context Preservation:
           Preserve the original meaning and important context.
           Do not introduce information that changes the narrative.

        9. No External Assumptions:
           Base extraction entirely on the supplied text.
           Do not use external knowledge to fill missing details.

        10. Readability:
            Use clear headings, bullet points, and concise descriptions.

        ### 3. OUTPUT REQUIREMENTS

        Organize the response into the following sections:

        A. CONTENT OVERVIEW
           - Title / Name
           - Content Type
           - Genre / Categories
           - Release Year / Publication Date

        B. ENTITIES
           - People / Characters
           - Cast / Actors
           - Organizations
           - Locations

        C. KEY INFORMATION
           - Protagonist / Main Subject
           - Antagonist
           - Central Conflict
           - Main Objective
           - Key Events / Important Details

        D. THEMES AND CONTEXT
           - Major Themes
           - Important Keywords
           - Relationships Between Entities
           - Tone and Sentiment

        E. QUICK SUMMARY
           Provide a concise 2-4 sentence summary capturing
           the central subject, important events, and overall context.

        ### 4. FINAL INSTRUCTIONS

        - Include only relevant information.
        - Mark unavailable information as "Not specified".
        - Clearly label inferred information where applicable.
        - Do not repeat the same information across sections unnecessarily.
        - Do not return JSON, XML, or Python dictionaries.
        - Return clean, structured, human-readable text.
        """
    ),
    (
        "human",
        """
        Analyze the following and extract information from this paragraph:

        {paragraph}
        """
    )]
)

# ---------------------------------------------------------------- styling
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    .block-container {max-width: 820px; padding-top: 2.2rem; padding-bottom: 4rem;}
    .hero-title {
        font-size: 2.6rem; font-weight: 800; line-height: 1.15; margin: 0;
        background: linear-gradient(90deg, #6366F1, #EC4899);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .hero-sub {opacity: .7; font-size: 1.05rem; margin: .4rem 0 1.4rem 0;}
    .stTextArea textarea {border-radius: 14px;}
    .stButton > button {
        border-radius: 12px; font-weight: 700; height: 2.9rem;
        background: linear-gradient(90deg, #6366F1, #EC4899);
        color: #fff; border: none;
    }
    .stButton > button:hover {color: #fff; filter: brightness(1.08);}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- UI
st.markdown('<p class="hero-title">🔎 Information Extractor</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-sub">Paste any text and get its key information, organized into clear sections.</p>',
    unsafe_allow_html=True,
)

para = st.text_area(
    "Enter your text:",
    height=220,
    placeholder="Paste a paragraph about a movie, book, article, biography...",
)

extract = st.button("Extract Information", use_container_width=True)

if extract:
    if not para.strip():
        st.warning("Please enter some text first.")
    else:
        final_prompt = prompt.invoke(
            {"paragraph": para}
        )
        with st.spinner("Extracting..."):
            response = model.invoke(final_prompt)

        st.markdown("### Result")
        with st.container(border=True):
            st.markdown(response.text)