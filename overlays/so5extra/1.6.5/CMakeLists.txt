# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(so5extra LANGUAGES CXX)
add_library(so5extra INTERFACE)
add_library(so5extra::so5extra ALIAS so5extra)
target_include_directories(so5extra INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/dev")
target_compile_features(so5extra INTERFACE cxx_std_17)
target_link_libraries(so5extra INTERFACE sobjectizer::StaticLib asio::asio)
