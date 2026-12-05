import json
from pydantic import BaseModel, Field, field_validator

from agent.llm import ask_llm

class rearchplan(BaseModel):
    topic: str = Field(
        min_length=3,
        description="The original resarch topic"
    )
    sub_questions: list[str]= Field(
        min_length=3,
        max_length=5,
        description="Three to five resarch questions"
    )
    sub_strategy: str = Field(
        min_length=10,
        description="A short explanation of the resarch appraoch"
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
        raise ValueError("Please provide valid resarch topic")
    prompt = f"""
 You are an expert resarch planner.
 Your task is to break user's research topic into the 3 to 5 specific, independent resarch questions.
 Resarch topic: {topic}
 Requirements:
 1. Cover the most important aspect of the topic.
 2. Avoid dublicate questions.
 3. Make every questions clear and resarchable.
 4. Questions should help to produce a comprehensive workflow.
 5. Return only valid JSON.
 6. Do not markdown code fences.

 Use exactly this JSON structure:
 {{
    "topic":"Original resarch topic",
    "sub_questions":[
        "Resarch question 1",
        "Resarch question 2",
        "Resarch question 3"
    ],
    "sub_strategy":"Brief resaarch approach"
 }}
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
        raise ValueError(f"Resarch validation failed: {error}")from error    
    