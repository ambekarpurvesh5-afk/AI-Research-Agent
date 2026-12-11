from unittest.mock import patch
from agent.reviewer import research_review

fake_response = """
{
"overall_assessment": "The research covers the main technical differences between REST and GraphQL.",
"is_sufficient": true,
"strengths":[
"Good comparison of architecture",
"Performance differences discussed"
],
"gaps": [],
"contradictions": [],
"sources_concers": [],
"follow_up_questions": []
}
"""

sample_results = [
    {
        "question": "How does REST compare with GraphQL?",
        "result": "REST uses multiple endpoints, while GraphQL uses a single endpoint."
    }
]
sample_notes = [
    {
        "source": "https://example.com/api-comparison",
        "note": "GraphQL avoids over-fetching compared to REST."
    }
]

with patch("agent.reviewer.ask_llm", return_value=fake_response):
    review = research_review(
        topic="REST API vs GraphQL",
        results=sample_results,
        notes=sample_notes
    )

print("\nREVIEW TEST SUCCESSFUL")
print("-----------------------")
print("Assessment:", review.overall_assessment)
print("Sufficient:",review.is_sufficient)
print("Strengths: ",review.strength)
print("Gaps: ",review.gaps)