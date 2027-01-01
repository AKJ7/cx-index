# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(daw-utf-range LANGUAGES CXX)
add_library(daw-utf-range INTERFACE)
add_library(daw::daw-utf-range ALIAS daw-utf-range)
target_include_directories(daw-utf-range INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(daw-utf-range INTERFACE cxx_std_17)
target_link_libraries(daw-utf-range INTERFACE daw::daw-header-libraries)
