# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(lerc LANGUAGES CXX)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/LercLib/*.cpp" "${CMAKE_CURRENT_SOURCE_DIR}/src/LercLib/Lerc1Decode/*.cpp")
add_library(lerc STATIC ${sources})
add_library(lerc::lerc ALIAS lerc)
target_include_directories(lerc PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src/LercLib/include")
target_compile_features(lerc PUBLIC cxx_std_17)
target_compile_definitions(lerc PUBLIC LERC_STATIC)
