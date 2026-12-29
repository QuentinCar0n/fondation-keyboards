/*
 * The battery feeds VDDH, and a blank nRF52840 then makes only 1.8 V for the board.
 * Ask for 3.3 V once, in the chip configuration (UICR), then restart.
 * The register keeps its value until the chip is fully erased.
 *
 * SPDX-License-Identifier: MIT
 */

#include <zephyr/init.h>
#include <hal/nrf_power.h>
#include <soc.h>

static void nvmc_mode(uint32_t mode) {
    NRF_NVMC->CONFIG = mode << NVMC_CONFIG_WEN_Pos;
    while (NRF_NVMC->READY == NVMC_READY_READY_Busy) {
    }
}

static uint32_t vout_setting(void) {
    return (NRF_UICR->REGOUT0 & UICR_REGOUT0_VOUT_Msk) >> UICR_REGOUT0_VOUT_Pos;
}

static int fondation78_supply_init(void) {
    nvmc_mode(NVMC_CONFIG_WEN_Ren); /* wait until the memory can be read */

    /* Only from the erased value: flash bits cannot go back to 1 without a full erase. */
    if (nrf_power_mainregstatus_get(NRF_POWER) != NRF_POWER_MAINREGSTATUS_HIGH ||
        vout_setting() != UICR_REGOUT0_VOUT_DEFAULT) {
        return 0;
    }

    nvmc_mode(NVMC_CONFIG_WEN_Wen);
    NRF_UICR->REGOUT0 = (NRF_UICR->REGOUT0 & ~(uint32_t)UICR_REGOUT0_VOUT_Msk) |
                        (UICR_REGOUT0_VOUT_3V3 << UICR_REGOUT0_VOUT_Pos);
    while (NRF_NVMC->READY == NVMC_READY_READY_Busy) {
    }
    nvmc_mode(NVMC_CONFIG_WEN_Ren);
    /* Restart only if the write worked, or the keyboard would restart for ever. */
    if (vout_setting() == UICR_REGOUT0_VOUT_3V3) {
        NVIC_SystemReset();
    }
    return 0;
}

SYS_INIT(fondation78_supply_init, PRE_KERNEL_1, CONFIG_KERNEL_INIT_PRIORITY_DEFAULT);
