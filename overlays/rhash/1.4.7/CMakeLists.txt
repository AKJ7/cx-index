# Upstream has only a configure script of its own.
cmake_minimum_required(VERSION 3.16)
project(rhash LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/librhash/*.c")
list(FILTER sources EXCLUDE REGEX "test_[a-z]+\\.c$")
add_library(rhash STATIC ${sources})
add_library(rhash::rhash ALIAS rhash)
target_include_directories(rhash PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/librhash")
target_compile_definitions(rhash PRIVATE RHASH_XVERSION=0x01040700)
