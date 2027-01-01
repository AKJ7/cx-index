# Upstream's CMake only builds its tests and wrappers.
cmake_minimum_required(VERSION 3.16)
project(if97 LANGUAGES CXX)
add_library(if97 INTERFACE)
add_library(if97::if97 ALIAS if97)
target_include_directories(if97 INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
