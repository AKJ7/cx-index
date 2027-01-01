# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(cgltf LANGUAGES C)
add_library(cgltf INTERFACE)
add_library(cgltf::cgltf ALIAS cgltf)
target_include_directories(cgltf INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
