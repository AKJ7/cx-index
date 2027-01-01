# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(nayuki-qr-code-generator LANGUAGES CXX)
add_library(nayuki-qr-code-generator STATIC cpp/qrcodegen.cpp)
add_library(nayuki-qr-code-generator::nayuki-qr-code-generator ALIAS nayuki-qr-code-generator)
target_include_directories(nayuki-qr-code-generator PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/cpp")
