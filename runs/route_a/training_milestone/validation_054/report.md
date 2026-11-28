# Route A validation milestone: 54 formal runs

Validation-selected epochs. Training and tuning costs below cover committed runs. Ledger at 2026-11-28 23:13:19 +08 was 7825.204 seconds including pilot and overhead. Sealed evaluation time was zero.

| Arm | Method | Seed | Best epoch | Validation tail-8 NMSE | Updates | Worker seconds |
|---|---|---:|---:|---:|---:|---:|
| T_CONST | tied_exact | 2001 | 60 | 0.11485630620054907 | 12800 | 71.96899999999732 |
| T_CONST | tied_exact | 2002 | 44 | 0.11480346888655321 | 12800 | 76.67199999999866 |
| T_CONST | tied_exact | 2003 | 76 | 0.1149507676723357 | 12800 | 77.28099999999904 |
| T_CONST | tied_exact | 2004 | 52 | 0.11484933924901944 | 12800 | 79.07800000000134 |
| T_CONST | tied_exact | 2005 | 81 | 0.11488169391813191 | 12800 | 79.51599999999962 |
| T_CONST | tied_perturbed | 2001 | 60 | 0.11485063005120036 | 12800 | 78.43799999999828 |
| T_CONST | tied_perturbed | 2002 | 44 | 0.11482896904639268 | 12800 | 73.2029999999977 |
| T_CONST | tied_perturbed | 2003 | 76 | 0.11495279531748867 | 12800 | 69.17199999999866 |
| T_CONST | tied_perturbed | 2004 | 52 | 0.11483589334743803 | 12800 | 69.0 |
| T_CONST | tied_perturbed | 2005 | 81 | 0.11488430119656665 | 12800 | 69.10900000000038 |
| T_CONST | tied_xavier | 2001 | 100 | 0.18562846255466758 | 12800 | 73.84400000000096 |
| T_CONST | tied_xavier | 2002 | 100 | 0.13443568952586604 | 12800 | 65.76600000000326 |
| T_CONST | tied_xavier | 2003 | 100 | 0.2574127354174692 | 12800 | 64.82800000000134 |
| T_CONST | tied_xavier | 2004 | 100 | 0.13146817196548977 | 12800 | 65.92099999999846 |
| T_CONST | tied_xavier | 2005 | 100 | 0.26522311772338636 | 12800 | 61.59400000000096 |
| T_CONST | transformer_raw | 2001 | 96 | 0.0060071017654382405 | 12800 | 165.10900000000038 |
| T_CONST | transformer_raw | 2002 | 98 | 0.0070192371003937725 | 12800 | 192.38999999999942 |
| T_CONST | transformer_raw | 2003 | 100 | 0.0051366849476868195 | 12800 | 220.31199999999808 |
| T_CONST | transformer_raw | 2004 | 98 | 0.00700561183613332 | 12800 | 223.23399999999674 |
| T_CONST | transformer_raw | 2005 | 96 | 0.004048877670192085 | 12800 | 203.67200000000594 |
| T_CONST | transformer_pair | 2001 | 100 | 0.006662228101346311 | 12800 | 249.625 |
| T_CONST | transformer_pair | 2002 | 98 | 0.006457995296410417 | 12800 | 289.31200000000536 |
| T_CONST | transformer_pair | 2003 | 100 | 0.0063558978729595745 | 12800 | 190.48500000000786 |
| T_CONST | transformer_pair | 2004 | 100 | 0.006653575188636565 | 12800 | 176.625 |
| T_CONST | transformer_pair | 2005 | 96 | 0.006768582346606163 | 12800 | 164.53100000000268 |
| T_CONST | transformer_prepared | 2001 | 100 | 0.006378180203509241 | 12800 | 171.84300000000076 |
| T_CONST | transformer_prepared | 2002 | 97 | 0.006240815268290551 | 12800 | 169.95300000000134 |
| T_CONST | transformer_prepared | 2003 | 100 | 0.00692837059305219 | 12800 | 181.96899999999732 |
| T_CONST | transformer_prepared | 2004 | 100 | 0.004076186623786549 | 12800 | 167.81199999999808 |
| T_CONST | transformer_prepared | 2005 | 97 | 0.00628587826722447 | 12800 | 169.125 |
| T_CONST | transformer_prepared_small | 2001 | 100 | 0.5856545870893681 | 12800 | 74.46899999999732 |
| T_CONST | transformer_prepared_small | 2002 | 100 | 0.5145054745317855 | 12800 | 76.34399999999732 |
| T_CONST | transformer_prepared_small | 2003 | 99 | 0.5663466141276672 | 12800 | 76.5789999999979 |
| T_CONST | transformer_prepared_small | 2004 | 100 | 0.5956945373761462 | 12800 | 77.01499999999942 |
| T_CONST | transformer_prepared_small | 2005 | 100 | 0.5730443256796569 | 12800 | 76.39099999999598 |
| T_VAR | tied_exact | 2001 | 40 | 0.2860155986722383 | 14400 | 81.0789999999979 |
| T_VAR | tied_exact | 2002 | 40 | 0.28548903770935685 | 14400 | 82.92199999999866 |
| T_VAR | tied_exact | 2003 | 37 | 0.28564607868633923 | 14400 | 86.79699999999866 |
| T_VAR | tied_exact | 2004 | 39 | 0.2852767652909805 | 14400 | 86.07800000000134 |
| T_VAR | tied_exact | 2005 | 38 | 0.28568746564703096 | 14400 | 80.53100000000268 |
| T_VAR | tied_perturbed | 2001 | 40 | 0.2865856653505831 | 14400 | 84.45299999999406 |
| T_VAR | tied_perturbed | 2002 | 54 | 0.28616023972537413 | 14400 | 81.68799999999464 |
| T_VAR | tied_perturbed | 2003 | 37 | 0.2858395747307334 | 14400 | 82.1559999999954 |
| T_VAR | tied_perturbed | 2004 | 39 | 0.2857258651542586 | 14400 | 83.29699999999866 |
| T_VAR | tied_perturbed | 2005 | 38 | 0.28592408028824623 | 14400 | 86.8440000000046 |
| T_VAR | tied_xavier | 2001 | 100 | 0.35975668667923466 | 14400 | 86.32800000000134 |
| T_VAR | tied_xavier | 2002 | 100 | 0.2998382165746466 | 14400 | 92.96899999999732 |
| T_VAR | tied_xavier | 2003 | 90 | 0.5324113563348797 | 14400 | 88.7039999999979 |
| T_VAR | tied_xavier | 2004 | 100 | 0.30075828814859373 | 14400 | 85.81300000000192 |
| T_VAR | tied_xavier | 2005 | 98 | 0.5247965896669656 | 14400 | 84.03199999999924 |
| T_VAR | transformer_raw | 2001 | 97 | 0.017438335098713315 | 14400 | 227.95300000000134 |
| T_VAR | transformer_raw | 2002 | 100 | 0.017104074967100664 | 14400 | 249.18800000000192 |
| T_VAR | transformer_raw | 2003 | 99 | 0.016710989670395235 | 14400 | 282.9059999999954 |
| T_VAR | transformer_raw | 2004 | 100 | 0.016263034952489132 | 14400 | 271.8899999999994 |

## Validation means across available seeds

Bar height is the arithmetic mean of the seed-level values above. T_VAR transformer_raw currently has four seeds.

| Model | T_CONST | T_VAR |
|---|---:|---:|
| tied_exact | 0.11486832 | 0.28562299 |
| tied_perturbed | 0.11487052 | 0.28604709 |
| tied_xavier | 0.19483364 | 0.40351223 |
| transformer_raw | 0.0058435027 | 0.016879109 |
| transformer_pair | 0.0065796558 | pending |
| transformer_prepared | 0.0059818862 | pending |
| transformer_prepared_small | 0.56704911 | pending |

```mermaid
xychart-beta
    title "T_CONST validation tail-8 NMSE"
    x-axis ["tied_exact", "tied_perturbed", "tied_xavier", "transformer_raw", "transformer_pair", "transformer_prepared", "transformer_prepared_small"]
    y-axis "NMSE"
    bar [0.1148683, 0.1148705, 0.1948336, 0.0058435, 0.0065797, 0.0059819, 0.5670491]
```

```mermaid
xychart-beta
    title "T_VAR validation tail-8 NMSE"
    x-axis ["tied_exact", "tied_perturbed", "tied_xavier", "transformer_raw"]
    y-axis "NMSE"
    bar [0.2856230, 0.2860471, 0.4035122, 0.0168791]
```

## Committed training costs

| Arm | Phase | Runs | Worker seconds | Steps |
|---|---|---:|---:|---:|
| T_CONST | formal | 35 | 4392.186 | 448000 |
| T_CONST | tuning | 42 | 504.249 | 53760 |
| T_VAR | formal | 19 | 2305.628 | 273600 |
| T_VAR | tuning | 24 | 276.190 | 34560 |
