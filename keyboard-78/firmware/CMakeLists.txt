# SPDX-License-Identifier: MIT
if(CONFIG_FONDATION_DIAL_AS5600 OR CONFIG_FONDATION_BATTERY_TYPE)
  zephyr_library()
  zephyr_library_include_directories(${CMAKE_SOURCE_DIR}/include)
  zephyr_library_sources_ifdef(CONFIG_FONDATION_DIAL_AS5600
    drivers/dial/dial_as5600.c drivers/dial/dial_logic.c)
  zephyr_library_sources_ifdef(CONFIG_FONDATION_BATTERY_TYPE src/behavior_battery_type.c)
endif()
