# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sqlpp11 LANGUAGES CXX)
add_library(sqlpp11 INTERFACE)
add_library(sqlpp11::sqlpp11 ALIAS sqlpp11)
target_include_directories(sqlpp11 INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(sqlpp11 INTERFACE cxx_std_14)
target_link_libraries(sqlpp11 INTERFACE date::date)
