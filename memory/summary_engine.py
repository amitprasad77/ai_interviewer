# # from langchain_core.prompts import ChatPromptTemplate
# # from config.llm import support_llm


# # summary_prompt = ChatPromptTemplate.from_template("""
# # You are summarizing an ongoing interview.

# # Previous Summary:
# # {summary}

# # New Interaction:
# # Q: {question}
# # A: {answer}

# # Update the summary.

# # Focus on:
# # - Technical topics discussed
# # - Strength signals
# # - Weakness signals
# # - Important context

# # Keep it short but informative.
# # """)


# # def update_summary(previous_summary, question, answer):

# #     chain = summary_prompt | support_llm

# #     response = chain.invoke({
# #         "summary": previous_summary,
# #         "question": question,
# #         "answer": answer
# #     })

# #     return response.content

# from langchain_core.prompts import ChatPromptTemplate
# from config.llm import support_llm
# from pydantic import BaseModel
# from typing import List



# turn_prompt = ChatPromptTemplate.from_template("""
# You are analyzing an interview turn.

# Previous Summary:
# {summary}

# Question: {question}
# Answer: {answer}

# Return:
# - An updated summary of the interview so far (short, focused on technical topics, strengths, weaknesses)
# - Evaluation scores (0-10) for communication, technical_depth, clarity, confidence
# - Key strengths and weaknesses from this answer
# """)
# def update_summary_and_evaluate(previous_summary, question, answer, role=""):
#     structured_llm = support_llm.with_structured_output(TurnAnalysis)
#     chain = turn_prompt | structured_llm
#     result = chain.invoke({
#         "summary": previous_summary,
#         "question": question,
#         "answer": answer,
#         "role": role
#     })
#     return result.model_dump()
# class TurnAnalysis(BaseModel):
#     summary: str
#     topics_covered: List[str]
#     communication: float
#     domain_knowledge: float  
#     confidence: float
#     strengths: List[str]
#     weaknesses: List[str]
from langchain_core.prompts import ChatPromptTemplate
from config.llm import support_llm
import json

turn_prompt = ChatPromptTemplate.from_template("""
You are analyzing an interview turn for a {role} position.

Previous Summary:
{summary}

Question: {question}
Answer: {answer}

Return a JSON object with exactly these keys:
- summary: updated summary of the interview so far (short, focused on topics, strengths, weaknesses)
- topics_covered: list of topics discussed so far including previous ones
- communication: number between 0 and 10 (must be a number, not a string)
- domain_knowledge: number between 0 and 10 (must be a number, not a string)
- clarity: number between 0 and 10 (must be a number, not a string)
- confidence: number between 0 and 10 (must be a number, not a string)
- strengths: list of strengths from this answer
- weaknesses: list of weaknesses from this answer

IMPORTANT: All scores must be numbers like 7 or 7.5, NOT strings like "7".

Return only valid JSON, nothing else.
""")

def update_summary_and_evaluate(previous_summary, question, answer, role=""):
    chain = turn_prompt | support_llm
    result = chain.invoke({
        "summary": previous_summary,
        "question": question,
        "answer": answer,
        "role": role
    })

    content = result.content.strip()
    if content.startswith("```"):
        content = content.split("```")[1]
        if content.startswith("json"):
            content = content[4:]

    data = json.loads(content.strip())

    # Force all scores to float just in case
    for key in ["communication", "domain_knowledge", "clarity", "confidence"]:
        data[key] = float(data.get(key, 5))

    return data