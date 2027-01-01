# Upstream's target has its own copy of nlohmann-json instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(json-rpc-cxx LANGUAGES CXX)
add_library(json-rpc-cxx INTERFACE)
add_library(json-rpc-cxx::json-rpc-cxx ALIAS json-rpc-cxx)
target_include_directories(json-rpc-cxx INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(json-rpc-cxx INTERFACE cxx_std_11)
target_link_libraries(json-rpc-cxx INTERFACE nlohmann_json::nlohmann_json)
