# Upstream's CMake project only works as the main project.
cmake_minimum_required(VERSION 3.16)
project(bzip3 LANGUAGES C)
find_package(Threads REQUIRED)
add_library(bzip3 STATIC src/libbz3.c)
add_library(bzip3::bzip3 ALIAS bzip3)
target_include_directories(bzip3 PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_definitions(bzip3 PRIVATE VERSION="1.5.5")
target_link_libraries(bzip3 PUBLIC Threads::Threads)
