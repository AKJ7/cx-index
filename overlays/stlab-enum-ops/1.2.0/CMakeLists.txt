# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(stlab-enum-ops LANGUAGES CXX)
add_library(stlab-enum-ops INTERFACE)
add_library(stlab-enum-ops::stlab-enum-ops ALIAS stlab-enum-ops)
target_include_directories(stlab-enum-ops INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(stlab-enum-ops INTERFACE cxx_std_17)
