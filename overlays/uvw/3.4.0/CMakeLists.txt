# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(uvw LANGUAGES CXX)
add_library(uvw INTERFACE)
add_library(uvw::uvw ALIAS uvw)
target_include_directories(uvw INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_compile_features(uvw INTERFACE cxx_std_17)
target_link_libraries(uvw INTERFACE uv_a)
