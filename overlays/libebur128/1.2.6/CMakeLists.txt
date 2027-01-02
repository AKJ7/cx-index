# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(libebur128 LANGUAGES C)
add_library(libebur128 STATIC ebur128/ebur128.c)
add_library(libebur128::libebur128 ALIAS libebur128)
target_include_directories(libebur128 PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/ebur128" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/ebur128/queue")
target_compile_definitions(libebur128 PRIVATE _USE_MATH_DEFINES) # M_PI with MSVC
if(UNIX)
    target_link_libraries(libebur128 PUBLIC m)
endif()
