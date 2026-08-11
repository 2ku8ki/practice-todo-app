# 연습용 Todo API

> **이 프로젝트는 본선 제출물이 아닙니다.** 본선 규정(사전에는 아이디어 기획/자료조사/
> 기술학습/개발환경 구축만 허용)에 맞춰, 본선에서 쓸 기술 스택(FastAPI + SQLite +
> Pydantic + CORS + Swagger)을 미리 연습해보기 위한 완전히 다른 주제(할일 목록)의
> 토이 프로젝트입니다. 본선 당일에는 이 코드를 복사하지 말고, 여기서 익힌 패턴을
> 기억한 채로 처음부터 새로 작성하세요.

## 실행 방법

```bash
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- Swagger 문서: http://localhost:8000/docs
- 브라우저 테스트: `test_page.html` 더블클릭해서 열기

## 연습 포인트 (본선 당일에 그대로 써먹을 것들)

1. **폴더 구조** — `routers/ services/ models/ schemas/ data/` 분리 패턴
2. **Pydantic 스키마** — Request/Response 모델 나눠서 정의하기
3. **SQLite 연결** — `sqlite3` + `contextmanager`로 커넥션 관리
4. **ID 자동 채번** — `TODO-0001` 형식으로 순번 생성 (본선의 `ORDER-0001`과 동일 패턴)
5. **CRUD 라우터** — POST(생성) / GET(목록) / PATCH(부분 수정) / DELETE
6. **CORS 설정** — `allow_origins=["*"]`로 프론트 테스트 페이지에서 바로 붙는지 확인
7. **브라우저 테스트 페이지** — fetch로 실제 API 호출하는 최소 HTML

## API 목록

| Method | Path | 설명 |
|---|---|---|
| GET | `/health` | 헬스 체크 |
| POST | `/api/todos` | 할일 생성 |
| GET | `/api/todos` | 할일 목록 |
| PATCH | `/api/todos/{id}` | 완료 상태 변경 |
| DELETE | `/api/todos/{id}` | 삭제 |

## 본선 당일 대응표

| 여기서 연습한 것 | 본선에서 그대로 쓸 부분 |
|---|---|
| `todos` 라우터 구조 | `quote / orders / customs / logistics` 라우터로 이름만 교체 |
| `TODO-0001` 채번 로직 | `ORDER-0001` 채번 로직 (완전 동일 패턴) |
| `done: bool` PATCH | 주문 `status` PATCH (Literal 타입만 다름) |
| CORS 전체 허용 | 동일하게 시작, 필요시 프론트 주소로 좁히기 |
| test_page.html 구조 | 본선에서도 프론트 완성 전 임시 확인용으로 재사용 가능한 패턴 |
