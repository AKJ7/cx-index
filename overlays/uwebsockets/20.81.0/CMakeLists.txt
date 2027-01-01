# Upstream has only a Makefile; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(uwebsockets LANGUAGES CXX)
add_library(uwebsockets INTERFACE)
add_library(uwebsockets::uwebsockets ALIAS uwebsockets)
target_include_directories(uwebsockets INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_compile_features(uwebsockets INTERFACE cxx_std_20)
target_link_libraries(uwebsockets INTERFACE usockets::usockets ZLIB::ZLIB)
