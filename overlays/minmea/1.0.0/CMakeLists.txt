# Upstream's CMake always builds its example and turns warnings into errors.
cmake_minimum_required(VERSION 3.16)
project(minmea LANGUAGES C)
add_library(minmea STATIC minmea.c)
add_library(minmea::minmea ALIAS minmea)
target_include_directories(minmea PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
if(WIN32)
    target_compile_definitions(minmea PRIVATE timegm=_mkgmtime) # as in upstream's compat/
endif()
