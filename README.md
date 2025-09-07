# 코딩테스트 플랫폼

프로그래머스 스타일의 간단한 코딩테스트 플랫폼입니다.

## 구조

```
├── problems/                    # 문제 디렉토리
│   └── [problem_name]/         
│       ├── solution.py         # 솔루션 파일
│       └── test.json          # 테스트케이스
├── .vscode/
│   └── launch.json            # VS Code 디버깅 설정
├── test_runner.py             # 테스트 실행기
├── code_runner.py             # 코드 실행기  
├── main.py                    # 메인 진입점
└── run_current.py             # VS Code 연동
```

## 사용법

### 테스트 실행
```bash
python main.py test [problem_name]
```

### 단일 케이스 실행
```bash
python main.py run [problem_name] [test_case_index]
```

### VS Code에서 F5 실행
`solution.py` 파일에서 F5 키를 누르면 자동으로 해당 문제의 테스트가 실행됩니다.

## 문제 구조

각 문제는 다음 구조를 가집니다:

### solution.py
```python
def solution(input_data):
    # 솔루션 구현
    return result
```

### test.json
```json
{
  "problem_name": "문제명",
  "description": "문제 설명",
  "test_cases": [
    {
      "input": "입력 데이터",
      "expected": "예상 출력",
      "description": "테스트 설명"
    }
  ]
}
```

## 요구사항

- Python 3.9+
- NumPy (일부 문제에서 사용)

## Docker 환경 설정

### Linux/Mac
```bash
./start-container.sh
```

### Windows
```cmd
start-container.bat
```

### 수동 실행
```bash
docker run -dit --name codetest_py39 -v "$(pwd):/workspace/codingtest" python:3.9
docker exec codetest_py39 pip install numpy
docker exec -it codetest_py39 bash
```