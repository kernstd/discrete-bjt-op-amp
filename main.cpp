
  #define F_CPU 16000000UL
  #include <avr/io.h>
  #include <util/delay.h>
  #include <stdint.h>
  #include "adc.h"
  #include "uart.h"
  
  int main(void) 
  {
    uart_init();
    adc_init();

    while (1)
    {
      uint16_t adc_inval = adc_read(0);                          // read input voltage on A0
      uint16_t adc_outval = adc_read(1);                         // read output voltage on A1
      uint16_t mvin = ((uint32_t)adc_inval * 5000) / 1023;         // convert corresponding adc value to voltage
      uint16_t mvout = ((uint32_t)adc_outval * 5000) / 1023;     
      

      uart_oint16u(mvin / 1000);                             // convert integer to float without using float and print voltage
      uart_ochar('.');                  
      uint16_t frac_in = mvin % 1000;   
      if (frac_in < 100) uart_ochar('0');
      if (frac_in < 10)  uart_ochar('0');
      uart_oint16u(frac_in);                                  
      uart_ostring("| ");

      uart_oint16u(mvout / 1000);        
      uart_ochar('.');                        
      uint16_t frac_out = mvout % 1000;                 
      if (frac_out < 100) uart_ochar('0');                 
      if (frac_out < 10)  uart_ochar('0');
      uart_oint16u(frac_out);                                  
      uart_ostring("\r\n");

      _delay_ms(200);
    }

    return 0;
  }
