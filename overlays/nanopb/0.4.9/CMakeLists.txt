# Upstream's CMake needs Python and protoc for its generator. This is the runtime library; the generator isn't built.
cmake_minimum_required(VERSION 3.16)
project(nanopb LANGUAGES C)
add_library(nanopb STATIC pb_common.c pb_decode.c pb_encode.c)
add_library(nanopb::nanopb ALIAS nanopb)
target_include_directories(nanopb PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
