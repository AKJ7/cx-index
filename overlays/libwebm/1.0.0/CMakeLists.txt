# Upstream's target doesn't say where its headers are.
cmake_minimum_required(VERSION 3.16)
project(libwebm LANGUAGES CXX)
add_library(libwebm STATIC mkvmuxer/mkvmuxer.cc mkvmuxer/mkvmuxerutil.cc mkvmuxer/mkvwriter.cc mkvparser/mkvparser.cc mkvparser/mkvreader.cc)
add_library(libwebm::libwebm ALIAS libwebm)
target_include_directories(libwebm PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_features(libwebm PUBLIC cxx_std_11)
