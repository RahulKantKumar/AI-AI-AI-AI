
# This is for Structured Prompt

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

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

para = input("Enter your text: ")

final_prompt = prompt.invoke(
    {"paragraph": para}
)

response = model.invoke(final_prompt)
print(response.text)