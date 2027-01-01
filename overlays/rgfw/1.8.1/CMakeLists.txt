# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(rgfw LANGUAGES C)
add_library(rgfw INTERFACE)
add_library(rgfw::rgfw ALIAS rgfw)
target_include_directories(rgfw INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
