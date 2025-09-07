#!/usr/bin/env python3
import json
import time
import sys
import importlib.util
import os
from pathlib import Path
from typing import Dict, List, Any, Optional

class TestRunner:
    def __init__(self):
        self.problems_dir = Path("problems")
    
    def load_test_cases(self, problem_name: str) -> Dict[str, Any]:
        """테스트케이스 JSON 파일 로드"""
        test_file = self.problems_dir / problem_name / "test.json"
        if not test_file.exists():
            raise FileNotFoundError(f"테스트케이스 파일을 찾을 수 없습니다: {test_file}")
        
        with open(test_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def load_solution(self, problem_name: str):
        """솔루션 Python 파일 로드"""
        solution_file = self.problems_dir / problem_name / "solution.py"
        if not solution_file.exists():
            raise FileNotFoundError(f"솔루션 파일을 찾을 수 없습니다: {solution_file}")
        
        spec = importlib.util.spec_from_file_location("solution", solution_file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    
    def run_single_test(self, solution_func, inputs: List[Any], expected: Any) -> Dict[str, Any]:
        """단일 테스트케이스 실행"""
        start_time = time.perf_counter()
        try:
            if len(inputs) == 1:
                result = solution_func(inputs[0])
            else:
                result = solution_func(*inputs)
            end_time = time.perf_counter()
            
            execution_time = (end_time - start_time) * 1000  # ms로 변환
            passed = result == expected
            
            return {
                "passed": passed,
                "result": result,
                "expected": expected,
                "execution_time": execution_time
            }
        except Exception as e:
            end_time = time.perf_counter()
            execution_time = (end_time - start_time) * 1000
            return {
                "passed": False,
                "result": None,
                "expected": expected,
                "execution_time": execution_time,
                "error": str(e)
            }
    
    def run_tests(self, problem_name: str) -> Dict[str, Any]:
        """모든 테스트케이스 실행"""
        try:
            test_data = self.load_test_cases(problem_name)
            solution_module = self.load_solution(problem_name)
            
            if not hasattr(solution_module, 'solution'):
                raise AttributeError("솔루션 파일에 'solution' 함수가 없습니다")
            
            solution_func = solution_module.solution
            test_cases = test_data["test_cases"]
            
            results = []
            total_time = 0
            passed_count = 0
            
            for i, test_case in enumerate(test_cases):
                result = self.run_single_test(
                    solution_func, 
                    test_case["input"], 
                    test_case["expected"]
                )
                result["case_number"] = i + 1
                results.append(result)
                total_time += result["execution_time"]
                if result["passed"]:
                    passed_count += 1
            
            return {
                "problem_name": problem_name,
                "total_cases": len(test_cases),
                "passed_cases": passed_count,
                "failed_cases": len(test_cases) - passed_count,
                "success_rate": passed_count / len(test_cases) * 100,
                "total_execution_time": total_time,
                "average_execution_time": total_time / len(test_cases),
                "results": results
            }
            
        except Exception as e:
            return {
                "problem_name": problem_name,
                "error": str(e),
                "success": False
            }
    
    def print_results(self, results: Dict[str, Any]):
        """결과 출력"""
        if "error" in results:
            print(f"❌ 에러 발생: {results['error']}")
            return
        
        print(f"\n{'='*50}")
        print(f"문제: {results['problem_name']}")
        print(f"{'='*50}")
        print(f"총 테스트케이스: {results['total_cases']}")
        print(f"통과: {results['passed_cases']}")
        print(f"실패: {results['failed_cases']}")
        print(f"성공률: {results['success_rate']:.1f}%")
        print(f"총 실행시간: {results['total_execution_time']:.2f}ms")
        print(f"평균 실행시간: {results['average_execution_time']:.2f}ms")
        
        print(f"\n{'='*30} 상세 결과 {'='*30}")
        for result in results['results']:
            status = "✅ PASS" if result['passed'] else "❌ FAIL"
            print(f"테스트 {result['case_number']}: {status} ({result['execution_time']:.2f}ms)")
            
            if not result['passed']:
                print(f"  예상: {result['expected']}")
                print(f"  실제: {result['result']}")
                if 'error' in result:
                    print(f"  에러: {result['error']}")

def main():
    if len(sys.argv) != 2:
        print("사용법: python test_runner.py <problem_name>")
        print("예시: python test_runner.py two_sum")
        sys.exit(1)
    
    problem_name = sys.argv[1]
    runner = TestRunner()
    results = runner.run_tests(problem_name)
    runner.print_results(results)

if __name__ == "__main__":
    main()