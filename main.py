#!/usr/bin/env python3
import sys
import os
from pathlib import Path
from code_runner import CodeRunner
from test_runner import TestRunner

def show_help():
    """도움말 출력"""
    print("""
코딩테스트 플랫폼

사용법:
  python main.py run <problem_name> [test_case_index]     # 코드 실행 (단일 테스트케이스)
  python main.py test <problem_name>                      # 전체 테스트케이스 실행
  python main.py create <problem_name> [description]      # 새 문제 생성
  python main.py list                                     # 문제 목록 보기
  python main.py help                                     # 도움말

예시:
  python main.py run two_sum                              # two_sum 첫 번째 테스트케이스로 실행
  python main.py run two_sum 1                            # two_sum 두 번째 테스트케이스로 실행
  python main.py test two_sum                             # two_sum 모든 테스트케이스 실행
  python main.py create factorial "팩토리얼 계산"         # 새 문제 생성
""")

def list_problems():
    """문제 목록 출력"""
    problems_dir = Path("problems")
    if not problems_dir.exists():
        print("문제가 없습니다.")
        return
    
    problems = [p.name for p in problems_dir.iterdir() if p.is_dir()]
    if not problems:
        print("문제가 없습니다.")
        return
    
    print("사용 가능한 문제:")
    for i, problem in enumerate(sorted(problems), 1):
        print(f"  {i}. {problem}")

def main():
    if len(sys.argv) < 2:
        show_help()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "help" or command == "-h" or command == "--help":
        show_help()
    
    elif command == "list" or command == "ls":
        list_problems()
    
    elif command == "run":
        if len(sys.argv) < 3:
            print("문제 이름을 입력하세요.")
            print("예시: python main.py run two_sum")
            sys.exit(1)
        
        problem_name = sys.argv[2]
        test_case_index = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        
        runner = CodeRunner()
        runner.run_single_case(problem_name, test_case_index)
    
    elif command == "test":
        if len(sys.argv) < 3:
            print("문제 이름을 입력하세요.")
            print("예시: python main.py test two_sum")
            sys.exit(1)
        
        problem_name = sys.argv[2]
        
        runner = TestRunner()
        results = runner.run_tests(problem_name)
        runner.print_results(results)
    
    elif command == "create":
        if len(sys.argv) < 3:
            print("문제 이름을 입력하세요.")
            print("예시: python main.py create factorial")
            sys.exit(1)
        
        problem_name = sys.argv[2]
        description = sys.argv[3] if len(sys.argv) > 3 else ""
        create_problem(problem_name, description)
    
    else:
        print(f"알 수 없는 명령어: {command}")
        show_help()
        sys.exit(1)

if __name__ == "__main__":
    main()