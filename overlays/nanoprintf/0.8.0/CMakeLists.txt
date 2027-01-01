# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(nanoprintf LANGUAGES C)
add_library(nanoprintf INTERFACE)
add_library(nanoprintf::nanoprintf ALIAS nanoprintf)
target_include_directories(nanoprintf INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
