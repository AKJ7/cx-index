# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(kaitai-struct-cpp-stl-runtime LANGUAGES CXX)
add_library(kaitai-struct-cpp-stl-runtime STATIC kaitai/kaitaistream.cpp)
add_library(kaitai-struct-cpp-stl-runtime::kaitai-struct-cpp-stl-runtime ALIAS kaitai-struct-cpp-stl-runtime)
target_include_directories(kaitai-struct-cpp-stl-runtime PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_definitions(kaitai-struct-cpp-stl-runtime PUBLIC KS_STR_ENCODING_NONE KS_ZLIB)
target_link_libraries(kaitai-struct-cpp-stl-runtime PUBLIC ZLIB::ZLIB)
