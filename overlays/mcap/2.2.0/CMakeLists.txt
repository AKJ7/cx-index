# Upstream's C++ library is headers only, in a subdirectory, and has no CMake project.
cmake_minimum_required(VERSION 3.16)
project(mcap LANGUAGES CXX)
add_library(mcap INTERFACE)
add_library(mcap::mcap ALIAS mcap)
target_include_directories(mcap INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/cpp/mcap/include")
target_compile_features(mcap INTERFACE cxx_std_17)
