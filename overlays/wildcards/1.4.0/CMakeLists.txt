# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(wildcards LANGUAGES CXX)
add_library(wildcards INTERFACE)
add_library(wildcards::wildcards ALIAS wildcards)
target_include_directories(wildcards INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/single_include")
