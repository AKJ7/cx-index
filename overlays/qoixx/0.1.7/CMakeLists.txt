# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(qoixx LANGUAGES CXX)
add_library(qoixx INTERFACE)
add_library(qoixx::qoixx ALIAS qoixx)
target_include_directories(qoixx INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(qoixx INTERFACE cxx_std_20)
