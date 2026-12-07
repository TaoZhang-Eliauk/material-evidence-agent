computational time and supercell sizes considered, and the inherent error propagation when extrapolating the data for materials with low conductivity. It is clear that for this system, the low jump frequency of Li ions in $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ at room temperature $( \sim 1 0 ^ { 9 } \ s ^ { - 1 }$ according to ref.28) requires extrapolation of the higher temperature to predict the conductivity at lower temperatures and use of NEMD.

The experimental results differ by a factor of two, and it was proposed in the literature that this could be due to the annealing temperature of the samples which causes different degrees of Cl and S disorder, 47 the level of the crystallinity, 24, 48 existence of extra chlorine in the synthesized structure, Li vacancy in the structure, 48 and existence of impurities44 of the synthesized samples. The effects of some of these factors are considered in the sections below.

## 3.3.2. S-Cl disorder in Li6PS5Cl

It has been proposed that the high conductivity of $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ observed in some experiments could be due to disorder of Cl and S atoms. 28, 44, 48 To test and understand this, we consider a model of the structure with disorder, based on the experimentally observed structure. In the structure, 25% of the Cl ions that are occupying 4a sites in $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ are exchanged with S2 ions which are occupying 4c sites. Data from EMD simulations were then used to determine the conductivity of the disordered structure at 600 K and 800 K. The results are shown in figure 7 as filled blue squares (the error bars are smaller than the symbols). Assuming Arrhenius behavior, the results are extrapolated to lower temperatures as shown by the blue lines in figure 7. Experimental results for the conductivity of the disordered structure are shown in figure 7 as squares and triangles24, 44-45, 47 and a reported computational value26 is shown as a plus sign (+). Considering the error bars, our calculated value for the conductivity of disordered structure agrees with the recent experimental reports of Yu et al. 44 According to our results, the conductivity of the disordered structure is approximately two orders of magnitude higher than the pure structure. Therefore it is clear that this apparently small change in the structure which involves swapping 4 of the 104 atoms, results in a very significant change in the conductivity. This indicates that slight defects in the pure crystal could lead to very different experimental conductivities.

The diffusion pathways of the Li ions in the ordered and disordered structures at 600 K were also determined using EMD simulations and are shown in figure 8. Comparing the pathways, it is apparent that introducing disorder by swapping the positions of Cl and S ions significantly changes the motion of the Li ions. As seen in figure 8 (a) and (b), in the pure systems Li ions move inside the octahedral cages formed by the $\mathrm { P S } _ { 4 } { } ^ { 3 - }$ (see figure 1) and the absence of pathways between the cages indicate that the energy barrier for diffusion out of the cages is high compared to the thermal energy available, and consequently the ionic conductivity of the pure crystal is too low to be determined from these EMD simulations. However, in the disordered structure a channel between the cages is evident in the right half of the structure (where the ions are swapped) in figures 8 (c) and (d). This indicates that in the direction of the new channel, the barrier energy for Li ion diffusion to the other cages is much smaller than it was in the pure structure and Li ions move in the disordered part of the structure relatively easily. The presence of a channel with a lower energy barrier explains the increase in the ionic conductivity of the disordered $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ . Also, variation in the concentration of S2-Cl disorder and dispersion of the disordered sites could explain the different experimentally reported conductivities.

Swaped S and Cl atoms

<!-- image-->  
Figure 8. Different views of Li trajectories in (a), (b) pure and (c),(d) S-Cl disordered $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ at 600 K monitored for 50 ps. The violet, yellow, light purple and green atoms are lithium, sulfur, chlorine and phosphorus, respectively. The small violet dots show the diffusion pathways of the lithium ions. The boxes show one simulation supercell.

## 3.3.3. Effect of Li vacancies in S-Cl disordered Li6PS5Cl

It has been proposed that Li vacancies can be present in samples of L $\mathrm { i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ which would be expected to increase their Li ion conductivity. 48 In a study considering this, 48 the experimentally synthesized sample was suggested to have experimental formula $\mathrm { L i } _ { 5 . 6 } \mathrm { P S } _ { 4 . 8 } \mathrm { C l } _ { 1 . 2 }$ after annealing. We note that the charges are not balanced in the proposed empirical formula, $\mathrm { L i } _ { 5 . 6 } \mathrm { P S } _ { 4 . 8 } \mathrm { C l } _ { 1 . 2 }$ . However, a similar formula with charge balance is $\mathrm { L i } _ { 5 . 8 } \mathrm { P S } _ { 4 . 8 } \mathrm { C l } _ { 1 . 2 }$ . To study the effect of the combination of a Li-vacancy, extra Cl ions and fewer S2 $\mathrm { i o n s ^ { 4 7 } }$ on the ion conductivity of the $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ , we remove two Li ions from the $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ supercell (8 unit cells) and replace two S2 ions with Cl ions49 giving a new structure of $\mathrm { L i } _ { 5 . 7 5 } \mathrm { P S } _ { 4 . 7 5 } \mathrm { C l } _ { 1 . 2 5 }$ , which is similar to the empirical formula given in the literature $( \mathrm { L i } _ { 5 . 8 } \mathrm { P S } _ { 4 . 8 } \mathrm { C l } _ { 1 . 2 } )$ . The ionic conductivity of this structure at 300 K was calculated to be $0 . 0 9 \pm$ $0 . 0 3 \mathrm { S c m ^ { - 1 } }$ , which is several magnitudes higher than the pristine $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ solid electrolyte (6 $\times 1 0 ^ { - 5 } - 3 { \times } 1 0 ^ { - 4 } \mathrm { ~ S ~ c m ^ { - 1 } } )$ and higher than the estimated value for $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ with disorder of the S2 and Cl atoms only $( 6 \times 1 0 ^ { - 3 } - 1 \times 1 0 ^ { - 1 } \mathrm { S \ c m ^ { - 1 } ) }$ . The estimated value for the ionic conductivity is also higher than that reported in ref.48 $( 1 . 1 { \times } 1 0 ^ { - 3 } \mathrm { S } \ \mathrm { c m } ^ { - 1 } )$ , but the sensitivity to vacancies and disorder means that these would not be expected to agree due to the difference in empirical formulas. Clearly, Li vacancies and substitution of an S ion with a Cl ion significantly changes the diffusion in the structure. Table 2 presents a summary of conductivities of the different type $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ structures (pure, disordered and structures having both disorder and Li vacancies) from experimental and computational reports.

Based on the results from our calculations and previously reports, 15, 21, 24, 26-28, 48 it can be concluded that the conductivity of pure $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ is relatively low $( 1 0 ^ { - 5 } \mathrm { ~ - ~ } 1 0 ^ { - 4 } \mathrm { ~ S ~ c m ^ { - 1 } } )$ However, impurities like Li-vacancies, grain boundaries, and ion disorder introduced during their synthesis would affect the final conductivity of the synthesized argyrodite electrolyte.

Table 2. The conductivity of $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ and defective materials at 300 K determined in various experiments and computational studies including this work.  
<!-- image-->

<!-- image-->  
a) The ranges given are based on extrapolation of data at 800 and 600 K, for which error bars of one standard error are assumed.

## 4. Conclusions

In this paper we used EMD and NEMD simulations to determine the ionic conductivity of solid electrolytes and the effect of disorder and defects on diffusion of the Li ions. Agreement of the results from these methods showed that they are both able to provide reliable estimates of conductivity when the conductivity is sufficiently high. However, for solid-state electrolyte with low conductivity, which are common at temperatures closer to room temperature, it is necessary to use NEMD simulations. The advantage of NEMD over EMD calculations increases as the diffusivity decreases. This is because the time required to explore a material in equilibrium simulations will inversely proportional to the diffusion coefficient 43 whereas the applied field will also contribute to this in NEMD simulations.

We note, that if the diffusion is not isotropic it will be necessary to carry out several NEMD simulations with fields in different directions in order to obtain the diffusion coefficients. Therefore the efficiency of the NEMD calculations would be reduced in this case. However, it will still be advantageous, or necessary, at sufficiently low fields.

We also studied the conductivity of $\mathrm { L i } _ { 5 } \mathrm { P S } _ { 4 } \mathrm { C l } _ { 2 }$ and Li6PS5Cl in detail. Based on the results from our calculations, $\mathrm { L i } _ { 5 } \mathrm { P S } _ { 4 } \mathrm { C l } _ { 2 }$ is predicted to be a highly conductive solid electrolyte although it has not yet been synthesized. Based on our results for $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ , although the pure material has a relatively low ion conductivity $( 6 ~ \times 1 0 ^ { - 5 } \mathrm { ~ - ~ } 3 { \times } 1 0 ^ { - 4 } \mathrm { ~ S ~ } \mathrm { c m } ^ { - 1 }$ at 300 K) we confirmed that by increasing Li vacancies of the structure or introducing disorder in the ionic positions of the Cl and S ions, it is possible to enhance the ion conductivity of this structure. Although these systems had been studied previously, the size of the error bars made it difficult to ascertain the effects. It can be concluded that the higher experimentally reported conductivity of $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ could be due to combinations of Li ion vacancies and Cl-S ion disorder or maybe higher concentration of halogen (Cl) after annealing. We note that our computational results either predict conductivities that are higher than the experimental results, or on the high end of the range of experimental results. There are some systematic errors in the computations that might contribute to this including the system size that can be modelled, the level of theory used in the ab initio molecular dynamics simulations and changes in the lattice parameters during diffusion which is carried out at under constant volume conditions. However, the presence of grain boundaries, impurities, disorder and the inhomogeneous distribution of disordered sites in the experimental samples could also explain the differences between the experimental and computational results. Nevertheless, the computational results are reproducible and the trends due to changes in the structure indicate ways in which a material can be tuned to increase the conductivity which is crucial for the improvement of solid-state-electrolytes.

## Acknowledgments

The authors thank the Australian Research Council for support of this project through the LIEF and Discovery programs (LE0882357, LE160100051 and DP140100193). The authors also thank Dr Qinghong Yuan for her comments and helpful discussions. We acknowledge access to computational resources at the NCI National Facility through the National Computational Merit Allocation Scheme supported by the Australian Government. This work was also supported by resources provided by the Pawsey Supercomputing Centre with funding from the Australian Government and the Government of Western Australia. We also acknowledge support from the Queensland Cyber Infrastructure Foundation (QCIF) and the University of Queensland Research Computing Centre.

## References

1. Blomgren, G. E., The development and future of lithium ion batteries. J. Electrochem. Soc. 2017, 164 (1), A5019-A5025.

2. Chen, W.; Lei, T.; Wu, C.; Deng, M.; Gong, C.; Hu, K.; Ma, Y.; Dai, L.; Lv, W.; He, W.; Liu, X.; Xiong, J.; Yan, C., Designing safe electrolyte systems for a high-stability lithium–bulfur battery. Adv. Energy Mater. 2018, 8 (10), 1702348.

3. Li, M.; Lu, J.; Chen, Z.; Amine, K., 30 years of lithium-ion batteries. Adv Mater 2018, 30, e1800561.

4. Nishi, Y., Lithium ion secondary batteries; past 10 years and the future. J. Power Sources 2001, 100 (1), 101-106.

5. Armand, M.; Tarascon, J. M., Building better batteries. Nature 2008, 451 (7179), 652- 657.

6. Li, W.; Dahn, J. R.; Wainwright, D. S., Rechargeable lithium batteries with aqueous electrolytes. Science 1994, 264 (5162), 1115-8.

7. Owens, B. B.; Skarstad, P. M., Ambient temperature solid state batteries. Solid State Ion. 1992, 53-56, 665-672.

8. Xiayin, Y.; Bingxin, H.; Jingyun, Y.; Gang, P.; Zhen, H.; Chao, G.; Deng, L.; Xiaoxiong, X., All-solid-state lithium batteries with inorganic solid electrolytes: Review of fundamental science. Chin. Phys. B 2016, 25 (1), 018802.

9. Takada, K., Progress and prospective of solid-state lithium batteries. Acta Mater. 2013, 61 (3), 759-770.

10. Tatsumisago, M.; Hayashi, A., Sulfide glass-ceramic electrolytes for all-solid-state lithium and sodium batteries. Int. J. Appl. Glass Sci. 2014, 5 (3), 226-235.

11. Kim, J. G.; Son, B.; Mukherjee, S.; Schuppert, N.; Bates, A.; Kwon, O.; Choi, M. J.; Chung, H. Y.; Park, S., A review of lithium and non-lithium based solid state batteries. J. Power Sources 2015, 282, 299-322.

12. Chen, C. H.; Xie, S.; Sperling, E.; Yang, A. S.; Henriksen, G.; Amine, K., Stable lithium-ion conducting perovskite lithium–strontium–tantalum–zirconium–oxide system. Solid State Ion. 2004, 167 (3), 263-272.

13. Manthiram, A.; Yu, X.; Wang, S., Lithium battery chemistries enabled by solid-state electrolytes. Nat. Rev. Mater. 2017, 2, 16103.

14. He, X.; Zhu, Y.; Epstein, A.; Mo, Y., Statistical variances of diffusional properties from ab initio molecular dynamics simulations. npj Comput. Mater. 2018, 4 (1), 18.

15. Deng, Z.; Zhu, Z.; Chu, I.-H.; Ong, S. P., Data-driven first-principles methods for the study and design of alkali superionic conductors. Chem. Mater. 2017, 29 (1), 281-288.

16. Sun, X.; Sun, Y.; Cao, F.; Li, X.; Sun, S.; Liu, T.; Wu, J., Preparation, characterization and ionic conductivity studies of composite sulfide solid electrolyte. J. Alloys Compd. 2017, 727, 1136-1141.

17. Park, K. H.; Oh, D. Y.; Choi, Y. E.; Nam, Y. J.; Han, L.; Kim, J.-Y.; Xin, H.; Lin, F.; Oh, S. M.; Jung, Y. S., Solution-processable glass LiI-Li4SnS4 superionic conductors for allsolid-state Li-ion batteries. Adv Mater 2016, 28 (9), 1874-1883.

18. Wu, X.; Kazzi, M. E.; Villevieille, C., Surface and morphological investigation of the electrode/electrolyte properties in an all-solid-state battery using a $\mathrm { L i } _ { 2 } \mathrm { S } { \cdot } \mathrm { P } _ { 2 } \mathrm { S } _ { 5 }$ solid electrolyte. J. Electroceramics 2017, 38 (2-4), 207-214.

19. Xu, R. C.; Wang, X. L.; Zhang, S. Z.; Xia, Y.; Xia, X. H.; Wu, J. B.; Tu, J. P., Rational coating of Li7P3S11 solid electrolyte on MoS2 electrode for all-solid-state lithium ion batteries. J. Power Sources 2018, 374, 107-112.

20. Wang, Z.; Shao, G., Theoretical design of solid electrolytes with superb ionic conductivity: alloying effect on Li+ transportation in cubic Li6PA5X chalcogenides. J. Mater. Chem. A 2017, 5 (41), 21846-21857.

21. Deiseroth, H.-J.; Maier, J.; Weichert, K.; Nickel, V.; Kong, S.-T.; Reiner, C., Li7PS6 and Li6PS5X (X: Cl, Br, I): possible three-dimensional diffusion pathways for lithium ions and temperature dependence of the ionic conductivity by impedance measurements. Z. Anorg. Allg. Chem 2011, 637 (10), 1287-1294.

22. Kraft, M. A.; Culver, S. P.; Calderon, M.; Böcher, F.; Krauskopf, T.; Senyshyn, A.; Dietrich, C.; Zevalkink, A.; Janek, J.; Zeier, W. G., Influence of lattice polarizability on the ionic conductivity in the lithium superionic argyrodites Li6PS5X (X = Cl, Br, I). J. Am. Chem. Soc. 2017, 139 (31), 10909-10918.

23. Epp, V.; Gün, Ö.; Deiseroth, H.-J.; Wilkening, M., Highly mobile ions: lowtemperature NMR directly probes extremely fast Li+ hopping in argyrodite-type Li6PS5Br. J. Phys. Chem. Lett. 2013, 4 (13), 2118-2123.

24. Rao, R. P.; Sharma, N.; Peterson, V. K.; Adams, S., Formation and conductivity studies of lithium argyrodite solid electrolytes using in-situ neutron diffraction. Solid State Ion. 2013, 230, 72-76.

25. Boulineau, S.; Courty, M.; Tarascon, J.-M.; Viallet, V., Mechanochemical synthesis of Li-argyrodite Li6PS5X (X=Cl, Br, I) as sulfur-based solid electrolytes for all solid state batteries application. Solid State Ion. 2012, 221, 1-5.

26. de Klerk, N. J. J.; Rosłoń, I.; Wagemaker, M., Diffusion mechanism of Li argyrodite solid electrolytes for Li-Ion batteries and prediction of optimized halogen doping: the effect of Li vacancies, halogens, and halogen disorder. Chem. Mater. 2016, 28 (21), 7955-7963.

27. Yubuchi, S.; Teragawa, S.; Aso, K.; Tadanaga, K.; Hayashi, A.; Tatsumisago, M., Preparation of high lithium-ion conducting Li6PS5Cl solid electrolyte from ethanol solution for all-solid-state lithium batteries. J. Power Sources 2015, 293, 941-945.

28. Rayavarapu, P. R.; Sharma, N.; Peterson, V. K.; Adams, S., Variation in structure and Li+-ion migration in argyrodite-type Li6PS5X (X = Cl, Br, I) solid electrolytes. J. Solid State Electrochim. 2012, 16 (5), 1807-1813.

29. Momma, K.; Izumi, F., VESTA 3 for three-dimensional visualization of crystal, volumetric and morphology data. J. Appl. Crystallogr. 2011, 44 (6), 1272-1276.

30. Hutter, J.; Iannuzzi, M.; Schiffmann, F.; VandeVondele, J., CP2K: atomistic simulations of condensed matter systems. Wiley Interdiscip. Rev. Comput. Mol. Sci. 2014, 4 (1), 15-25.

31. VandeVondele, J.; Krack, M.; Mohamed, F.; Parrinello, M.; Chassaing, T.; Hutter, J., Quickstep: Fast and accurate density functional calculations using a mixed Gaussian and plane waves approach. Comput Phys Commun. 2005, 167 (2), 103-128.

32. Perdew, J. P.; Burke, K.; Ernzerhof, M., Generalized gradient approximation made simple. Phys. Rev. Lett. 1996, 77 (18), 3865-3868.

33. Grimme, S.; Antony, J.; Ehrlich, S.; Krieg, H., A consistent and accurate ab initio parametrization of density functional dispersion correction (DFT-D) for the 94 elements H-Pu. J. Chem. Phys. 2010, 132 (15), 154104.

34. Goedecker, S.; Teter, M.; Hutter, J., Separable dual-space Gaussian pseudopotentials. Phys. Rev. B 1996, 54 (3), 1703-1710.

35. VandeVondele, J.; Hutter, J., Gaussian basis sets for accurate calculations on molecular systems in gas and condensed phases. J. Chem. Phys. 2007, 127 (11), 114105.

36. Lippert, B. G.; Parrinello, J. H.; Michele, A hybrid Gaussian and plane wave density functional scheme. Mol. Phys. 1997, 92 (3), 477-488.

37. Evans, D. J.; Morriss, G. P., Statistical Mechanics of Nonequilibrium Liquids; Academic Press: London, 1990.

38. Brańka, A. C., Nosé-Hoover chain method for nonequilibrium molecular dynamics simulation. Phys. Rev. E 2000, 61 (5), 4769-4773.

39. Aeberhard, P. C.; Williams, S. R.; Evans, D. J.; Refson, K.; David, W. I. F., Ab initio nonequilibrium molecular dynamics in the solid superionic conductor LiBH4. Phys. Rev. Lett. 2012, 108 (9), 095901.

40. Beedle, A. E. M.; Mora, M.; Davis, C. T.; Snijders, A. P.; Stirnemann, G.; Garcia-Manyes, S., Forcing the reversibility of a mechanochemical reaction. Nat. Comm. 2018, 9 (1), 3155.

41. Zhu, Z.; Chu, I.-H.; Deng, Z.; Ong, S. P., Role of Na+ interstitials and dopants in enhancing the Na+ conductivity of the cubic Na3PS4 superionic conductor. Chem. Mater. 2015, 27 (24), 8318-8325.

42. Marcolongo, A.; Marzari, N., Ionic correlations and failure of Nernst-Einstein relation in solid-state electrolytes. Phys. Rev. Mater. 2017, 1 (2), 025402.

43. Keil, F. J.; Krishna, R.; Coppens, M.-O., Modeling of diffusion in zeolites. Rev. Chem. Eng. 2000, 16 (2), 71-197.

44. Yu, C.; Ganapathy, S.; Hageman, J.; van Eijck, L.; van Eck, E. R. H.; Zhang, L.; Schwietert, T.; Basak, S.; Kelder, E. M.; Wagemaker, M., Facile synthesis toward the optimal

structure-conductivity characteristics of the argyrodite $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ solid-state electrolyte. ACS Appl. Mater. Interfaces 2018, 10 (39), 33296-33306.

45. Wang, S.; Zhang, Y.; Zhang, X.; Liu, T.; Lin, Y.-H.; Shen, Y.; Li, L.; Nan, C.-W., High-conductivity argyrodite $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ solid electrolytes prepared via optimized sintering processes for all-solid-state lithium–sulfur batteries. ACS Appl. Mater. Interfaces 2018, 10 (49), 42279-42285.

46. Rosero-Navarro, N. C.; Miura, A.; Tadanaga, K., Preparation of lithium ion conductive $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ solid electrolyte from solution for the fabrication of composite cathode of all-solid-state lithium battery. Journal of Sol-Gel Science and Technology 2019, 89 (1), 303-309.

47. Rao, R. P.; Adams, S., Studies of lithium argyrodite solid electrolytes for all-solidstate batteries. Phys. Status Solidi A 2011, 208 (8), 1804-1807.

48. Yu, C.; van Eijck, L.; Ganapathy, S.; Wagemaker, M., Synthesis, structure and electrochemical performance of the argyrodite $\mathrm { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { C l }$ solid electrolyte for Li-ion solid state batteries. Electrochim. Acta 2016, 215, 93-99.

49. Deiseroth, H.-J.; Kong, S.-T.; Eckert, H.; Vannahme, J.; Reiner, C.; Zaiß, T.; Schlosser, M., $\operatorname { L i } _ { 6 } \mathrm { P S } _ { 5 } \mathrm { X } \mathrm { : }$ a class of crystalline Li-rich solids with an unusually high Li+ mobility. Angew. Chem. 2008, 47 (4), 755-758.