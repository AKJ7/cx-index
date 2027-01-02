# Upstream has only Autotools and project files. Linux uses netlink instead of udev for hotplugging.
cmake_minimum_required(VERSION 3.16)
project(libusb LANGUAGES C)
find_package(Threads REQUIRED)
set(dir "${CMAKE_CURRENT_SOURCE_DIR}/libusb")
add_library(libusb STATIC ${dir}/core.c ${dir}/descriptor.c ${dir}/hotplug.c ${dir}/io.c ${dir}/strerror.c ${dir}/sync.c)
add_library(libusb::libusb ALIAS libusb)
target_include_directories(libusb PUBLIC ${dir} PRIVATE ${dir}/os)
target_link_libraries(libusb PUBLIC Threads::Threads)
if(WIN32)
    target_sources(libusb PRIVATE ${dir}/os/events_windows.c ${dir}/os/threads_windows.c ${dir}/os/windows_common.c
        ${dir}/os/windows_hotplug.c ${dir}/os/windows_usbdk.c ${dir}/os/windows_winusb.c)
    target_include_directories(libusb PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/msvc")
    target_compile_definitions(libusb PRIVATE LIBUSB_WINDOWS_HOTPLUG)
    target_link_libraries(libusb PUBLIC user32)
elseif(APPLE)
    target_sources(libusb PRIVATE ${dir}/os/events_posix.c ${dir}/os/threads_posix.c ${dir}/os/darwin_usb.c)
    target_include_directories(libusb PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/Xcode")
    target_link_libraries(libusb PUBLIC "-framework CoreFoundation" "-framework IOKit" "-framework Security")
else()
    file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/config.h" "#define _GNU_SOURCE 1
#define DEFAULT_VISIBILITY __attribute__((visibility(\"default\")))
#define ENABLE_LOGGING 1
#define HAVE_ASM_TYPES_H 1
#define HAVE_CLOCK_GETTIME 1
#define HAVE_NFDS_T 1
#define HAVE_PTHREAD_CONDATTR_SETCLOCK 1
#define HAVE_SYS_TIME_H 1
#define HAVE_TIMERFD 1
#define PLATFORM_POSIX 1
#define PRINTF_FORMAT(a, b) __attribute__((__format__(__printf__, a, b)))
")
    target_sources(libusb PRIVATE ${dir}/os/events_posix.c ${dir}/os/threads_posix.c ${dir}/os/linux_usbfs.c
        ${dir}/os/linux_netlink.c)
    target_include_directories(libusb PRIVATE "${CMAKE_CURRENT_BINARY_DIR}")
endif()
