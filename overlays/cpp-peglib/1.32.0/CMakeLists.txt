# Upstream's CMake downloads GoogleTest; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(cpp-peglib LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(cpp-peglib INTERFACE)
add_library(cpp-peglib::cpp-peglib ALIAS cpp-peglib)
target_include_directories(cpp-peglib INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(cpp-peglib INTERFACE cxx_std_17)
if(MSVC)
    # As in upstream's CMake: without the first, the header takes MSVC for an old compiler.
    target_compile_options(cpp-peglib INTERFACE /Zc:__cplusplus /utf-8)
endif()
target_link_libraries(cpp-peglib INTERFACE Threads::Threads)
