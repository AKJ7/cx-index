# Upstream's CMake makes no target.
cmake_minimum_required(VERSION 3.16)
project(protozero LANGUAGES CXX)
add_library(protozero INTERFACE)
add_library(protozero::protozero ALIAS protozero)
target_include_directories(protozero INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(protozero INTERFACE cxx_std_14)
