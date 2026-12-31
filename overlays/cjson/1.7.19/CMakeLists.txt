# Upstream's targets don't say where their header is.
cmake_minimum_required(VERSION 3.16)
project(cjson LANGUAGES C)
add_library(cjson STATIC cJSON.c)
add_library(cjson::cjson ALIAS cjson)
target_include_directories(cjson PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
if(UNIX)
    target_link_libraries(cjson PUBLIC m)
endif()
