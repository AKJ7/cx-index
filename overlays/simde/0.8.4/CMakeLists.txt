# Upstream builds with Meson; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(simde LANGUAGES C)
add_library(simde INTERFACE)
add_library(simde::simde ALIAS simde)
target_include_directories(simde INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
