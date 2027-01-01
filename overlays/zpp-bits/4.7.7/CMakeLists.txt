# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(zpp-bits LANGUAGES CXX)
add_library(zpp-bits INTERFACE)
add_library(zpp-bits::zpp-bits ALIAS zpp-bits)
target_include_directories(zpp-bits INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(zpp-bits INTERFACE cxx_std_20)
