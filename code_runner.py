#!/usr/bin/env python3
import json
import time
import sys
import importlib.util
from pathlib import Path
from typing import Any, List

class CodeRunner:
    def __init__(self):
        self.problems_dir = Path("problems")
    
    def load_solution(self, problem_name: str):
        """솔루션 Python 파일 로드"""
        solution_file = self.problems_dir / problem_name / "solution.py"
        if not solution_file.exists():
            raise FileNotFoundError(f"솔루션 파일을 찾을 수 없습니다: {solution_file}")
        
        spec = importlib.util.spec_from_file_location("solution", solution_file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    
    def load_test_cases(self, problem_name: str):
        """테스트케이스 로드"""
        test_file = self.problems_dir / problem_name / "test.json"
        if not test_file.exists():
            raise FileNotFoundError(f"테스트케이스 파일을 찾을 수 없습니다: {test_file}")
        
        with open(test_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def run_single_case(self, problem_name: str, test_case_index: int = 0):
        """단일 테스트케이스로 코드 실행 (프로그래머스의 '코드 실행' 기능)"""
        try:
            solution_module = self.load_solution(problem_name)
            test_data = self.load_test_cases(problem_name)
            
            if not hasattr(solution_module, 'solution'):
                raise AttributeError("솔루션 파일에 'solution' 함수가 없습니다")
            
            solution_func = solution_module.solution
            test_cases = test_data["test_cases"]
            
            if test_case_index >= len(test_cases):
                test_case_index = 0
            
            test_case = test_cases[test_case_index]
            inputs = test_case["input"]
            expected = test_case["expected"]
            
            print(f"{'='*50}")
            print(f"문제: {problem_name}")
            print(f"테스트케이스 {test_case_index + 1}: {test_case.get('description', '')}")
            print(f"{'='*50}")
            print(f"입력값: {inputs}")
            print(f"예상출력: {expected}")
            print(f"{'='*50}")
            print("실행 결과:")
            print("-" * 50)
            
            start_time = time.perf_counter()
            try:
                if len(inputs) == 1:
                    result = solution_func(inputs[0])
                else:
                    result = solution_func(*inputs)
                end_time = time.perf_counter()
                
                execution_time = (end_time - start_time) * 1000
                
                print("-" * 50)
                print(f"출력값: {result}")
                print(f"실행시간: {execution_time:.2f}ms")
                
                if result == expected:
                    print("✅ 결과가 예상출력과 일치합니다!")
                else:
                    print("❌ 결과가 예상출력과 다릅니다.")
                
            except Exception as e:
                end_time = time.perf_counter()
                execution_time = (end_time - start_time) * 1000
                print("-" * 50)
                print(f"❌ 실행 중 오류 발생: {str(e)}")
                print(f"실행시간: {execution_time:.2f}ms")
                
        except Exception as e:
            print(f"❌ 에러 발생: {str(e)}")

def main():
    if len(sys.argv) < 2:
        print("사용법: python code_runner.py <problem_name> [test_case_index]")
        print("예시: python code_runner.py two_sum")
        print("예시: python code_runner.py two_sum 1")
        sys.exit(1)
    
    problem_name = sys.argv[1]
    test_case_index = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    
    runner = CodeRunner()
    runner.run_single_case(problem_name, test_case_index)

if __name__ == "__main__":
    main()