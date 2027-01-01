# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(lv2 LANGUAGES C)
add_library(lv2 INTERFACE)
add_library(lv2::lv2 ALIAS lv2)
target_include_directories(lv2 INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
