# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's. This library is headers only.
cmake_minimum_required(VERSION 3.16)
project(json-dto LANGUAGES CXX)
add_library(json-dto INTERFACE)
add_library(json-dto::json-dto ALIAS json-dto)
target_include_directories(json-dto INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/dev")
target_compile_features(json-dto INTERFACE cxx_std_17)
target_link_libraries(json-dto INTERFACE rapidjson::rapidjson)
