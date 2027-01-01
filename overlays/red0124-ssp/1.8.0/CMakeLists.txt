# Upstream's CMake downloads fast_float instead of using the index's.
cmake_minimum_required(VERSION 3.16)
project(red0124-ssp LANGUAGES CXX)
add_library(red0124-ssp INTERFACE)
add_library(red0124-ssp::red0124-ssp ALIAS red0124-ssp)
target_include_directories(red0124-ssp INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(red0124-ssp INTERFACE cxx_std_17)
target_link_libraries(red0124-ssp INTERFACE FastFloat::fast_float)
