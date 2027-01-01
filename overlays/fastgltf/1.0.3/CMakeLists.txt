# Upstream's install rules refuse dependencies that are built along with it.
cmake_minimum_required(VERSION 3.16)
project(fastgltf LANGUAGES CXX)
add_library(fastgltf STATIC src/base64.cpp src/crc32.cpp src/exporter.cpp src/io.cpp src/parser.cpp src/uri.cpp src/validate.cpp)
add_library(fastgltf::fastgltf ALIAS fastgltf)
target_include_directories(fastgltf PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(fastgltf PUBLIC cxx_std_20)
target_link_libraries(fastgltf PUBLIC simdjson::simdjson simdutf::simdutf)
