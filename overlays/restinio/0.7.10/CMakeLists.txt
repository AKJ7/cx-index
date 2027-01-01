# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(restinio LANGUAGES CXX)
add_library(restinio INTERFACE)
add_library(restinio::restinio ALIAS restinio)
target_include_directories(restinio INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/dev")
target_compile_features(restinio INTERFACE cxx_std_17)
target_compile_definitions(restinio INTERFACE RESTINIO_USE_LLHTTP)
target_link_libraries(restinio INTERFACE asio::asio fmt::fmt llhttp::llhttp nonstd::expected-lite)
