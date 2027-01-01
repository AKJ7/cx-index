# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(random123 LANGUAGES CXX)
add_library(random123 INTERFACE)
add_library(random123::random123 ALIAS random123)
target_include_directories(random123 INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
