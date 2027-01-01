# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(better-enums LANGUAGES CXX)
add_library(better-enums INTERFACE)
add_library(better-enums::better-enums ALIAS better-enums)
target_include_directories(better-enums INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
