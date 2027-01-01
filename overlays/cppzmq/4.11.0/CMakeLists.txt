# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(cppzmq LANGUAGES CXX)
add_library(cppzmq INTERFACE)
add_library(cppzmq::cppzmq ALIAS cppzmq)
target_include_directories(cppzmq INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(cppzmq INTERFACE libzmq-static)
