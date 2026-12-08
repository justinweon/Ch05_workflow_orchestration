# 함수를 자동으로 관측해 주는 observe 데코레이터와 클라이언트 도구를 가져옵니다.
from dotenv import load_dotenv
from langfuse import observe, get_client

# .env 파일의 OPENAI_API_KEY, LANGFUSE_* 값을 환경 변수로 불러옵니다.
load_dotenv()

# LangChain에서 OpenAI 모델을 초기화하는 함수를 가져옵니다.
from langchain.chat_models import init_chat_model

# Langfuse 클라이언트 인스턴스를 초기화합니다.
langfuse = get_client()

# gpt-6-luna 모델을 준비합니다. (이 모델은 temperature 기본값 1만 지원하므로 따로 지정하지 않습니다.)
model = init_chat_model(
    model="gpt-6-luna",
    model_provider="openai",
)

# @observe()를 함수 위에 붙이면 이 함수의 시작, 종료, 입출력이 로컬 LangFuse에 자동 기록됩니다.
@observe(name="study_plan_advisor")
def ask_study_mentor(topic: str) -> dict:
    """학습 주제를 받아 한 줄 공부 팁을 반환하고 로컬 LangFuse에 기록을 남기는 함수입니다."""
    # LLM에게 전달할 프롬프트 문장을 조립합니다.
    prompt = f"대학교 1학년 학생을 위해 '{topic}' 주제를 공부하는 핵심 팁을 정확히 1문장으로 알려주세요."

    # LLM 모델을 호출하여 응답 객체를 받습니다.
    response = model.invoke(prompt)

    # 현재 기록 중인 LangFuse 트레이스의 고유 번호(trace_id)와 로컬 웹 확인 주소를 가져옵니다.
    current_trace_id = langfuse.get_current_trace_id()
    trace_url = langfuse.get_trace_url()

    print(f"[자동 생성된 트레이스 ID]: {current_trace_id}")
    print(f"[로컬 대시보드 확인 주소]: {trace_url}")

    # 모델이 생성한 텍스트 답변과 토큰 사용량 정보를 딕셔너리로 묶어 반환합니다.
    return {
        "answer": response.content,
        "usage": response.usage_metadata
    }

if __name__ == "__main__":
    # 관측 데코레이터가 적용된 함수를 실제로 호출합니다.
    result = ask_study_mentor("파이썬 기초 문법")

    # 대기 중인 모든 관측 데이터가 로컬 Docker 서버로 즉시 전송되도록 flush()를 호출합니다.
    langfuse.flush()

    # 화면에 LLM의 답변과 토큰 사용량을 출력합니다.
    print("\n=== [LLM 호출 결과] ===")
    print(f"- LLM 답변: {result['answer']}")
    print(f"- 토큰 내역: 입력 {result['usage']['input_tokens']}개 / 출력 {result['usage']['output_tokens']}개")
