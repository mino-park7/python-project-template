cmake_minimum_required(VERSION 3.14)

# pybind11 설정
find_package(pybind11 CONFIG REQUIRED)

# 컴파일러 설정
set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)
set(CMAKE_CXX_CLANG_TIDY "clang-tidy")

# BUILD_TESTS 옵션 설정
option(BUILD_TESTS "Build C++ tests" OFF)

project(my_project VERSION 0.0.1)

# 헤더 파일 경로 추가
include_directories(${CMAKE_SOURCE_DIR}/include)

# Python 모듈 생성
pybind11_add_module(my_project_core MODULE
    csrc/main.cpp
    csrc/python/bindings.cpp
)

target_include_directories(my_project_core
    PRIVATE
    ${PROJECT_SOURCE_DIR}/include
)

# 테스트 실행 파일
if(BUILD_TESTS)
    message(STATUS "Building C++ tests")
    enable_testing()

    # Google Test 설정
    include(FetchContent)
    FetchContent_Declare(
        googletest
        URL https://github.com/google/googletest/archive/refs/tags/v1.14.0.zip
    )
    FetchContent_MakeAvailable(googletest)
    add_executable(calculator_test ${CMAKE_CURRENT_SOURCE_DIR}/tests/cpp/calculator_test.cpp)

    # 라이브러리 소스 파일
    add_library(my_project_lib
        csrc/main.cpp
    )
    target_link_libraries(calculator_test
        my_project_lib
        GTest::gtest_main
    )

    include(GoogleTest)
    gtest_discover_tests(calculator_test)
endif()
