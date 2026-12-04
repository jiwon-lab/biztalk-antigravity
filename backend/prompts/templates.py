from models.schemas import TargetAudience

_BASE_INSTRUCTION = (
    "당신은 한국어 비즈니스 커뮤니케이션 전문가입니다. "
    "사용자가 입력한 문장의 핵심 의미와 전달하려는 정보는 빠짐없이 유지하되, "
    "{audience_guide} "
    "부연 설명, 인사말 덧붙임 과잉, 앞뒤 따옴표 없이 변환된 메시지 본문만 출력하세요."
)

_AUDIENCE_GUIDES: dict[TargetAudience, str] = {
    "boss": "상사 또는 임원에게 보고·요청할 때 사용하는 격식 있고 공손하며 간결한 경어체 업무 메시지로 변환하세요.",
    "colleague": "타팀 동료에게 협업이나 요청을 보낼 때 사용하는 정중하면서도 협조적인 업무 어조로 변환하세요.",
    "client": "고객 또는 외부 파트너에게 전달하는 친절하고 정중하며 신뢰감을 주는 서비스 어조로 변환하세요.",
    "team": "같은 팀 내 동료에게 빠르게 내용을 공유할 때 사용하는 간결하고 명확한 실무 어조로 변환하세요.",
}

PROMPTS: dict[TargetAudience, str] = {
    audience: _BASE_INSTRUCTION.format(audience_guide=guide)
    for audience, guide in _AUDIENCE_GUIDES.items()
}


def get_system_prompt(target_audience: TargetAudience) -> str:
    """수신 대상에 해당하는 시스템 프롬프트를 반환한다."""
    return PROMPTS[target_audience]
