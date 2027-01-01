# Upstream's CMake project only works as the main project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(arun11299-cpp-subprocess LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(arun11299-cpp-subprocess INTERFACE)
add_library(arun11299-cpp-subprocess::arun11299-cpp-subprocess ALIAS arun11299-cpp-subprocess)
target_include_directories(arun11299-cpp-subprocess INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(arun11299-cpp-subprocess INTERFACE Threads::Threads)
