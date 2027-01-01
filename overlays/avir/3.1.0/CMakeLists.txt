# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(avir LANGUAGES CXX)
add_library(avir INTERFACE)
add_library(avir::avir ALIAS avir)
target_include_directories(avir INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
