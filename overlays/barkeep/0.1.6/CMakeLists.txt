# Upstream has no CMake project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(barkeep LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(barkeep INTERFACE)
add_library(barkeep::barkeep ALIAS barkeep)
target_include_directories(barkeep INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(barkeep INTERFACE cxx_std_20)
if(MSVC)
    target_compile_options(barkeep INTERFACE /permissive-) # it writes `not` and `and`
endif()
target_link_libraries(barkeep INTERFACE Threads::Threads)
