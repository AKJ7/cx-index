# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(hlslpp LANGUAGES CXX)
add_library(hlslpp INTERFACE)
add_library(hlslpp::hlslpp ALIAS hlslpp)
target_include_directories(hlslpp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(hlslpp INTERFACE cxx_std_17)
