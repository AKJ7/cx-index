# Upstream's CMake project only works as the main project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(continuable LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(continuable INTERFACE)
add_library(continuable::continuable ALIAS continuable)
target_include_directories(continuable INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(continuable INTERFACE cxx_std_14)
target_link_libraries(continuable INTERFACE function2::function2 Threads::Threads)
