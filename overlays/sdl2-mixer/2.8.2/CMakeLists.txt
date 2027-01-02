# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sdl2-mixer LANGUAGES C)
file(GLOB sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.c" "${CMAKE_CURRENT_SOURCE_DIR}/src/codecs/*.c")
add_library(sdl2-mixer STATIC ${sources})
add_library(sdl2-mixer::sdl2-mixer ALIAS sdl2-mixer)
target_include_directories(sdl2-mixer PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src" "${CMAKE_CURRENT_SOURCE_DIR}/src/codecs")
target_compile_definitions(sdl2-mixer PRIVATE MUSIC_WAV MUSIC_OGG OGG_USE_STB MUSIC_FLAC_DRFLAC MUSIC_MP3_MINIMP3)
target_link_libraries(sdl2-mixer PUBLIC SDL2::SDL2main SDL2::SDL2)
