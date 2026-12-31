# Upstream has only Makefiles.
cmake_minimum_required(VERSION 3.16)
project(bz2 LANGUAGES C)
add_library(bz2 STATIC blocksort.c bzlib.c compress.c crctable.c decompress.c huffman.c randtable.c)
add_library(BZip2::BZip2 ALIAS bz2)
target_include_directories(bz2 PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
