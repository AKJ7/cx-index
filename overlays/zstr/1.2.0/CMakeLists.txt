# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(zstr LANGUAGES CXX)
add_library(zstr INTERFACE)
add_library(zstr::zstr ALIAS zstr)
target_include_directories(zstr INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_compile_features(zstr INTERFACE cxx_std_11)
target_link_libraries(zstr INTERFACE ZLIB::ZLIB)
