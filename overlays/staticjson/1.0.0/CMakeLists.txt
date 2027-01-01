# Upstream's CMake project only works as the main project.
cmake_minimum_required(VERSION 3.16)
project(staticjson LANGUAGES CXX)
add_library(staticjson STATIC src/staticjson.cpp)
add_library(staticjson::staticjson ALIAS staticjson)
target_include_directories(staticjson PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(staticjson PUBLIC cxx_std_11)
target_link_libraries(staticjson PUBLIC rapidjson::rapidjson)
