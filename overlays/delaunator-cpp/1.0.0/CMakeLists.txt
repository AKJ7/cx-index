# Upstream's CMake always builds its tests; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(delaunator-cpp LANGUAGES CXX)
add_library(delaunator-cpp INTERFACE)
add_library(delaunator-cpp::delaunator-cpp ALIAS delaunator-cpp)
target_include_directories(delaunator-cpp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
