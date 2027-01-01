# Upstream's CMake project only works as the main project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(argh LANGUAGES CXX)
add_library(argh INTERFACE)
add_library(argh::argh ALIAS argh)
target_include_directories(argh INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
