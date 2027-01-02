# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sdl2-image LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/IMG*.c")
add_library(sdl2-image STATIC ${sources})
add_library(sdl2-image::sdl2-image ALIAS sdl2-image)
target_include_directories(sdl2-image PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
# The common backend: else macOS leaves GIF, TGA and TIFF to IMG_ImageIO.m, which isn't built here.
target_compile_definitions(sdl2-image PRIVATE SDL_IMAGE_USE_COMMON_BACKEND USE_STBIMAGE LOAD_BMP LOAD_GIF LOAD_JPG LOAD_LBM LOAD_PCX LOAD_PNG LOAD_PNM LOAD_QOI LOAD_SVG LOAD_TGA LOAD_XCF LOAD_XPM LOAD_XV)
target_link_libraries(sdl2-image PUBLIC SDL2::SDL2main SDL2::SDL2)
