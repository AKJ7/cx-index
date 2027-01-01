# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(sdl3-net LANGUAGES C)
add_library(sdl3-net STATIC src/SDL_net.c)
add_library(sdl3-net::sdl3-net ALIAS sdl3-net)
target_include_directories(sdl3-net PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(sdl3-net PUBLIC SDL3::SDL3-static $<$<PLATFORM_ID:Windows>:iphlpapi> $<$<PLATFORM_ID:Windows>:ws2_32>)
