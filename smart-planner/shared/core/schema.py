from datetime import datetime, timezone
from typing import Any, Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")

class APIResponse(BaseModel, Generic[T]):
    success: bool = Field(description="처리 성공 여부")
    code: str | None = Field(None, description="비즈니스 식별 코드 (성공 시 OK, 실패 시 에러 코드)")
    message: str | None = Field(None, description="설명 메시지")
    errors: dict[str, list[str]] | list[str] | Any | None = Field(None, description="세부 오류 내용")
    data: T | None = Field(None, description="응답 데이터")
    responded_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="응답 시각(UTC)",
    )

#성공 응답 만들기
#classmehtod 로 첫번째 인자를 cls 로 APIResponse 클래스를 받음.
# ok,fail은 응답객체를 만들어주는 함수라서, 객체없이 클래스에서 바로 불러야함. 호출한 클래스에 맞는 객체를 만들어 돌려줌.
    @classmethod
    def ok(
        cls,
        data: T | None = None,
        message: str = "요청이 성공적으로 처리되었습니다.",
        code: str = "OK",
    ) -> "APIResponse[T]":
        return cls(success=True, code=code, message=message, errors=None, data=data)

#실패 응답 만들기
    @classmethod
    def fail(
        cls,
        message: str,
        code: str = "BAD_REQUEST",
        errors: dict[str, list[str]] | list[str] | Any | None = None,
    ) -> "APIResponse[None]":
        return cls(success=False, code=code, message=message, errors=errors, data=None)