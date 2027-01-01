# Upstream's target has its headers in another directory than the archive.
cmake_minimum_required(VERSION 3.16)
project(annoy LANGUAGES CXX)
add_library(annoy INTERFACE)
add_library(annoy::annoy ALIAS annoy)
target_include_directories(annoy INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/src")
