# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(exprtk LANGUAGES CXX)
add_library(exprtk INTERFACE)
add_library(exprtk::exprtk ALIAS exprtk)
target_include_directories(exprtk INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
