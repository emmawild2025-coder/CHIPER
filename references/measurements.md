# Measurement ledger

All frame numbers start at zero. End frames are exclusive. H marks a discontinuity, M a matched cut, Z a zoom bridge, W a whip, wipe or occlusion, L a light or time change and S the start. W, Z and L divide visible setups even when the underlying camera could be continuous. The timing of a bridge marks its visual pivot. Cue offsets are boundary minus nearest automatic word onset, in frames. Positive means the picture followed the onset. The audio column measures the loudest 33 ms RMS in a seven-frame neighborhood, in dBFS.

The four palette rows use story-specific frames in hook, tension, turn and climax order. Values are RGB medians of the five largest adaptive color clusters above the caption band. Distributions are frame medians. Edge density is the percentage of horizontal neighbor pairs with more than 25 code values of luma difference at 90 by 160. Center delta compares center and side strips at the same height. It is not a segmentation mask.

## Paste

1080 x 1920, 2183 frames at 24000/1001, 2731 at 30 Hz. Audio measures -16.91 LUFS integrated, -0.67 dBTP and 2.40 LU range. Below -35 dB for at least 100 ms, start/end in seconds: 90.839796, 91.023605.
Estimated 223 words, 147 WPM over the picture. Word gaps p50, p90, max in seconds [0.0, 0.47, 0.76]. Median Y05, Y50, Y95, S50, S95, edge density and center delta [22.94, 87.75, 168.63, 0.49, 0.82, 8.65, 4.77].

|Beat|Frame|Palette|Y05 / 50 / 95|S95|
|---|---:|---|---|---:|
|Hook|35|#8D4F42 #140C06 #CF707B #70505D #B9331F|9 / 91 / 171|0.96|
|Tension|1146|#010000 #644156 #09172D #59343F #05162A|0 / 22 / 73|1.00|
|Turn|1766|#5D77A2 #0B3159 #D4B6B3 #1C3558 #E4C3B9|42 / 111 / 214|0.89|
|Climax|2535|#741E17 #F79E78 #714944 #16100A #8B5368|1 / 52 / 169|1.00|

|In|Out|Frames|Seconds in|Seconds long|Entry|Cue offset|Audio|
|---:|---:|---:|---:|---:|---|---:|---:|
|0|163|163|0.0|5.433|S|0|-32.9|
|163|548|385|5.433|12.833|Z|4|-14.1|
|548|1020|472|18.267|15.733|H|-3|-20.7|
|1020|1119|99|34.0|3.3|W|-2|-17.3|
|1119|1276|157|37.3|5.233|H|1|-15.8|
|1276|1344|68|42.533|2.267|M|-2|-14.1|
|1344|1569|225|44.8|7.5|M|-3|-16.9|
|1569|1679|110|52.3|3.667|H|-4|-13.9|
|1679|1947|268|55.967|8.933|W|-3|-14.5|
|1947|2167|220|64.9|7.333|W|-3|-14.4|
|2167|2376|209|72.233|6.967|Z|-2|-11.6|
|2376|2625|249|79.2|8.3|L|3|-12.0|
|2625|2731|106|87.5|3.533|M|4|-18.5|

Caption samples, estimated from yellow interiors next to dark pixels. The coordinates exclude the outer stroke. Occlusion, scene colors and fades can corrupt the mask.

|Frame|Left|Right|Top|Bottom|Interior|
|---:|---:|---:|---:|---:|---|
|35|374|705|1471|1543|#E1A905|
|400|274|800|1471|1542|#E0A904|
|850|287|936|1436|1585|#DEA60D|
|1166|308|772|1472|1543|#E1A905|
|1760|305|774|1472|1544|#E1A905|
|2535|319|759|1470|1545|#E1AA05|

## Medal

1080 x 1920, 2047 frames at 24000/1001, 2561 at 30 Hz. Audio measures -17.17 LUFS integrated, -0.86 dBTP and 4.10 LU range. Below -35 dB for at least 100 ms, start/end in seconds: 84.982925, 85.097732, 85.097891, 85.449433.
Estimated 232 words, 163 WPM over the picture. Word gaps p50, p90, max in seconds [0.0, 0.4, 1.08]. Median Y05, Y50, Y95, S50, S95, edge density and center delta [34.85, 93.65, 176.69, 0.48, 0.71, 13.15, 3.37].

|Beat|Frame|Palette|Y05 / 50 / 95|S95|
|---|---:|---|---|---:|
|Hook|36|#2C4167 #4F699B #A1606C #3E5076 #293D62|37 / 84 / 113|0.71|
|Tension|1285|#000B04 #25437A #D07D83 #27457F #605345|8 / 65 / 144|1.00|
|Turn|1644|#5175A8 #E7CBCF #F58D98 #8F4C3C #233450|53 / 136 / 210|0.69|
|Climax|2405|#836157 #0A1834 #3E3644 #66565E #7F9DC9|23 / 89 / 161|0.82|

|In|Out|Frames|Seconds in|Seconds long|Entry|Cue offset|Audio|
|---:|---:|---:|---:|---:|---|---:|---:|
|0|161|161|0.0|5.367|S|0|-26.7|
|161|582|421|5.367|14.033|H|11|-17.4|
|582|855|273|19.4|9.1|H|-6|-30.3|
|855|886|31|28.5|1.033|W|1|-14.1|
|886|1009|123|29.533|4.1|W|0|-27.4|
|1009|1140|131|33.633|4.367|W|-10|-28.8|
|1140|1314|174|38.0|5.8|W|-17|-20.6|
|1314|1419|105|43.8|3.5|W|-4|-19.5|
|1419|1520|101|47.3|3.367|W|5|-8.6|
|1520|1624|104|50.667|3.467|H|9|-20.1|
|1624|1690|66|54.133|2.2|M|9|-21.8|
|1690|1773|83|56.333|2.767|W|-10|-24.3|
|1773|1808|35|59.1|1.167|H|-8|-18.9|
|1808|1876|68|60.267|2.267|W|0|-17.1|
|1876|1959|83|62.533|2.767|W|-9|-19.0|
|1959|2045|86|65.3|2.867|W|-1|-18.5|
|2045|2060|15|68.167|0.5|H|-1|-15.4|
|2060|2172|112|68.667|3.733|H|-3|-16.8|
|2172|2292|120|72.4|4.0|W|0|-17.5|
|2292|2561|269|76.4|8.967|W|-2|-15.5|

Caption samples, estimated from yellow interiors next to dark pixels. The coordinates exclude the outer stroke. Occlusion, scene colors and fades can corrupt the mask.

|Frame|Left|Right|Top|Bottom|Interior|
|---:|---:|---:|---:|---:|---|
|6|379|699|1511|1566|#DDB306|
|165|210|862|1513|1566|#DFB404|
|650|293|780|1514|1578|#DDB406|
|1934|213|857|1432|1580|#DEB406|
|2475|314|764|1514|1565|#DDB306|

## Spy

1080 x 1920, 2512 frames at 24000/1001, 3143 at 30 Hz. Audio measures -9.19 LUFS integrated, 0.42 dBTP and 2.30 LU range. Below -35 dB for at least 100 ms, start/end in seconds: none.
Estimated 281 words, 161 WPM over the picture. Word gaps p50, p90, max in seconds [0.0, 0.42, 0.74]. Median Y05, Y50, Y95, S50, S95, edge density and center delta [15.22, 91.87, 179.08, 0.56, 0.97, 14.2, 9.17].

|Beat|Frame|Palette|Y05 / 50 / 95|S95|
|---|---:|---|---|---:|
|Hook|31|#5A67A4 #21344F #142941 #050F13 #E0465A|9 / 66 / 172|1.00|
|Tension|621|#EFA9AF #000000 #DA8881 #8C463C #2F385D|0 / 117 / 188|1.00|
|Turn|1769|#EF847C #000900 #000400 #F0626E #89718D|3 / 136 / 183|1.00|
|Climax|2546|#54689F #233448 #FC6F4F #0F1A13 #FCB75A|25 / 104 / 197|0.75|

|In|Out|Frames|Seconds in|Seconds long|Entry|Cue offset|Audio|
|---:|---:|---:|---:|---:|---|---:|---:|
|0|255|255|0.0|8.5|S|0|-33.9|
|255|352|97|8.5|3.233|M|-6|-19.3|
|352|435|83|11.733|2.767|Z|-3|-11.7|
|435|490|55|14.5|1.833|W|12|-8.3|
|490|517|27|16.333|0.9|W|-3|-6.9|
|517|910|393|17.233|13.1|Z|-7|-8.2|
|910|1096|186|30.333|6.2|M|2|-6.9|
|1096|1250|154|36.533|5.133|Z|3|-8.2|
|1250|1305|55|41.667|1.833|H|-4|-7.4|
|1305|1380|75|43.5|2.5|W|-4|-8.0|
|1380|1400|20|46.0|0.667|L|5|-8.4|
|1400|1597|197|46.667|6.567|L|-2|-9.2|
|1597|1693|96|53.233|3.2|W|-2|-6.6|
|1693|1812|119|56.433|3.967|H|15|-16.3|
|1812|2143|331|60.4|11.033|Z|1|-8.0|
|2143|2452|309|71.433|10.3|H|-3|-20.3|
|2452|2683|231|81.733|7.7|M|3|-8.9|
|2683|2829|146|89.433|4.867|H|1|-9.9|
|2829|2943|114|94.3|3.8|M|0|-7.0|
|2943|3143|200|98.1|6.667|Z|-2|-7.8|

Caption samples, estimated from yellow interiors next to dark pixels. The coordinates exclude the outer stroke. Occlusion, scene colors and fades can corrupt the mask.

|Frame|Left|Right|Top|Bottom|Interior|
|---:|---:|---:|---:|---:|---|
|6|198|847|1424|1602|#EAA831|
|405|26|839|1422|1602|#E1B627|
|1050|243|831|1498|1564|#E1A906|
|1218|195|1023|1422|1598|#E7AA2E|
|1790|249|1027|1424|1601|#DCB724|
|3114|77|718|1432|1593|#DFA60A|

## Execution

1080 x 1920, 2374 frames at 24000/1001, 2970 at 30 Hz. Audio measures -17.16 LUFS integrated, -0.33 dBTP and 4.50 LU range. Below -35 dB for at least 100 ms, start/end in seconds: 98.884989, 99.079546.
Estimated 271 words, 164 WPM over the picture. Word gaps p50, p90, max in seconds [0.0, 0.0, 1.0]. Median Y05, Y50, Y95, S50, S95, edge density and center delta [20.11, 105.98, 188.85, 0.47, 0.81, 11.65, -0.53].

|Beat|Frame|Palette|Y05 / 50 / 95|S95|
|---|---:|---|---|---:|
|Hook|32|#B57489 #26293B #EB9A7D #6268A5 #010602|4 / 44 / 168|1.00|
|Tension|545|#EFA59E #000500 #AD7544 #020802 #41486B|4 / 129 / 211|1.00|
|Turn|1540|#010902 #AE7481 #59669F #93454A #A98C9B|7 / 105 / 193|1.00|
|Climax|2460|#564C44 #E79B7E #3F4659 #222125 #C46474|26 / 88 / 169|0.78|

|In|Out|Frames|Seconds in|Seconds long|Entry|Cue offset|Audio|
|---:|---:|---:|---:|---:|---|---:|---:|
|0|63|63|0.0|2.1|S|0|-37.5|
|63|183|120|2.1|4.0|H|10|-18.5|
|183|224|41|6.1|1.367|Z|1|-11.4|
|224|264|40|7.467|1.333|W|-6|-12.0|
|264|293|29|8.8|0.967|W|-2|-8.8|
|293|430|137|9.767|4.567|Z|-6|-13.1|
|430|561|131|14.333|4.367|Z|-2|-13.2|
|561|619|58|18.7|1.933|W|-1|-15.9|
|619|795|176|20.633|5.867|W|3|-18.5|
|795|873|78|26.5|2.6|W|5|-22.1|
|873|946|73|29.1|2.433|W|2|-34.2|
|946|1109|163|31.533|5.433|H|-1|-34.3|
|1109|1334|225|36.967|7.5|Z|3|-21.7|
|1334|1485|151|44.467|5.033|H|-6|-12.0|
|1485|1625|140|49.5|4.667|W|-7|-25.0|
|1625|1752|127|54.167|4.233|W|-3|-19.9|
|1752|1916|164|58.4|5.467|W|-2|-17.1|
|1916|2248|332|63.867|11.067|Z|-6|-10.7|
|2248|2375|127|74.933|4.233|W|7|-13.2|
|2375|2489|114|79.167|3.8|H|6|-23.3|
|2489|2581|92|82.967|3.067|W|10|-20.1|
|2581|2618|37|86.033|1.233|Z|-6|-14.5|
|2618|2643|25|87.267|0.833|Z|-2|-17.8|
|2643|2740|97|88.1|3.233|W|-2|-18.0|
|2740|2832|92|91.333|3.067|W|-3|-20.5|
|2832|2970|138|94.4|4.6|W|-3|-17.1|

Caption samples, estimated from yellow interiors next to dark pixels. The coordinates exclude the outer stroke. Occlusion, scene colors and fades can corrupt the mask.

|Frame|Left|Right|Top|Bottom|Interior|
|---:|---:|---:|---:|---:|---|
|32|308|771|1476|1533|#D7A504|
|102|305|770|1481|1546|#D8A505|
|1540|245|826|1476|1543|#D8A506|
|2290|333|742|1477|1548|#D7A505|

## Miles

1080 x 1920, 240 frames at 24/1, 300 at 30 Hz. Audio measures -14.20 LUFS integrated, -1.69 dBTP and 1.70 LU range. Below -35 dB for at least 100 ms, start/end in seconds: none.
Estimated 18 words, 108 WPM over the picture. Word gaps p50, p90, max in seconds [0.0, 0.9, 0.94]. Median Y05, Y50, Y95, S50, S95, edge density and center delta [36.71, 82.6, 211.75, 0.62, 0.83, 12.85, 14.4].

|Beat|Frame|Palette|Y05 / 50 / 95|S95|
|---|---:|---|---|---:|
|Hook|23|#AC3C21 #222E5A #461C2C #FBC085 #C05860|35 / 82 / 205|0.84|
|Tension|98|#206F53 #3F8958 #124F52 #BDD9DE #629856|62 / 104 / 212|0.84|
|Turn|156|#C05860 #122938 #FBAB73 #57232D #AC3C21|36 / 82 / 186|0.82|
|Climax|270|#2E6B54 #FACC6D #135046 #709B56 #133D3A|52 / 137 / 246|0.80|

|In|Out|Frames|Seconds in|Seconds long|Entry|Cue offset|Audio|
|---:|---:|---:|---:|---:|---|---:|---:|
|0|88|88|0.0|2.933|S|0|-32.2|
|88|140|52|2.933|1.733|H|-6|-9.5|
|140|204|64|4.667|2.133|H|-5|-16.7|
|204|240|36|6.8|1.2|H|-13|-13.6|
|240|300|60|8.0|2.0|H|-5|-22.9|

Caption samples, estimated from yellow interiors next to dark pixels. The coordinates exclude the outer stroke. Occlusion, scene colors and fades can corrupt the mask.

|Frame|Left|Right|Top|Bottom|Interior|
|---:|---:|---:|---:|---:|---|
|23|275|930|1219|1369|#F5C841|
|58|333|806|1299|1380|#F5C841|
|98|217|820|1268|1348|#F5C841|
|156|17|1023|1211|1384|#F5C841|
|220|430|719|1202|1384|#F6C842|
|270|242|873|1201|1379|#FCCD69|

