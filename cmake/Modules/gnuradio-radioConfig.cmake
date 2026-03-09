find_package(PkgConfig)

PKG_CHECK_MODULES(PC_GR_RADIO gnuradio-radio)

FIND_PATH(
    GR_RADIO_INCLUDE_DIRS
    NAMES gnuradio/radio/api.h
    HINTS $ENV{RADIO_DIR}/include
        ${PC_RADIO_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GR_RADIO_LIBRARIES
    NAMES gnuradio-radio
    HINTS $ENV{RADIO_DIR}/lib
        ${PC_RADIO_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/gnuradio-radioTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GR_RADIO DEFAULT_MSG GR_RADIO_LIBRARIES GR_RADIO_INCLUDE_DIRS)
MARK_AS_ADVANCED(GR_RADIO_LIBRARIES GR_RADIO_INCLUDE_DIRS)
