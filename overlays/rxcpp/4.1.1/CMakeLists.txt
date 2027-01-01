# Upstream's CMake makes a target only for its own tests.
cmake_minimum_required(VERSION 3.16)
project(rxcpp LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(rxcpp INTERFACE)
add_library(rxcpp::rxcpp ALIAS rxcpp)
target_include_directories(rxcpp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/Rx/v2/src")
target_compile_features(rxcpp INTERFACE cxx_std_11)
target_link_libraries(rxcpp INTERFACE Threads::Threads)
# GCC 15 reports an error in a template that nobody uses: https://github.com/ReactiveX/RxCpp
if(CMAKE_CXX_COMPILER_ID STREQUAL "GNU" AND CMAKE_CXX_COMPILER_VERSION VERSION_GREATER_EQUAL 15)
    target_compile_options(rxcpp INTERFACE -Wno-template-body)
endif()
