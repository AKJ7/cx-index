# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(cpp-jwt LANGUAGES CXX)
add_library(cpp-jwt INTERFACE)
add_library(cpp-jwt::cpp-jwt ALIAS cpp-jwt)
target_include_directories(cpp-jwt INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(cpp-jwt INTERFACE cxx_std_14)
target_link_libraries(cpp-jwt INTERFACE OpenSSL::SSL OpenSSL::Crypto nlohmann_json::nlohmann_json)
