# Upstream's CMake downloads debug_assert instead of using the index's.
cmake_minimum_required(VERSION 3.16)
project(type-safe LANGUAGES CXX)
add_library(type-safe INTERFACE)
add_library(type-safe::type-safe ALIAS type-safe)
target_include_directories(type-safe INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(type-safe INTERFACE cxx_std_11)
target_link_libraries(type-safe INTERFACE debug_assert)
