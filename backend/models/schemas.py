from typing import Literal

from pydantic import BaseModel, Field, field_validator

TargetAudience = Literal["boss", "colleague", "client", "team"]


class ConvertRequest(BaseModel):
    """말투 변환 요청 스키마."""

    text: str = Field(..., min_length=1, description="변환할 원문 텍스트")
    target_audience: TargetAudience = Field(
        ..., description="수신 대상 (boss, colleague, client, team)"
    )

    @field_validator("text")
    @classmethod
    def validate_non_blank_text(cls, value: str) -> str:
        """공백만으로 구성된 입력을 거부한다."""
        if not value.strip():
            raise ValueError("text 필드는 비어 있을 수 없습니다.")
        return value


class ConvertResponse(BaseModel):
    """말투 변환 응답 스키마."""

    converted_text: str = Field(..., description="변환된 업무 말투 텍스트")
    target_audience: TargetAudience = Field(..., description="적용된 수신 대상")
    original_text: str = Field(..., description="입력된 원문 텍스트")
