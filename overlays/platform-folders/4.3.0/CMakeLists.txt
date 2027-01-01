# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(platform-folders LANGUAGES CXX)
add_library(platform-folders STATIC sago/platform_folders.cpp)
add_library(platform-folders::platform-folders ALIAS platform-folders)
target_include_directories(platform-folders PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
