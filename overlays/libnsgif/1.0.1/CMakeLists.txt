# Upstream has only a Makefile.
cmake_minimum_required(VERSION 3.16)
project(libnsgif LANGUAGES C)
add_library(libnsgif STATIC src/gif.c src/lzw.c)
add_library(libnsgif::libnsgif ALIAS libnsgif)
target_include_directories(libnsgif PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
