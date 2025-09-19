# 코딩테스트 플랫폼 - Claude Code 설정

## 프로젝트 개요
프로그래머스 스타일의 코딩테스트 플랫폼 (Python 3.9)

## 주요 명령어
```bash
# 테스트 실행
python main.py test [problem_name]

# 단일 케이스 실행  
python main.py run [problem_name] [test_case_index]

# Docker 환경 시작
./start-container.sh
```

## 프로젝트 구조
- `problems/` - 문제 디렉토리
  - `[problem_name]/solution.py` - 솔루션 파일
  - `[problem_name]/test.json` - 테스트케이스
  - `[problem_name]/README.md` - 문제 설명 및 풀이
- `main.py` - 메인 진입점
- `test_runner.py` - 테스트 실행기
- `code_runner.py` - 코드 실행기

## 문제 작성 가이드라인
새 문제 추가 시 반드시 포함할 것:
- `solution.py` - 솔루션 코드
- `test.json` - 테스트케이스
- `README.md` - 문제 설명, 접근법, 복잡도 분석

## 개발 환경
- Python 3.9+
- NumPy
- Docker 지원