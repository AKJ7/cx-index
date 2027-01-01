# Upstream's project refuses CMAKE_CXX_EXTENSIONS=OFF, and it tests its value instead of the compiler's.
cmake_minimum_required(VERSION 3.16)
project(capnproto-top LANGUAGES CXX)
unset(CMAKE_CXX_EXTENSIONS)
add_subdirectory(c++)
