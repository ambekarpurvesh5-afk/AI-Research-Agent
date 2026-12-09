import json
from pydantic import BaseModel, Field, field_validator

from agent.llm import ask_llm

class rearchplan(BaseModel):
    topic: str = Field(
        min_length=3,
        description="The original research topic"
    )
    sub_questions: list[str]= Field(
        min_length=3,
        max_length=5,
        description="Three to five research questions"
    )
    research_strategy: str = Field(
        min_length=10,
        description="A short explanation of the research appraoch"
    )
    @field_validator("sub_questions")
    @classmethod 
    def validate_questions(cls, questions):
        cleaned = [q.strip() for q in questions]
        if any (not q for q in questions):
            raise ValueError("Sub-questions cannot be empty")
        if len(set(q.lower() for q in questions)) != len(cleaned):
            raise ValueError("Dublicate questions are not allowed")
        return cleaned

def generate_plan(topic):
    if not topic or len(topic.strip())<3:
        raise ValueError("Please provide valid research topic")
    prompt = f"""
You are an expert research planner.

Create a detailed research plan for this topic:

{topic}

Return ONLY valid JSON.
Do not include markdown or explanations outside the JSON.

The JSON must contain exactly these fields:

{{
    "topic": "The research topic",
    "sub_questions": [
        "First research question",
        "Second research question",
        "Third research question"
    ],
    "research_strategy": "Explain how to research this topic, including sources to use, evidence to collect, and how to compare findings."
}}

Important requirements:
1. Generate between 3 and 5 sub_questions.
2. Always include research_strategy.
3. Do not omit any required field.
4. Ensure the JSON is valid.
"""
    response = ask_llm(prompt)
    try:
        decoder = json.JSONDecoder()
        start = response.find("{")
        if start == -1:
            raise ValueError("No JSON object found in response")
        plane_date, _ = decoder.raw_decode(response[start:])
    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError(f"LLM return invalid JSON: {error}")from error

    try: 
        validate_plan = rearchplan.model_validate(plane_date)
        return validate_plan
    except Exception as error:
        raise ValueError(f"research validation failed: {error}")from error    
    