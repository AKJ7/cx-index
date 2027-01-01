# Upstream's target has its headers in another directory than the archive.
cmake_minimum_required(VERSION 3.16)
project(hexi LANGUAGES CXX)
add_library(hexi INTERFACE)
add_library(hexi::hexi ALIAS hexi)
target_include_directories(hexi INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/single_include")
target_compile_features(hexi INTERFACE cxx_std_23)
