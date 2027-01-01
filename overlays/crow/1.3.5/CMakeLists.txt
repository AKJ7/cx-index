# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(crow LANGUAGES CXX)
add_library(crow INTERFACE)
add_library(crow::crow ALIAS crow)
target_include_directories(crow INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(crow INTERFACE cxx_std_17)
target_link_libraries(crow INTERFACE asio::asio)
