# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(imguizmo LANGUAGES CXX)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.cpp")
add_library(imguizmo STATIC ${sources})
add_library(imguizmo::imguizmo ALIAS imguizmo)
target_include_directories(imguizmo PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_link_libraries(imguizmo PUBLIC imgui::imgui)
