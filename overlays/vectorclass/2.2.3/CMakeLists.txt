# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(vectorclass LANGUAGES CXX)
add_library(vectorclass INTERFACE)
add_library(vectorclass::vectorclass ALIAS vectorclass)
target_include_directories(vectorclass INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(vectorclass INTERFACE cxx_std_17)
