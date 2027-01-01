# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(sparsepp LANGUAGES CXX)
add_library(sparsepp INTERFACE)
add_library(sparsepp::sparsepp ALIAS sparsepp)
target_include_directories(sparsepp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
