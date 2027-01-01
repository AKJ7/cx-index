# Upstream has no CMake target that an application could use; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(libpopcnt LANGUAGES C)
add_library(libpopcnt INTERFACE)
add_library(libpopcnt::libpopcnt ALIAS libpopcnt)
target_include_directories(libpopcnt INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}")
