from pydantic import BaseModel, Field
from typing import List, Optional
from .llm import get_gemini_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser


class IntentSchema(BaseModel):
    origin: Optional[str] = Field(default="DEL", description="IATA origin code or city")
    destination: str = Field(description="Target city/region, e.g., Manali")
    days: int = Field(description="Number of trip days")
    start_date: Optional[str] = Field(default=None, description="ISO date for start, if specified")
    budget_inr: int = Field(description="Overall trip budget in INR")
    interests: List[str] = Field(default_factory=list, description="User interests like adventure, cafes, nature")
    travelers: int = Field(default=1, description="Number of travelers")
    seat_class: Optional[str] = Field(default="economy")
    notes: Optional[str] = None


def extract_intent(user_prompt: str) -> IntentSchema:
    """
    Extracts structured travel intent from a user's natural language prompt.
    """
    llm = get_gemini_llm()
    parser = PydanticOutputParser(pydantic_object=IntentSchema)

    # ✅ Only one variable: {prompt}
    prompt_template_string = """You are a concise travel intent extractor. 
Return ONLY valid JSON per the schema. 
If a field is missing, infer sensible defaults from an Indian travel context.

User prompt: {prompt}

Return JSON strictly following this schema:
{format_instructions}
"""

    prompt = ChatPromptTemplate.from_template(
        prompt_template_string,
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )

    chain = prompt | llm | parser
    return chain.invoke({"prompt": user_prompt})
