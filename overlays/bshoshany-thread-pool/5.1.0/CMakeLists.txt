# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(bshoshany-thread-pool LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(bshoshany-thread-pool INTERFACE)
add_library(bshoshany-thread-pool::bshoshany-thread-pool ALIAS bshoshany-thread-pool)
target_include_directories(bshoshany-thread-pool INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(bshoshany-thread-pool INTERFACE cxx_std_17)
target_link_libraries(bshoshany-thread-pool INTERFACE Threads::Threads)
