# from langchain_core.prompts import ChatPromptTemplate
# from config.llm import support_llm
# from jd.schema import JDSchema

# prompt = ChatPromptTemplate.from_template("""
# Extract structured information from this job description.

# Return structured output.

# JD:
# {jd}
# """)

# def parse_jd(jd_text):

#     structured_llm = support_llm.with_structured_output(JDSchema)

#     chain = prompt | structured_llm

#     result = chain.invoke({"jd": jd_text})

#     return result.model_dump()

from langchain_core.prompts import ChatPromptTemplate
from config.llm import support_llm
from jd.schema import JDSchema
import json

prompt = ChatPromptTemplate.from_template("""
Extract structured information from this job description and return a JSON object with exactly these keys:
- required_skills: list of required skills
- preferred_skills: list of preferred skills  
- role_level: the seniority level (e.g. Junior, Senior)
- domain: the job domain/title (e.g. Python Developer)

Return only valid JSON, nothing else.

JD:
{jd}
""")

def parse_jd(jd_text):
    chain = prompt | support_llm
    result = chain.invoke({"jd": jd_text})
    
    content = result.content.strip()
    if content.startswith("```"):
        content = content.split("```")[1]
        if content.startswith("json"):
            content = content[4:]
    
    return json.loads(content.strip())