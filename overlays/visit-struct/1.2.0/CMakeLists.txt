# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(visit-struct LANGUAGES CXX)
add_library(visit-struct INTERFACE)
add_library(visit-struct::visit-struct ALIAS visit-struct)
target_include_directories(visit-struct INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
