# Upstream's CMake downloads Catch2; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(conjure-enum LANGUAGES CXX)
add_library(conjure-enum INTERFACE)
add_library(conjure-enum::conjure-enum ALIAS conjure-enum)
target_include_directories(conjure-enum INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(conjure-enum INTERFACE cxx_std_20)
