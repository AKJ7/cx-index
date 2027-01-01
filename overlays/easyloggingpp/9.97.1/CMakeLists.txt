# Upstream's CMake makes a library only for installing it.
cmake_minimum_required(VERSION 3.16)
project(easyloggingpp LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(easyloggingpp STATIC src/easylogging++.cc)
add_library(easyloggingpp::easyloggingpp ALIAS easyloggingpp)
target_include_directories(easyloggingpp PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_link_libraries(easyloggingpp PUBLIC Threads::Threads)
