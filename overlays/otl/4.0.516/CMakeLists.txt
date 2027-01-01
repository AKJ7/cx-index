# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(otl LANGUAGES CXX)
add_library(otl INTERFACE)
add_library(otl::otl ALIAS otl)
target_include_directories(otl INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
