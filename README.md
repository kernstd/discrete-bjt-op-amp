# Discrete BJT Op-Amp

A 7 transistor discrete op-amp built from scratch, analyzed using ATmega2560 C, and plotted in Python

## Circuit Architecture
1. Q1, Q2, Q3, Q4, Q7 = NPN PN2222, Q5 & Q6 = PNP 2N2907
2. Differential Input Pair (Q1, Q2, R1, Pot): Converts the voltage difference between the non-inverting (+, Q1 Base -> 1k base-current limiting R1 -> 10k Potentiometer) and inverting (-, Q2 Base) inputs into a differential current split
3. Tail Current Mirror (Q3, Q4, R2): With reference-current setting R2 (4.7k) setting I_ref, the mirror absorbs common-mode voltage swings to resist changes in current keeping it constant (as long as output voltage stays in active region), outputs to the emitters of Q1 & Q2
4. Load Current Mirror (Q5 & Q6): Similar to tail mirror, cancels common noise and resists differential changes in Q1 & Q2 collector current creating large voltage swings and forces it to Q7 base
5. Emitter Follower Output (Q7, R3): With emitter bias resistor R3 (2.2k), the emitter follower buffers the voltage swings from the gain stages, providing low output impedance and high current gain to drive external loads and the feedback network (feeds a portion of the output signal back to Q2 Base, trading the massive open-loop gain for precise stable gain) without dragging down the voltage

## Configurations & Schematics

| 1x Unity-Gain Amplifier  | 2x Non-Inverting Amplifier | Emitter Follower |
| :---: | :---: | :---: |
| ![1x Amplifier Schematic](assets/schematic_1x.png) | ![2x Amplifier Schematic](assets/schematic_2x.png) | ![Emitter-Follower Schematic](assets/schematic_emitter_follower.png) |
| ![1x Breadboard](assets/breadboard_1x_labeled.png) | ![2x Breadboard](assets/breadboard_2x.png) | ![EF Breadboard](assets/breadboard_emitter_follower.png) |

## Data Plot
![Discrete 7 BJT Op-Amp Plot](assets/opamp_plot.png)

## Calibration & Takeaways
- Elimination of V_be Diode Drop: The emitter follower has a constant ~0.6V base-emitter offset. Wrapping Q7 inside the op-amp's negative feedback loop eliminates this offset.
- Closed-Loop Gain Amplification: Configuring R4 = R5 = 10kΩ produces linear 2x voltage amplification across the active common-mode range.
- Single-Supply Output Headroom: Both closed-loop configurations max out at ~4.4V, matching the theoretical upper saturation ceiling of an NPN emitter-follower output stage.
- Single-Supply Testing: In the first test with a standalone differential pair and an added potentiometer to control Q2 Base, a voltage divider at each base was needed to hold them steady at 2.5V, where 5V = VCC, 2.5V = 0, and 0V = -VCC 
