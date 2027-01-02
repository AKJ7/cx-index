# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sdl3-image LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/IMG*.c")
add_library(sdl3-image STATIC src/xmlman.c ${sources})
add_library(sdl3-image::sdl3-image ALIAS sdl3-image)
target_include_directories(sdl3-image PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
# The common backend: else macOS leaves GIF, TGA and TIFF to IMG_ImageIO.m, which isn't built here.
target_compile_definitions(sdl3-image PRIVATE SDL_IMAGE_USE_COMMON_BACKEND USE_STBIMAGE SDL_BUILD_MAJOR_VERSION=3 SDL_BUILD_MINOR_VERSION=4 SDL_BUILD_MICRO_VERSION=10 SAVE_BMP SAVE_GIF SAVE_JPG SAVE_PNG SAVE_TGA LOAD_ANI LOAD_BMP LOAD_GIF LOAD_JPG LOAD_LBM LOAD_PCX LOAD_PNG LOAD_PNM LOAD_QOI LOAD_SVG LOAD_TGA LOAD_XCF LOAD_XPM LOAD_XV)
target_link_libraries(sdl3-image PUBLIC SDL3::SDL3-static)
