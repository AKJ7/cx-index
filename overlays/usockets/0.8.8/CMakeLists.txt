# Upstream has only a Makefile. This is the library without TLS.
cmake_minimum_required(VERSION 3.16)
project(usockets LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.c" "${CMAKE_CURRENT_SOURCE_DIR}/src/eventing/*.c")
add_library(usockets STATIC ${sources})
add_library(usockets::usockets ALIAS usockets)
target_include_directories(usockets PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_compile_definitions(usockets PRIVATE LIBUS_NO_SSL)
