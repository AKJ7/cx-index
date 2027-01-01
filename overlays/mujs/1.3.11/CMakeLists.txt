# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(mujs LANGUAGES C)
add_library(mujs STATIC one.c)
add_library(mujs::mujs ALIAS mujs)
target_include_directories(mujs PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
if(UNIX)
    target_link_libraries(mujs PUBLIC m)
endif()
