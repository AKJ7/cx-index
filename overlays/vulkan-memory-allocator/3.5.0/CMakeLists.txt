# Upstream's target doesn't link the Vulkan headers it includes.
cmake_minimum_required(VERSION 3.16)
project(vulkan-memory-allocator LANGUAGES CXX)
add_library(vulkan-memory-allocator INTERFACE)
add_library(vulkan-memory-allocator::vulkan-memory-allocator ALIAS vulkan-memory-allocator)
target_include_directories(vulkan-memory-allocator INTERFACE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(vulkan-memory-allocator INTERFACE Vulkan::Headers)
