# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(unqlite LANGUAGES C)
add_library(unqlite STATIC unqlite.c)
add_library(unqlite::unqlite ALIAS unqlite)
target_include_directories(unqlite PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
