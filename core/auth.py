# langfuse 라이브러리에서 서버와 통신할 Langfuse 클래스를 가져옵니다.
from dotenv import load_dotenv
from langfuse import Langfuse

# .env 파일의 LANGFUSE_* 값을 환경 변수로 불러옵니다.
load_dotenv()

def auth_check() -> bool:
    # 환경 변수(.env)에 등록된 로컬 서버 주소와 키를 읽어 클라이언트를 생성합니다.
    langfuse_client = Langfuse()

    # 로컬 Docker 서버(http://localhost:3000)에 접속해 API 키 인증 검사를 수행합니다.
    is_authenticated = langfuse_client.auth_check()

    # 인증 결과(True 또는 False)에 따라 연결 상태를 출력합니다.
    if is_authenticated:
        print("로컬 LangFuse 서버(Docker) 인증 성공! 개발 환경이 정상 연동되었습니다.")
    else:
        print("인증 실패! localhost:3000에서 발급받은 키와 .env 파일이 일치하는지 확인하세요.")
    return is_authenticated


if __name__ == "__main__":
    auth_check()
