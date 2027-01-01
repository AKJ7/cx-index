# Upstream's CMake project only works as the main project.
cmake_minimum_required(VERSION 3.16)
project(iniparser LANGUAGES C)
file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/include/version.h" "#define INIPARSER_VERSION \"4.3.2\"\n")
add_library(iniparser STATIC src/iniparser.c src/dictionary.c)
add_library(iniparser::iniparser ALIAS iniparser)
target_include_directories(iniparser PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_include_directories(iniparser PUBLIC "${CMAKE_CURRENT_BINARY_DIR}/include")
