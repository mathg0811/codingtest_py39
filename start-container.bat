@echo off
:: 코딩테스트 Docker 컨테이너 실행 (Windows)

echo 코딩테스트 환경을 시작합니다...

:: 실행 중인 컨테이너 확인
for /f "tokens=*" %%i in ('docker ps -q -f name^=codetest_py39') do (
    echo 컨테이너가 이미 실행 중입니다.
    goto end
)

:: 중지된 컨테이너 확인
for /f "tokens=*" %%i in ('docker ps -aq -f name^=codetest_py39') do (
    echo 중지된 컨테이너를 시작합니다...
    docker start codetest_py39
    goto end
)

:: 새 컨테이너 생성
echo 새 컨테이너를 생성합니다...
docker run -dit --name codetest_py39 -v "%cd%:/workspace/codingtest" python:3.9
echo NumPy를 설치합니다...
docker exec codetest_py39 pip install numpy

:end
echo 환경이 준비되었습니다!
echo 컨테이너에 접속하려면: docker exec -it codetest_py39 bash
pause