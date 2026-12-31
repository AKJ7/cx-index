# Upstream has no CMake.
cmake_minimum_required(VERSION 3.16)
project(lodepng LANGUAGES CXX)
add_library(lodepng STATIC lodepng.cpp)
add_library(lodepng::lodepng ALIAS lodepng)
target_include_directories(lodepng PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
