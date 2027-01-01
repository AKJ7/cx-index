# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(ryu LANGUAGES C)
add_library(ryu STATIC ryu/d2fixed.c ryu/d2s.c ryu/f2s.c)
add_library(ryu::ryu ALIAS ryu)
target_include_directories(ryu PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
