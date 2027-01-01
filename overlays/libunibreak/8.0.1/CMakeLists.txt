# Upstream doesn't build with CMake.
cmake_minimum_required(VERSION 3.16)
project(libunibreak LANGUAGES C)
add_library(libunibreak STATIC src/unibreakbase.c src/unibreakdef.c src/linebreak.c src/linebreakdata.c src/linebreakdef.c src/eastasianwidthdef.c src/emojidef.c src/graphemebreak.c src/wordbreak.c)
add_library(libunibreak::libunibreak ALIAS libunibreak)
target_include_directories(libunibreak PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src")
