# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(urdfdom-headers LANGUAGES CXX)
add_library(urdfdom-headers INTERFACE)
add_library(urdfdom-headers::urdfdom-headers ALIAS urdfdom-headers)
target_include_directories(urdfdom-headers INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(urdfdom-headers INTERFACE cxx_std_14)
