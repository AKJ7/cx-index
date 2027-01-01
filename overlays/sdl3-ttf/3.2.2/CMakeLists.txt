# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sdl3-ttf LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.c")
add_library(sdl3-ttf STATIC ${sources})
add_library(sdl3-ttf::sdl3-ttf ALIAS sdl3-ttf)
target_include_directories(sdl3-ttf PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_link_libraries(sdl3-ttf PUBLIC SDL3::SDL3-static freetype)
