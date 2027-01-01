# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(nuklear LANGUAGES C)
add_library(nuklear INTERFACE)
add_library(nuklear::nuklear ALIAS nuklear)
target_include_directories(nuklear INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
