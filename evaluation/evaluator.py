# from langchain_core.prompts import ChatPromptTemplate
# from config.llm import evaluator_llm


# eval_prompt = ChatPromptTemplate.from_template("""
# Evaluate this interview answer.

# Answer:
# {answer}

# Return:

# strengths
# weaknesses
# depth
# clarity
# confidence
# """)

# def evaluate_answer(answer):

#     chain = eval_prompt | evaluator_llm

#     return chain.invoke({"answer": answer}).content


from langchain_core.prompts import ChatPromptTemplate
from config.llm import evaluator_llm
from pydantic import BaseModel
from typing import List
class TurnAnalysis(BaseModel):
    summary: str
    topics_covered: List[str]
    communication: float
    domain_knowledge: float  # renamed from technical_depth
    clarity: float
    confidence: float
    strengths: List[str]
    weaknesses: List[str]

# class EvaluationSchema(BaseModel):
#     communication: float  # 0-10
#     technical_depth: float  # 0-10
#     clarity: float  # 0-10
#     confidence: float  # 0-10
#     strengths: List[str]
#     weaknesses: List[str]

eval_prompt = ChatPromptTemplate.from_template("""
Evaluate this interview answer honestly and return structured scores.

Answer:
{answer}
""")

def evaluate_answer(answer):
    structured_llm = evaluator_llm.with_structured_output(EvaluationSchema)
    chain = eval_prompt | structured_llm
    result = chain.invoke({"answer": answer})
    return result.model_dump()