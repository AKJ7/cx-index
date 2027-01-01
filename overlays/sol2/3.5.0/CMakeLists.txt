# Upstream's target doesn't link Lua, whose headers it needs.
cmake_minimum_required(VERSION 3.16)
project(sol2 LANGUAGES CXX)
add_library(sol2 INTERFACE)
add_library(sol2::sol2 ALIAS sol2)
target_include_directories(sol2 INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_features(sol2 INTERFACE cxx_std_17)
target_link_libraries(sol2 INTERFACE lua::lua)
