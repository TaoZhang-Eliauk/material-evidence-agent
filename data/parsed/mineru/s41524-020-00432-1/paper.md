# Diffusion of Lithium Ions in Lithium-Argyrodite Solid-State Electrolytes from Equilibrium and Nonequilibrium Molecular Dynamics Simulations

Ardeshir Baktash† , James C. Reid† , Tanglaw Roman†,‡,§, Debra J. Searles\*†#

†Centre for Theoretical and Computational Molecular Science, Australian Institute for Bioengineering and Nanotechnology, the University of Queensland, Queensland 4072, Australia

‡School of Mathematics and Physics, The University of Queensland, Queensland 4072, Australia

§School of Physics, The University of Sydney, New South Wales 2006, Australia

#School of Chemistry and Molecular Biosciences, the University of Queensland, Queensland 4072, Australia

Email: d.bernhardt@uq.edu.au

## Abstract

The use of solid-state electrolytes to provide safer, next-generation rechargeable batteries is becoming more feasible as new materials with greater stability and higher ionic diffusion coefficients are designed. However, accurate determination of diffusion coefficients in solids is problematic and reliable calculations are highly sought-after. In this paper we compare diffusion coefficients calculated using nonequilibrium and equilibrium ab initio molecular dynamics simulations for highly diffusive solid-state electrolytes for the first time, to demonstrate the accuracy that can be obtained. Moreover, we show that ab initio nonequilibrium molecular dynamics can be used to determine diffusion coefficients when the diffusion is too slow for it to be feasible to obtain them using ab initio equilibrium

simulations. Thereby, using ab initio nonequilibrium molecular dynamics simulations we are able to obtain accurate estimates of the diffusion coefficients of Li ions in $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ and $\mathrm { L i } _ { 5 } \mathrm { P S } _ { 4 } \mathrm { C l } _ { 2 }$ , two promising electrolytes for all-solid-state batteries. Furthermore, these calculations show that the diffusion coefficient of lithium ions in $\mathrm { L i } _ { 5 } \mathrm { P S } _ { 4 } \mathrm { C l } _ { 2 }$ is higher than many other potential all-solid-state electrolytes, making it promising for future technologies. The reasons for variation in conductivities determined using computational and experimental methods are also discussed. It is demonstrated that small degrees of disorder and vacancies can result in orders of magnitude differences in diffusivities of Li ions in $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ , and these factors are likely to contribute to inconsistencies observed in experimentally reported values. Notably, the introduction of Li-vacancies and disorder can enhance the ionic conductivity of $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$

## Keywords

solid-state electrolyte, ionic conductivity, equilibrium molecular dynamics, nonequilibrium molecular dynamics, argyrodite structure

## 1. Introduction

Finding new materials for use in technologies for energy production and storage is one of the challenges that scientists are facing today. In 1991 Sony corporation introduced the first commercial Li-ion batteries as a power source. 1 Since then much research has been carried out to improve the performance and quality of Li-ion batteries. 2-3 Compared to other energy storage materials, Li-ion batteries have shown advantages such as higher energy density and longer life-times. 2, 4 However, after almost three decades of using these batteries, they still have a critical safety problem that is partly due to of the use of organic liquid electrolytes. The flammability and low thermal stability of liquid electrolytes mean batteries with liquid electrolytes can leak or ignite if they become overheated. 5-6 Due to current and future applications of rechargeable batteries in products such as cell phones, laptops, energy storage for short-haul airplanes and electric vehicles, it is very important for industries to find a safe replacement.

In recent years, the all-solid-state battery (ASSB) has been introduced. This type of battery works in the same way as traditional Li-ion batteries, with the most significant difference being in their electrolytes. Instead of a flammable liquid electrolytes, ASSBs have inorganic solid electrolytes with higher thermal stabilities. 7-8 Compared with liquid and polymer electrolytes, ASSBs are safer, lighter, have higher energy density, and are more durable. 9-11 Also, many solid electrolytes are suitable for use in combination with cathode materials with higher potential capacities because of their large window of electrochemical stability. 12

A solid-state electrolyte that is comparable with its liquid counterpart in terms of performance should be able to conduct lithium ions from the cathode material to the anode material efficiently. In order to achieve this, the ionic conductivity of the electrolyte should be higher than approximately 10-3 S cm-1 at room temperature. 13

Determination of the conductivity of solid-state electrolytes is complicated in experiments due to the challenges in reproducible synthesis of the materials and the sensitivity of the conductivity on structure. Computational methods provide a resource that can be used to determine conductivity and its dependence on structure and composition of the crystalline materials. In computations, these parameters can be precisely controlled, unlike experimental studies where impurities and defects can be present, which are sensitive to the synthetic conditions and difficult to characterize. However, because of the relatively low conductivity of solid-state electrolyte materials (usually lower than $1 0 ^ { - 3 } \ \mathrm { S \ c m ^ { - 1 } ) }$ , in most cases it is very computationally expensive, and sometimes impossible, to directly calculate an accurate value for conductivity of the materials at room temperature using ab initio molecular dynamics simulations. 14 One way to solve this problem is to calculate the diffusion coefficient at high