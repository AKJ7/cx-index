# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(rapidjson LANGUAGES CXX)
add_library(rapidjson INTERFACE)
add_library(rapidjson::rapidjson ALIAS rapidjson)
target_include_directories(rapidjson INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
