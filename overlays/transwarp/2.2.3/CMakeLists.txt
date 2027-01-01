# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(transwarp LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(transwarp INTERFACE)
add_library(transwarp::transwarp ALIAS transwarp)
target_include_directories(transwarp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(transwarp INTERFACE Threads::Threads)
