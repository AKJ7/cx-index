# Upstream's CMake downloads CPM and its packages; this is its one-header version.
cmake_minimum_required(VERSION 3.16)
project(p-ranav-glob LANGUAGES CXX)
add_library(p-ranav-glob INTERFACE)
add_library(p-ranav-glob::p-ranav-glob ALIAS p-ranav-glob)
target_include_directories(p-ranav-glob INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/single_include")
target_compile_features(p-ranav-glob INTERFACE cxx_std_17)
