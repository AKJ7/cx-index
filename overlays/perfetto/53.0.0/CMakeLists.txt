# Upstream builds with GN; this is its amalgamated client library.
cmake_minimum_required(VERSION 3.16)
project(perfetto LANGUAGES CXX)
find_package(Threads REQUIRED)
add_library(perfetto STATIC sdk/perfetto.cc)
add_library(perfetto::perfetto ALIAS perfetto)
target_include_directories(perfetto PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/sdk")
target_compile_features(perfetto PUBLIC cxx_std_17)
target_link_libraries(perfetto PUBLIC Threads::Threads $<$<PLATFORM_ID:Android>:log> $<$<PLATFORM_ID:Windows>:ws2_32>)
