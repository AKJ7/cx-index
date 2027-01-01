# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(vit-vit-ctpl LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(vit-vit-ctpl INTERFACE)
add_library(vit-vit-ctpl::vit-vit-ctpl ALIAS vit-vit-ctpl)
target_include_directories(vit-vit-ctpl INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(vit-vit-ctpl INTERFACE Threads::Threads)
