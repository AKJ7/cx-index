# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(dtl LANGUAGES CXX)
add_library(dtl INTERFACE)
add_library(dtl::dtl ALIAS dtl)
target_include_directories(dtl INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
