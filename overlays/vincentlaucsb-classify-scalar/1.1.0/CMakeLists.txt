# Upstream's CMake downloads Catch2; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(vincentlaucsb-classify-scalar LANGUAGES CXX)
add_library(vincentlaucsb-classify-scalar INTERFACE)
add_library(vincentlaucsb-classify-scalar::vincentlaucsb-classify-scalar ALIAS vincentlaucsb-classify-scalar)
target_include_directories(vincentlaucsb-classify-scalar INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(vincentlaucsb-classify-scalar INTERFACE cxx_std_17)
