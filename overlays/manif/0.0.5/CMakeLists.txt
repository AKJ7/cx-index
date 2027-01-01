# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(manif LANGUAGES CXX)
add_library(manif INTERFACE)
add_library(manif::manif ALIAS manif)
target_include_directories(manif INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(manif INTERFACE cxx_std_11)
target_link_libraries(manif INTERFACE Eigen3::Eigen tl::optional)
