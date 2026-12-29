# SPDX-License-Identifier: MIT
# The nRF52840 device tree of Zephyr has nodes that share an address. Not our error.
list(APPEND EXTRA_DTC_FLAGS "-Wno-unique_unit_address_if_enabled")
