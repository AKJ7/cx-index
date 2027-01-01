# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(lmdb LANGUAGES C)
find_package(Threads REQUIRED)
add_library(lmdb STATIC libraries/liblmdb/mdb.c libraries/liblmdb/midl.c)
add_library(lmdb::lmdb ALIAS lmdb)
target_include_directories(lmdb PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/libraries/liblmdb")
target_link_libraries(lmdb PUBLIC Threads::Threads)
