# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(scope-guard LANGUAGES CXX)
add_library(scope-guard INTERFACE)
add_library(scope-guard::scope-guard ALIAS scope-guard)
target_include_directories(scope-guard INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
