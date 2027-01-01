# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(tinyexpr LANGUAGES C)
add_library(tinyexpr STATIC tinyexpr.c)
add_library(tinyexpr::tinyexpr ALIAS tinyexpr)
target_include_directories(tinyexpr PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
if(UNIX)
    target_link_libraries(tinyexpr PUBLIC m)
endif()
