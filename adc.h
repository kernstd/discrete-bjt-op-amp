
  #pragma once
  #include <stdint.h>

  #ifdef __cplusplus
    extern "C"
    {
  #endif

  void adc_init(void);
  uint16_t adc_read(uint8_t channel);
    
  #ifdef __cplusplus
    }
  #endif