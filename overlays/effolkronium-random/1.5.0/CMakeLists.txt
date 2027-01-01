# Upstream's CMake project only works as the main project; this library is headers only.
cmake_minimum_required(VERSION 3.16)
project(effolkronium-random LANGUAGES CXX)
add_library(effolkronium-random INTERFACE)
add_library(effolkronium-random::effolkronium-random ALIAS effolkronium-random)
target_include_directories(effolkronium-random INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(effolkronium-random INTERFACE cxx_std_11)
