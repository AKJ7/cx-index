# Upstream's target has its own copies of its dependencies.
cmake_minimum_required(VERSION 3.16)
project(structopt LANGUAGES CXX)
add_library(structopt INTERFACE)
add_library(structopt::structopt ALIAS structopt)
target_include_directories(structopt INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(structopt INTERFACE cxx_std_17)
target_link_libraries(structopt INTERFACE magic_enum::magic_enum visit-struct::visit-struct)
