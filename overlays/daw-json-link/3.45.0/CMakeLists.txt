# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(daw-json-link LANGUAGES CXX)
add_library(daw-json-link INTERFACE)
add_library(daw::daw-json-link ALIAS daw-json-link)
target_include_directories(daw-json-link INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(daw-json-link INTERFACE cxx_std_17)
target_link_libraries(daw-json-link INTERFACE daw::daw-header-libraries)
