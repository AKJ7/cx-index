# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(happly LANGUAGES CXX)
add_library(happly INTERFACE)
add_library(happly::happly ALIAS happly)
target_include_directories(happly INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
