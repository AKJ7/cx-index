# Upstream's target doesn't say where its generated export header is.
cmake_minimum_required(VERSION 3.16)
project(console-bridge LANGUAGES CXX)
include(GenerateExportHeader)
add_library(console-bridge STATIC src/console.cpp)
add_library(console-bridge::console-bridge ALIAS console-bridge)
target_include_directories(console-bridge PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
generate_export_header(console-bridge BASE_NAME CONSOLE_BRIDGE EXPORT_MACRO_NAME CONSOLE_BRIDGE_DLLAPI
    EXPORT_FILE_NAME "${CMAKE_CURRENT_BINARY_DIR}/include/console_bridge_export.h")
target_include_directories(console-bridge PUBLIC "${CMAKE_CURRENT_BINARY_DIR}/include")
target_compile_definitions(console-bridge PUBLIC CONSOLE_BRIDGE_STATIC_DEFINE)
