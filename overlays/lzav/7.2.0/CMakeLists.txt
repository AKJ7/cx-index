# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(lzav LANGUAGES C)
add_library(lzav INTERFACE)
add_library(lzav::lzav ALIAS lzav)
target_include_directories(lzav INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
