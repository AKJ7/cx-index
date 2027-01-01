# Upstream's CMake project builds examples and downloads what they need; this library is one header.
cmake_minimum_required(VERSION 3.16)
project(clay LANGUAGES C)
add_library(clay INTERFACE)
add_library(clay::clay ALIAS clay)
target_include_directories(clay INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
