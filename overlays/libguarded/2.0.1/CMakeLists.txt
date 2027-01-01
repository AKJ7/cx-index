# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(libguarded LANGUAGES CXX)
add_library(libguarded INTERFACE)
add_library(libguarded::libguarded ALIAS libguarded)
target_include_directories(libguarded INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/src")
