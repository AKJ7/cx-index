# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(edflib LANGUAGES C)
add_library(edflib STATIC edflib.c)
add_library(edflib::edflib ALIAS edflib)
target_include_directories(edflib PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_definitions(edflib PRIVATE _LARGEFILE64_SOURCE _LARGEFILE_SOURCE)
