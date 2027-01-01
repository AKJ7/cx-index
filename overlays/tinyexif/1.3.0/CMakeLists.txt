# Upstream's CMake looks for TinyXML-2 with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(tinyexif LANGUAGES CXX)
add_library(tinyexif STATIC TinyEXIF.cpp)
add_library(tinyexif::tinyexif ALIAS tinyexif)
target_include_directories(tinyexif PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(tinyexif PUBLIC cxx_std_11)
target_link_libraries(tinyexif PUBLIC tinyxml2::tinyxml2)
