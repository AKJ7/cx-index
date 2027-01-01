# Upstream's target doesn't say where its headers are. This is the runtime library; the schema compiler isn't built.
cmake_minimum_required(VERSION 3.16)
project(flatcc LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/runtime/*.c")
add_library(flatcc STATIC ${sources})
add_library(flatcc::flatcc ALIAS flatcc)
target_include_directories(flatcc PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
