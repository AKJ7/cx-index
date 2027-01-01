# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(tinyfsm LANGUAGES CXX)
add_library(tinyfsm INTERFACE)
add_library(tinyfsm::tinyfsm ALIAS tinyfsm)
target_include_directories(tinyfsm INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
