#!/usr/bin/env python3
import sys
import os
from pathlib import Path

def get_problem_name_from_path(file_path):
    """파일 경로에서 문제명 추출"""
    path = Path(file_path)
    
    # problems 폴더의 하위 디렉토리명을 문제명으로 사용
    parts = path.parts
    if 'problems' in parts:
        problems_index = parts.index('problems')
        if problems_index + 1 < len(parts):
            return parts[problems_index + 1]
    
    return None

def main():
    if len(sys.argv) < 3:
        print("사용법: python run_current.py <mode> <file_path>")
        print("mode: run 또는 test")
        sys.exit(1)
    
    mode = sys.argv[1]  # run 또는 test
    file_path = sys.argv[2]  # solution.py 파일 경로
    
    problem_name = get_problem_name_from_path(file_path)
    
    if not problem_name:
        print("문제명을 추출할 수 없습니다.")
        sys.exit(1)
    
    # main.py 실행
    import subprocess
    subprocess.run([sys.executable, "main.py", mode, problem_name])

if __name__ == "__main__":
    main()