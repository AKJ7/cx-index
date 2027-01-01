# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(argon2 LANGUAGES C)
find_package(Threads REQUIRED)
add_library(argon2 STATIC src/argon2.c src/core.c src/encoding.c src/ref.c src/thread.c src/blake2/blake2b.c)
add_library(argon2::argon2 ALIAS argon2)
target_include_directories(argon2 PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_link_libraries(argon2 PUBLIC Threads::Threads)
