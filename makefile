PORT = /dev/cu.usbmodem101
MCU = atmega2560

all:
	avr-g++ -Os -DF_CPU=16000000UL -mmcu=$(MCU) main.cpp adc.c uart.c -o main.elf
	avr-objcopy -O ihex -R .eeprom main.elf main.hex

flash: all
	avrdude -v -p $(MCU) -c wiring -P $(PORT) -b 115200 -D -U flash:w:main.hex:i
