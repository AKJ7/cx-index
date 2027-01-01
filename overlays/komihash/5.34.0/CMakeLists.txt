# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(komihash LANGUAGES C)
add_library(komihash INTERFACE)
add_library(komihash::komihash ALIAS komihash)
target_include_directories(komihash INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
