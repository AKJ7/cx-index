# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(tclap LANGUAGES CXX)
add_library(tclap INTERFACE)
add_library(tclap::tclap ALIAS tclap)
target_include_directories(tclap INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
