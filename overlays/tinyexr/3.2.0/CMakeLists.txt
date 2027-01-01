# Upstream's CMake uses its own copy of miniz, not the index's.
cmake_minimum_required(VERSION 3.16)
project(tinyexr LANGUAGES CXX)
add_library(tinyexr STATIC tinyexr.cc)
add_library(tinyexr::tinyexr ALIAS tinyexr)
target_include_directories(tinyexr PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(tinyexr PUBLIC miniz)
