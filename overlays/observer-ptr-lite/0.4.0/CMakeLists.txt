# Apple's <experimental/memory> has no observer_ptr, but the header takes it for the one that has. Headers only.
cmake_minimum_required(VERSION 3.16)
project(observer-ptr-lite LANGUAGES CXX)
add_library(observer-ptr-lite INTERFACE)
add_library(nonstd::observer-ptr-lite ALIAS observer-ptr-lite)
target_include_directories(observer-ptr-lite INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
if(APPLE)
    target_compile_definitions(observer-ptr-lite INTERFACE nsop_CONFIG_SELECT_OBSERVER_PTR=nsop_OBSERVER_PTR_NONSTD)
endif()
