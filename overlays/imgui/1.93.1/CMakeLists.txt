# Upstream has no CMake project. The platform and renderer backends are for the application to compile.
cmake_minimum_required(VERSION 3.16)
project(imgui LANGUAGES CXX)
add_library(imgui STATIC imgui.cpp imgui_demo.cpp imgui_draw.cpp imgui_tables.cpp imgui_widgets.cpp)
add_library(imgui::imgui ALIAS imgui)
target_include_directories(imgui PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
