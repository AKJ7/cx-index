# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(luabridge LANGUAGES CXX)
add_library(luabridge INTERFACE)
add_library(luabridge::luabridge ALIAS luabridge)
target_include_directories(luabridge INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/Source")
target_compile_features(luabridge INTERFACE cxx_std_11)
target_link_libraries(luabridge INTERFACE lua::lua)
