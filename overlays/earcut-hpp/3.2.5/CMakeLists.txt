# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(earcut-hpp LANGUAGES CXX)
add_library(earcut-hpp INTERFACE)
add_library(earcut-hpp::earcut-hpp ALIAS earcut-hpp)
target_include_directories(earcut-hpp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
