# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(liblinear LANGUAGES C CXX)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/blas/*.c")
add_library(liblinear STATIC linear.cpp newton.cpp ${sources})
add_library(liblinear::liblinear ALIAS liblinear)
target_include_directories(liblinear PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
