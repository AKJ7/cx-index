# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sqlite-orm LANGUAGES CXX)
add_library(sqlite-orm INTERFACE)
add_library(sqlite-orm::sqlite-orm ALIAS sqlite-orm)
target_include_directories(sqlite-orm INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(sqlite-orm INTERFACE cxx_std_17)
target_link_libraries(sqlite-orm INTERFACE sqlite3::sqlite3)
