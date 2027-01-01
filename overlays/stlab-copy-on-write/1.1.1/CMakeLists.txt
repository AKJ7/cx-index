# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(stlab-copy-on-write LANGUAGES CXX)
add_library(stlab-copy-on-write INTERFACE)
add_library(stlab-copy-on-write::stlab-copy-on-write ALIAS stlab-copy-on-write)
target_include_directories(stlab-copy-on-write INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(stlab-copy-on-write INTERFACE cxx_std_17)
