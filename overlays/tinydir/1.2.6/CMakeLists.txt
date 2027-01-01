# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(tinydir LANGUAGES C)
add_library(tinydir INTERFACE)
add_library(tinydir::tinydir ALIAS tinydir)
target_include_directories(tinydir INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
