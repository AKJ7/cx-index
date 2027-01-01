# Upstream's CMake needs a submodule that isn't in the archive.
cmake_minimum_required(VERSION 3.16)
project(tl-function-ref LANGUAGES CXX)
add_library(tl-function-ref INTERFACE)
add_library(tl-function-ref::tl-function-ref ALIAS tl-function-ref)
target_include_directories(tl-function-ref INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(tl-function-ref INTERFACE cxx_std_11)
