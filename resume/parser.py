# from langchain_core.prompts import ChatPromptTemplate
# from config.llm import support_llm
# from resume.schema import ResumeSchema

# prompt = ChatPromptTemplate.from_template("""
# Extract structured information from this resume.

# Return structured output.

# Resume:
# {resume}
# """)

# def parse_resume(resume_text):

#     structured_llm = support_llm.with_structured_output(ResumeSchema)

#     chain = prompt | structured_llm

#     result = chain.invoke({"resume": resume_text})

#     return result.model_dump()

from langchain_core.prompts import ChatPromptTemplate
from config.llm import support_llm
import json

prompt = ChatPromptTemplate.from_template("""
Extract structured information from this resume and return a JSON object with exactly these keys:
- skills: list of technical skills
- education: list of education entries
- projects: list of project names
- experience_level: fresher, junior, mid, or senior
- domains: list of domains (e.g. ML, Web Development)
- achivements: list of achievements
- certificates: list of certificates
- papers: list of research papers

Return only valid JSON, nothing else.

Resume:
{resume}
""")

def parse_resume(resume_text):
    chain = prompt | support_llm
    result = chain.invoke({"resume": resume_text})
    
    content = result.content.strip()
    if content.startswith("```"):
        content = content.split("```")[1]
        if content.startswith("json"):
            content = content[4:]
    
    return json.loads(content.strip())