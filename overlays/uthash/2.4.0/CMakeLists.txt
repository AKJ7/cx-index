# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(uthash LANGUAGES C)
add_library(uthash INTERFACE)
add_library(uthash::uthash ALIAS uthash)
target_include_directories(uthash INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/src")
