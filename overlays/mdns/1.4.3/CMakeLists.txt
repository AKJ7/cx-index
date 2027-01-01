# Upstream's C target can't be linked by a project that is only C++.
cmake_minimum_required(VERSION 3.16)
project(mdns LANGUAGES C)
add_library(mdns INTERFACE)
add_library(mdns::mdns ALIAS mdns)
target_include_directories(mdns INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
