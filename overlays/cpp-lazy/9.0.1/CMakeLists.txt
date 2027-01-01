# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(cpp-lazy LANGUAGES CXX)
add_library(cpp-lazy INTERFACE)
add_library(cpp-lazy::cpp-lazy ALIAS cpp-lazy)
target_include_directories(cpp-lazy INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(cpp-lazy INTERFACE fmt::fmt)
