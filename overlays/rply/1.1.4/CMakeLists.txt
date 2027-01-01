# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(rply LANGUAGES C)
add_library(rply STATIC rply.c)
add_library(rply::rply ALIAS rply)
target_include_directories(rply PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
