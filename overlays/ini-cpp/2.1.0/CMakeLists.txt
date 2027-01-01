# Upstream's CMake makes no target.
cmake_minimum_required(VERSION 3.16)
project(ini-cpp LANGUAGES CXX)
add_library(ini-cpp INTERFACE)
add_library(ini-cpp::ini-cpp ALIAS ini-cpp)
target_include_directories(ini-cpp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(ini-cpp INTERFACE cxx_std_17)
