# Upstream's install rules refuse dependencies that are built along with it.
cmake_minimum_required(VERSION 3.16)
project(libenvpp LANGUAGES CXX)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/source/*.cpp")
add_library(libenvpp STATIC ${sources})
add_library(libenvpp::libenvpp ALIAS libenvpp)
target_include_directories(libenvpp PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(libenvpp PUBLIC cxx_std_17)
target_link_libraries(libenvpp PUBLIC fmt::fmt)
