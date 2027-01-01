# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(tinyformat LANGUAGES CXX)
add_library(tinyformat INTERFACE)
add_library(tinyformat::tinyformat ALIAS tinyformat)
target_include_directories(tinyformat INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
