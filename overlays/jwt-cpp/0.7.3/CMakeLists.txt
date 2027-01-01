# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(jwt-cpp LANGUAGES CXX)
add_library(jwt-cpp INTERFACE)
add_library(jwt-cpp::jwt-cpp ALIAS jwt-cpp)
target_include_directories(jwt-cpp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(jwt-cpp INTERFACE cxx_std_11)
target_link_libraries(jwt-cpp INTERFACE OpenSSL::SSL OpenSSL::Crypto)
