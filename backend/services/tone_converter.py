import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_upstage import ChatUpstage

from models.schemas import TargetAudience
from prompts.templates import get_system_prompt

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(_PROJECT_ROOT / ".env")

_MODEL_NAME = "solar-pro4"

_PROMPT_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        ("system", "{system_prompt}"),
        ("human", "{text}"),
    ]
)


def convert_tone(text: str, target_audience: TargetAudience) -> str:
    """원문 텍스트를 지정된 수신 대상에 맞는 업무 말투로 변환한다."""
    if not os.getenv("UPSTAGE_API_KEY"):
        raise RuntimeError("UPSTAGE_API_KEY 환경 변수가 설정되어 있지 않습니다.")

    llm = ChatUpstage(model=_MODEL_NAME)
    chain = _PROMPT_TEMPLATE | llm
    response = chain.invoke(
        {
            "system_prompt": get_system_prompt(target_audience),
            "text": text,
        }
    )

    content = response.content if isinstance(response.content, str) else str(response.content)
    converted = content.strip()
    if not converted:
        raise ValueError("LLM 응답이 비어 있습니다.")
    return converted
