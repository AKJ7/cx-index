# Upstream's CMake looks for SDL2 and FreeType with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sdl2-ttf LANGUAGES C)
add_library(sdl2-ttf STATIC SDL_ttf.c)
add_library(sdl2-ttf::sdl2-ttf ALIAS sdl2-ttf)
target_include_directories(sdl2-ttf PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_definitions(sdl2-ttf PRIVATE TTF_USE_HARFBUZZ=0)
target_link_libraries(sdl2-ttf PUBLIC SDL2::SDL2main SDL2::SDL2 freetype)
