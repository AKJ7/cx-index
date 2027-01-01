# Upstream's top project is only for its own development.
cmake_minimum_required(VERSION 3.25)
project(mp-units-top LANGUAGES CXX)
# Its test for std::format uses the standard that is set here.
set(CMAKE_CXX_STANDARD 23)
add_subdirectory(src)
