# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(libsvm LANGUAGES CXX)
add_library(libsvm STATIC svm.cpp)
add_library(libsvm::libsvm ALIAS libsvm)
target_include_directories(libsvm PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
