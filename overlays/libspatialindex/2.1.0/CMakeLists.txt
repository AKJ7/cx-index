# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(libspatialindex LANGUAGES CXX)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*/*.cc")
add_library(libspatialindex STATIC ${sources})
add_library(libspatialindex::libspatialindex ALIAS libspatialindex)
target_include_directories(libspatialindex PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(libspatialindex PUBLIC cxx_std_17)
