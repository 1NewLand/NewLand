// NewLand viewer — dated before/after images of every NewLand entry (Landsat since 1972, Sentinel-2 since 2016).
// Google Earth Engine Code Editor script, to be published as an Earth Engine App (see docs/README_MAP.md).
// The DATA line is written by tools/build.py from data/catalogue.csv: do not edit it by hand.
// Fields: [id, name, lat, lon, genesis, type, year_min, year_max, status, evidence, area_km2, first_report, check_images]
// check_images: the dated images used to confirm the entry (data/confirming_images.csv): [date, sensor, state, [Earth Engine asset ids]]

var DATA = [
["TN-0001", "Upor", 75.7675, 58.67472, "G1", "island", 1995, 1996, "present", "B", 6.5, false, []],
["TN-0002", "Île Ossokina (остров Осокина)", 75.96556, 60.33667, "G1", "island", 2014, 2014, "present", "B", 0.6, false, [["2019-07-03", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190703T091559_20190703T091623_T40XEK", "COPERNICUS/S2_HARMONIZED/20190703T091559_20190703T091623_T41XME"]]]],
["TN-0003", "", 76.03, 60.80222, "G1", "island", 2004, 2004, "present", "B", 0.9, false, []],
["TN-0004", "Eva-Liv", 81.70111, 62.72778, "G1", "island", 1965, null, "present", "B", 0.5, false, []],
["TN-0005", "Hall", 80.19167, 58.2025, "G1", "island", 2016, 2016, "present", "B", 59.0, false, []],
["TN-0006", "Northbrook", 79.96389, 50.19917, "G1", "island", 1985, 2006, "present", "B", 18.0, false, []],
["TN-0007", "Blomstrandhalvøya", 78.97972, 12.08056, "G1", "island", 1989, 1995, "present", "B", 16.3, false, []],
["TN-0008", "", 78.78167, -20.76, "G1", "island", 2013, 2015, "present", "B", 1.7, false, []],
["TN-0009", "", 78.77028, -20.84972, "G1", "island", 2013, 2015, "present", "B", 3.6, false, []],
["TN-0010", "Warming", 71.48667, -21.85639, "G1", "island", 2004, 2004, "present", "A", 18.7, false, [["2001-09-27", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_224010_20010927"]], ["2021-08-01", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_063234_20210801"]]]],
["TN-0011", "Kap Deichmann", 68.05167, -32.04944, "G1", "island", 2016, 2017, "present", "A", 3.7, false, [["1999-08-01", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_228012_19990801"]], ["2017-07-27", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20170727T140019_20170727T140014_T25WER"]]]],
["TN-0012", "Sipulik", 65.03, -40.12, "G1", "island", null, 1972, "present", "B", 4.7, false, []],
["TN-0013", "Umanaq", 72.82611, -54.54556, "G1", "island", 1963, 1976, "present", "A", 0.7, false, [["2021-09-02", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_015009_20210902"]]]],
["TN-0014", "Umanaq", 72.84, -54.5675, "G1", "island", 1963, 1976, "present", "A", 6.1, false, []],
["TN-0015", "Nunnatarsuaq", 72.93889, -54.70556, "G1", "island", 1976, 1985, "present", "A", 8.2, false, []],
["TN-0016", "Naujavigssuaq", 72.97278, -54.78361, "G1", "island", 1963, 1976, "present", "A", 2.8, false, []],
["TN-0017", "Nunatakavsak", 74.69389, -56.75694, "G1", "island", null, 1985, "present", "B", 7.0, false, []],
["TN-0018", "Hovgård Kystland", 74.71583, -56.97278, "G1", "island", null, 1985, "present", "B", 30.9, false, []],
["TN-0019", "Kiataussaptimilia", 74.78139, -57.12306, "G1", "island", 1984, 1985, "present", "B", 3.7, false, []],
["TN-0020", "Red Head", 75.09806, -58.03583, "G1", "island", null, 1985, "present", "A", 6.6, false, [["2000-09-12", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_019007_20000912"]], ["2021-08-02", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_022006_20210802", "LANDSAT/LC08/C02/T1_TOA/LC08_022007_20210802"]]]],
["TN-0021", "", 75.07889, -58.06139, "G1", "island", 2005, 2005, "present", "A", 1.9, false, [["2004-09-14", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_020007_20040914"]], ["2005-08-09", "Landsat 7 ETM+", "island", ["LANDSAT/LE07/C02/T1_TOA/LE07_019007_20050809"]]]],
["TN-0022", "", 75.06583, -58.09028, "G1", "island", 2005, 2005, "present", "B", 5.6, false, [["2005-08-09", "Landsat 7 ETM+", "island", ["LANDSAT/LE07/C02/T1_TOA/LE07_019007_20050809"]]]],
["TN-0023", "", 75.17444, -57.8725, "G1", "island", 2017, 2017, "present", "B", 4.2, false, []],
["TN-0024", "Tugtuligssûp", 75.30333, -58.315, "G1", "island", 2014, 2014, "present", "B", 17.4, false, []],
["TN-0025", "", 75.76861, -59.19667, "G1", "island", 2003, 2003, "present", "A", 6.5, false, [["2002-08-31", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_021006_20020831"]], ["2005-08-07", "Landsat 7 ETM+", "island", ["LANDSAT/LE07/C02/T1_TOA/LE07_021006_20050807", "LANDSAT/LE07/C02/T1_TOA/LE07_021007_20050807"]]]],
["TN-0026", "Ivnârqigsorssuaq", 75.82139, -59.21278, "G1", "island", 2014, 2014, "present", "B", 2.7, false, []],
["TN-0027", "", 76.1675, -61.21778, "G1", "island", null, 1973, "present", "B", 0.8, false, []],
["TN-0028", "", 76.16667, -61.45778, "G1", "island", 1983, 1988, "present", "B", 3.4, false, []],
["TN-0029", "", 76.16694, -61.52361, "G1", "island", 1989, 1990, "present", "B", 1.3, false, []],
["TN-0030", "", 76.25278, -61.99389, "G1", "island", 2009, 2010, "present", "B", 0.6, false, []],
["TN-0031", "", 76.2325, -62.09583, "G1", "island", 1988, 1988, "present", "B", 6.6, false, []],
["TN-0032", "", 76.22083, -62.58194, "G1", "island", null, 1972, "present", "B", 8.8, false, []],
["TN-0033", "", 76.16889, -66.30472, "G1", "island", 2006, 2007, "present", "B", 1.5, false, []],
["TN-0034", "Josephine Peary Ø", 77.61639, -66.8425, "G1", "island", 1982, 1987, "present", "A", 16.8, false, [["1976-08-02", "Landsat 1 MSS", "island", ["LANDSAT/LM01/C02/T2/LM01_039004_19760802"]], ["2023-08-18", "Landsat 9 OLI-2", "island", ["LANDSAT/LC09/C02/T1_TOA/LC09_036004_20230818"]]]],
["TN-0035", "", 72.78528, -54.36194, "G1", "island", 2006, 2006, "present", "B", 0.5, false, []],
["TN-0036", "", 81.46722, -26.65889, "G1", "island", 2008, 2008, "present", "B", 1.4, false, []],
["TN-0037", "", 81.46417, -26.49667, "G1", "island", 2007, 2007, "present", "B", 2.8, false, []],
["TN-0038", "", 81.76222, -14.6325, "G1", "island", 2016, 2016, "present", "B", 2.8, false, []],
["TN-0039", "", 79.14389, -19.38722, "G1", "island", 2012, 2012, "present", "B", 34.0, false, []],
["TN-0040", "", 78.99833, -19.16889, "G1", "island", 2012, 2012, "present", "B", 0.7, false, []],
["TN-0041", "Achtonfriis", 78.96028, -19.225, "G1", "island", 2012, 2012, "present", "B", 8.2, false, []],
["TN-0042", "Schnauders", 78.77917, -19.43806, "G1", "island", 2012, 2012, "present", "B", 182.2, false, []],
["TN-0043", "", 67.38333, -33.39944, "G1", "island", 2014, 2015, "present", "B", 23.7, false, []],
["TN-0044", "", 64.52, -40.25472, "G1", "island", 2017, 2017, "present", "B", 0.7, false, []],
["TN-0045", "", 63.75917, -40.5675, "G1", "island", 2003, 2004, "present", "B", 1.7, false, []],
["TN-0046", "", 61.44778, -42.55556, "G1", "island", 2004, 2004, "present", "B", 0.7, false, []],
["TN-0047", "", 79.85778, 97.82056, "G1", "island", 2012, 2013, "present", "B", 0.9, false, []],
["TN-0048", "Surtsey 1963", 63.3, -20.6, "V", "island", 1963, 1963, "present", "A", null, false, [["1973-08-19", "Landsat 1 MSS", "present", ["LANDSAT/LM01/C02/T2/LM01_237015_19730819", "LANDSAT/LM01/C02/T2/LM01_237016_19730819"]], ["1986-09-07", "Landsat 5 TM", "present", ["LANDSAT/LT05/C02/T1_TOA/LT05_219016_19860907"]]]],
["TN-0049", "Jadid (Zubair) 2013", 15.09, 42.13, "V", "island", 2013, 2013, "present", "A", null, false, [["2000-05-12", "Landsat 5 TM", "absent", ["LANDSAT/LT05/C02/T1_TOA/LT05_167049_20000512", "LANDSAT/LT05/C02/T1_TOA/LT05_167050_20000512"]], ["2014-04-17", "Landsat 8 OLI", "present", ["LANDSAT/LC08/C02/T1_TOA/LC08_167049_20140417", "LANDSAT/LC08/C02/T1_TOA/LC08_167050_20140417"]]]],
["TN-0050", "Sholan (Zubair) 2011", 15.16, 42.09, "V", "island", 2011, 2011, "disappeared", "A", null, false, [["2000-05-12", "Landsat 5 TM", "absent", ["LANDSAT/LT05/C02/T1_TOA/LT05_167049_20000512", "LANDSAT/LT05/C02/T1_TOA/LT05_167050_20000512"]], ["2013-08-20", "Landsat 8 OLI", "present", ["LANDSAT/LC08/C02/T1_TOA/LC08_167049_20130820", "LANDSAT/LC08/C02/T1_TOA/LC08_167050_20130820"]]]],
["TN-0051", "Home Reef 1984", -18.99, -174.77, "V", "island", 1984, 1984, "disappeared", "B", null, false, []],
["TN-0052", "Home Reef 2006", -18.99, -174.77, "V", "island", 2006, 2006, "disappeared", "B", null, false, []],
["TN-0053", "Home Reef 2015", -18.99, -174.77, "V", "island", 2015, 2015, "disappeared", "B", null, false, []],
["TN-0054", "Home Reef 2022", -18.99, -174.77, "V", "island", 2022, 2022, "present", "A", 0.122, false, [["2022-02-18", "Landsat 9 OLI-2", "absent", ["LANDSAT/LC09/C02/T1_TOA/LC09_070073_20220218"]], ["2023-04-02", "Landsat 8 OLI", "present", ["LANDSAT/LC08/C02/T1_TOA/LC08_070073_20230402"]]]],
["TN-0055", "Late'iki (Metis Shoal) 1967", -19.18, -174.87, "V", "island", 1967, 1967, "disappeared", "B", null, false, []],
["TN-0056", "Late'iki (Metis Shoal) 1979", -19.18, -174.87, "V", "island", 1979, 1979, "disappeared", "B", null, false, []],
["TN-0057", "Late'iki (Metis Shoal) 1995", -19.18, -174.87, "V", "island", 1995, 1995, "disappeared", "B", null, false, []],
["TN-0058", "Late'iki (Metis Shoal) 2019", -19.18, -174.87, "V", "island", 2019, 2019, "disappeared", "B", null, false, []],
["TN-0059", "Hunga 2009", -20.55, -175.38, "V", "island", 2009, 2009, "disappeared", "B", null, false, []],
["TN-0060", "Hunga 2014", -20.55, -175.38, "V", "island", 2014, 2014, "destroyed", "A", null, false, [["2015-04-28", "Landsat 8 OLI", "present", ["LANDSAT/LC08/C02/T1_TOA/LC08_070074_20150428"]], ["2023-07-23", "Landsat 8 OLI", "nearly_gone", ["LANDSAT/LC08/C02/T1_TOA/LC08_070074_20230723"]]]],
["TN-0061", "Kuwae 1971", -16.83, 168.52, "V", "island", 1971, 1971, "disappeared", "B", null, false, []],
["TN-0062", "Kavachi 1970", -8.99, 157.98, "V", "island", 1970, 1970, "disappeared", "B", null, false, []],
["TN-0063", "Kavachi 1976", -8.99, 157.98, "V", "island", 1976, 1976, "disappeared", "B", null, false, []],
["TN-0064", "Kavachi 1978", -8.99, 157.98, "V", "island", 1978, 1978, "disappeared", "B", null, false, []],
["TN-0065", "Kavachi 1991", -8.99, 157.98, "V", "island", 1991, 1991, "disappeared", "B", null, false, []],
["TN-0066", "Kavachi 2002", -8.99, 157.98, "V", "island", 2002, 2002, "disappeared", "B", null, false, []],
["TN-0067", "Fukutoku-Oka-no-Ba 1986", 24.29, 141.48, "V", "island", 1986, 1986, "disappeared", "B", null, false, []],
["TN-0068", "Fukutoku-Oka-no-Ba 2021", 24.29, 141.48, "V", "island", 2021, 2021, "disappeared", "B", null, false, []],
["TN-0069", "Nishinoshima 2013", 27.25, 140.87, "V", "island", 2013, 2013, "present", "B", null, false, []],
["TN-0070", "Iwo Jima (Ioto) 2023", 27.76, 141.33, "V", "island", 2023, 2023, "disappeared", "B", null, false, []],
["TN-0071", "Bogoslof 2016", 53.93, -168.03, "V", "island", 2016, 2016, "present", "B", null, false, []],
["TN-0072", "Côte nord de la péninsule de Noto (séisme du 1er janvier 2024)", 37.33, 136.73, "T", "attached_land", 2024, 2024, "present", "A", 4.4, false, [["2021-04-21", "Landsat 8 OLI", "absent", ["LANDSAT/LC08/C02/T1_TOA/LC08_110034_20210421"]], ["2024-04-13", "Landsat 8 OLI", "new_coast", ["LANDSAT/LC08/C02/T1_TOA/LC08_110034_20240413"]]]],
["TN-0073", "Prow Knob (lac Alsek)", 59.1944, -138.0623, "G2", "island", 2025, 2025, "present", "A", 5.0, false, [["1986-07-18", "Landsat 5 TM", "in_contact", ["LANDSAT/LT05/C02/T1_TOA/LT05_061018_19860718", "LANDSAT/LT05/C02/T1_TOA/LT05_061019_19860718"]], ["2025-07-13", "Landsat 8 OLI", "nearly_isolated", ["LANDSAT/LC08/C02/T1_TOA/LC08_061018_20250713", "LANDSAT/LC08/C02/T1_TOA/LC08_061019_20250713"]]]],
["TN-0074", "Sif Island (baie de Pine Island)", -75.09861, -102.81806, "G5", "island", 2014, 2014, "present", "B", null, false, []],
["TN-0076", "Delta de lave de Kapoho (Kilauea 2018)", 19.505, -154.815, "V", "attached_land", 2018, 2018, "present", "A", 3.54, false, [["2017-02-04", "Landsat 8 OLI", "absent", ["LANDSAT/LC08/C02/T1_TOA/LC08_062046_20170204", "LANDSAT/LC08/C02/T1_TOA/LC08_062047_20170204"]], ["2019-02-26", "Landsat 8 OLI", "new_coast", ["LANDSAT/LC08/C02/T1_TOA/LC08_062046_20190226", "LANDSAT/LC08/C02/T1_TOA/LC08_062047_20190226"]]]],
["TN-0077", "Deltas de lave du Tajogaite (La Palma 2021)", 28.605, -17.925, "V", "attached_land", 2021, 2021, "present", "A", 0.48, false, [["2019-02-25", "Landsat 8 OLI", "absent", ["LANDSAT/LC08/C02/T1_TOA/LC08_208040_20190225"]], ["2022-11-16", "Landsat 8 OLI", "new_coast", ["LANDSAT/LC08/C02/T1_TOA/LC08_208040_20221116"]]]],
["TN-0078", "Coulée de l'Eldfell (Heimaey 1973)", 63.435, -20.26, "V", "attached_land", 1973, 1973, "present", "B", 2.24, false, []],
["TN-0079", "Bhasan Char", 22.375, 91.3925, "S", "island", 2002, 2006, "present", "A", 68.0, false, [["2000-01-12", "Landsat 5 TM", "absent", ["LANDSAT/LT05/C02/T1_TOA/LT05_136044_20000112", "LANDSAT/LT05/C02/T1_TOA/LT05_136045_20000112"]], ["2006-01-28", "Landsat 5 TM", "present", ["LANDSAT/LT05/C02/T1_TOA/LT05_136044_20060128", "LANDSAT/LT05/C02/T1_TOA/LT05_136045_20060128"]]]],
["TN-0080", "", 73.45972, -55.4425, "G1", "island", 2013, 2013, "present", "B", 0.4, false, []],
["TN-0081", "Lindhard Ø", 76.51556, -22.24722, "G1", "island", 2019, 2019, "present", "B", 248.0, false, []],
["TN-0082", "", 76.52583, -22.34722, "G1", "island", 2019, 2019, "present", "B", 0.5, false, []],
["TN-0083", "Braeoerne", 76.76306, -22.16583, "G1", "island", 1997, 1997, "present", "B", 3.2, false, []],
["TN-0084", "South Brae", 76.72278, -22.10694, "G1", "island", 2001, 2001, "present", "B", 1.7, false, []],
["TN-0085", "", 76.74556, -22.21111, "G1", "island", 2021, 2021, "present", "B", 1.15, false, []],
["TN-0086", "Brageneset", 79.7275, 18.80306, "G1", "island", 2019, 2019, "present", "B", 10.2, false, []],
["TN-0087", "", 81.21194, 95.37639, "G1", "island", 2018, 2018, "present", "B", 0.4, false, []],
["TN-0088", "Mys Zemlyanoy", 81.22167, 91.06694, "G1", "island", 2018, 2018, "present", "B", 1.2, false, []],
["TN-0089", "", 74.72625, -56.53683, "G1", "island", 2012, 2014, "present", "A", 0.08, true, [["2012-08-28", "Landsat 7 ETM+", "under_ice", ["LANDSAT/LE07/C02/T1_TOA/LE07_019007_20120828"]], ["2014-08-03", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_018007_20140803"]]]],
["TN-0090", "Côte de Kaikōura (séisme du 14 novembre 2016)", -42.42, 173.7, "T", "zone", 2016, 2016, "present", "B", null, false, []],
["TN-0091", "Isla Santa María (séisme du Maule, 27 février 2010)", -37.03, -73.53, "T", "zone", 2010, 2010, "present", "B", null, false, []],
["TN-0092", "Tombolo Smith-Ross (séisme du 26 décembre 2004)", 13.31, 93.07, "T", "attached_land", 2004, 2004, "present", "B", 0.12, false, []],
["TN-0093", "Récifs émergés de Simeulue (séismes de 2004 et 2005)", 2.8, 95.85, "T", "zone", 2004, 2005, "present", "B", null, false, []],
["TN-0094", "Récifs émergés de Nias (séisme du 28 mars 2005)", 1.35, 97.15, "T", "zone", 2005, 2005, "present", "B", null, false, []],
["TN-0095", "Récifs émergés de Ranongga (séisme du 2 avril 2007)", -8.062, 156.568, "T", "zone", 2007, 2007, "present", "C", null, false, []],
["TN-0096", "Côtes du golfe de Botnie (Kvarken et Haute Côte)", 63.27, 21.17, "I", "zone", 1972, 2025, "ongoing", "B", null, false, []],
["TN-0097", "Île de Malan (émergence de novembre 2010)", 25.33, 65.36, "M", "island", 2010, 2010, "disappeared", "B", 0.052, false, []],
["TN-0098", "Île de Malan (émergence de mars 1999)", 25.33, 65.36, "M", "island", 1999, 1999, "disappeared", "B", 0.044, false, []],
["TN-0099", "Île de Gwadar, dite Zalzala Koh (24 septembre 2013)", 25.09, 62.32, "M", "island", 2013, 2013, "disappeared", "B", 0.02, false, []],
["TN-0100", "Agrandissement de l'île Dashli (éruption du 4 juillet 2021)", 39.98, 49.43, "M", "attached_land", 2021, 2021, "present", "B", 0.133, false, []],
["TN-0101", "Delta de lave du Grand Brûlé (Piton de la Fournaise, avril 2007)", -21.3, 55.8, "V", "attached_land", 2007, 2007, "present", "B", 0.45, false, []],
["TN-0102", "Deltas de lave du Pu'u 'Ō'ō (Kīlauea, 1983-2018)", 19.33, -155.05, "V", "zone", 1983, 2018, "present", "C", 1.77, false, []],
["TN-0103", "Delta de l'Atchafalaya", 29.47, -91.32, "S", "zone", 1972, 2025, "present", "B", 40.9, false, []],
["TN-0104", "Delta de la Wax Lake", 29.52, -91.44, "S", "zone", 1973, 2025, "present", "B", null, false, []],
["TN-0105", "Îles des atolls de Tuvalu (gain net)", -8.52, 179.2, "S", "zone", 1971, 2014, "present", "B", 0.735, false, []],
["TN-0106", "Île James Ross (séparée par la disparition de la plate-forme Prince Gustav)", -64.167, -57.75, "G5", "island", 1995, 1995, "present", "B", 2598.0, false, []],
["TN-0075", "Nouvelle île du banc Srednyaya Zhemchuzhnaya (Caspienne nord)", 44.84, 48.04, "L", "island", 2024, 2024, "present", "B", null, false, []],
["TN-0107", "", 72.79364, -54.49521, "G1", "island", 1997, 2003, "present", "A", 3.6, true, [["1997-08-08", "Landsat 5 TM", "in_contact", ["LANDSAT/LT05/C02/T1_TOA/LT05_014009_19970808"]], ["2003-08-24", "Landsat 7 ETM+", "island", ["LANDSAT/LE07/C02/T1_TOA/LE07_015009_20030824"]]]],
["TN-0108", "", 72.77543, -54.45247, "G1", "island", 1988, 1997, "present", "A", 2.8, true, [["1988-08-31", "Landsat 5 TM", "in_contact", ["LANDSAT/LT05/C02/T1_TOA/LT05_014009_19880831"]], ["1997-08-08", "Landsat 5 TM", "island", ["LANDSAT/LT05/C02/T1_TOA/LT05_014009_19970808"]]]],
["TN-0109", "", 72.79053, -54.42478, "G1", "island", 1997, 2000, "present", "A", 0.05, true, [["1997-08-08", "Landsat 5 TM", "in_contact", ["LANDSAT/LT05/C02/T1_TOA/LT05_014009_19970808"]], ["2000-08-08", "Landsat 7 ETM+", "island", ["LANDSAT/LE07/C02/T1_TOA/LE07_014009_20000808"]]]],
["TN-0110", "", 72.77368, -54.35927, "G1", "island", 2009, 2013, "retracted", "A", 0.27, false, []],
["TN-0111", "", 64.4646, -40.4462, "G1", "island", 2004, 2017, "present", "A", 0.092, true, [["1985-09-06", "Landsat 5 TM", "under_ice", ["LANDSAT/LT05/C02/T1_TOA/LT05_233015_19850906"]], ["2023-08-18", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20230818T140739_20230818T140848_T24WVS"]]]],
["TN-0112", "", 74.817, -56.6346, "G1", "island", 2002, 2013, "present", "A", 0.085, true, [["2002-08-10", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_018007_20020810"]], ["2013-09-16", "Landsat 7 ETM+", "island", ["LANDSAT/LE07/C02/T1_TOA/LE07_019007_20130916"]]]],
["TN-0113", "", 73.51936, -55.49978, "G1", "island", 1996, 2004, "present", "A", 3.44, true, [["1985-09-06", "Landsat 5 TM", "in_contact", ["LANDSAT/LT05/C02/T1_TOA/LT05_016008_19850906"]], ["2024-09-03", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20240903T162839_20240903T163015_T21XWB"]]]],
["TN-0114", "", 67.81595, -32.55718, "G1", "island", 2000, 2016, "present", "A", 0.102, true, [["2000-07-09", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_229012_20000709", "LANDSAT/LE07/C02/T1_TOA/LE07_229013_20000709"]], ["2016-09-13", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_231012_20160913"]]]],
["TN-0115", "", 76.2038, -60.99963, "G1", "island", 1985, 2001, "present", "A", 0.169, false, [["1985-09-07", "Landsat 5 TM", "under_ice", ["LANDSAT/LT05/C02/T1_TOA/LT05_023006_19850907"]], ["2013-08-31", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_027005_20130831", "LANDSAT/LC08/C02/T1_TOA/LC08_027006_20130831"]]]],
["TN-0116", "", 61.43998, -42.5777, "G1", "island", 2001, 2015, "present", "A", 0.092, true, [["2001-07-17", "Landsat 7 ETM+", "under_ice", ["LANDSAT/LE07/C02/T1_TOA/LE07_232017_20010717"]], ["2015-07-16", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_232017_20150716"]]]],
["TN-0117", "", 61.44577, -42.57693, "G1", "island", 1999, 2019, "present", "A", 0.102, true, [["1999-07-12", "Landsat 7 ETM+", "under_ice", ["LANDSAT/LE07/C02/T1_TOA/LE07_232017_19990712"]], ["2019-07-03", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190703T141749_20190703T141747_T23VPJ", "COPERNICUS/S2_HARMONIZED/20190703T141749_20190703T141747_T24VUP"]]]],
["TN-0118", "", 76.21687, -66.62591, "G1", "island", 2013, 2019, "present", "A", 0.142, true, [["2013-09-16", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_027006_20130916"]], ["2019-08-05", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190805T174919_20190805T174926_T19XEE", "COPERNICUS/S2_HARMONIZED/20190805T174919_20190805T174926_T20XMK"]]]],
["TN-0119", "", 60.11927, -43.36587, "G1", "island", 2014, 2019, "present", "A", 0.129, false, [["2014-09-15", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_232018_20140915"]], ["2019-07-03", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190703T141749_20190703T141747_T23VNG"]]]],
["TN-0120", "", 61.03353, -46.74884, "G1", "island", 2014, 2019, "present", "A", 0.084, true, [["2014-07-11", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_001017_20140711", "LANDSAT/LC08/C02/T1_TOA/LC08_001018_20140711"]], ["2019-07-04", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190704T143931_20190704T144029_T23VLH", "COPERNICUS/S2_HARMONIZED/20190704T143931_20190704T144029_T23VMH"]]]],
["TN-0121", "", 79.10425, -19.19331, "G1", "island", 2000, 2019, "present", "A", 0.185, true, [["2000-08-25", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_005003_20000825"]], ["2019-08-02", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190802T150921_20190802T150915_T27XWH", "COPERNICUS/S2_HARMONIZED/20190802T150921_20190802T150915_T28XDN"]]]],
["TN-0122", "", 79.10944, -19.20182, "G1", "island", 2014, 2019, "present", "A", 0.173, true, [["2014-08-04", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_041242_20140804"]], ["2019-08-02", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190802T150921_20190802T150915_T27XWH", "COPERNICUS/S2_HARMONIZED/20190802T150921_20190802T150915_T28XDN"]]]],
["TN-0123", "", 78.9898, -19.19291, "G1", "island", 2014, 2019, "present", "A", 0.051, true, [["2014-08-04", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_041242_20140804"]], ["2019-08-02", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20190802T150921_20190802T150915_T27XWH", "COPERNICUS/S2_HARMONIZED/20190802T150921_20190802T150915_T28XDN"]]]],
["TN-0124", "", 78.73225, -20.78143, "G1", "island", 2014, 2020, "present", "A", 7.748, true, [["2014-08-29", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_008003_20140829"]], ["2020-08-02", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20200802T152911_20200802T152912_T27XVH", "COPERNICUS/S2_HARMONIZED/20200802T152911_20200802T152912_T27XWH"]]]],
["TN-0125", "", 76.25026, -66.8195, "G1", "island", 2013, 2020, "present", "A", 0.205, true, [["2013-09-16", "Landsat 8 OLI", "in_contact", ["LANDSAT/LC08/C02/T1_TOA/LC08_027006_20130916"]], ["2020-08-08", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20200808T172911_20200808T172905_T19XEE"]]]],
["TN-0126", "", 75.5689, 58.3001, "G1", "island", 2013, 2021, "present", "A", 0.15, false, [["1990-07-17", "Landsat 5 TM", "under_ice", ["LANDSAT/LT05/C02/T1_TOA/LT05_178006_19900717", "LANDSAT/LT05/C02/T1_TOA/LT05_178007_19900717"]], ["2023-07-22", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20230722T091559_20230722T091557_T40XEJ"]]]],
["TN-0127", "", 61.1198, -148.1574, "G1", "island", 2003, 2017, "present", "A", 0.07, true, [["2002-08-01", "Landsat 7 ETM+", "under_ice", ["LANDSAT/LE07/C02/T1_TOA/LE07_067017_20020801"]], ["2023-09-26", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20230926T212529_20230926T212653_T06VVN"]]]],
["TN-0128", "Île Kouznetsova (остров Кузнецова)", 75.5753, 58.277, "G1", "island", 2011, 2017, "present", "A", 0.4, false, [["2011-07-11", "Landsat 5 TM", "in_contact", ["LANDSAT/LT05/C02/T1_TOA/LT05_178007_20110711"]], ["2017-08-10", "Landsat 8 OLI", "island", ["LANDSAT/LC08/C02/T1_TOA/LC08_180006_20170810"]]]],
["TN-0129", "Îles de la baie de Vize (бухта Визе)", 76.2544, 63.4078, "G1", "island", 2012, 2016, "present", "A", 0.19, false, [["2012-09-16", "Landsat 7 ETM+", "under_ice", ["LANDSAT/LE07/C02/T1_TOA/LE07_177006_20120916"]], ["2023-07-03", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20230703T084609_20230703T084603_T41XNE"]]]],
["TN-0130", "", 75.6494, -80.4592, "G1", "island", 2009, 2017, "present", "A", 0.1, false, [["2009-09-12", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_036006_20090912"]], ["2023-07-20", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20230720T183929_20230720T184130_T17XND", "COPERNICUS/S2_HARMONIZED/20230720T183929_20230720T184130_T17XNE"]]]],
["TN-0131", "Boatin Island", -62.3424, -59.6486, "G1", "attached_land", 2000, 2009, "present", "C", null, false, []],
["TN-0132", "Digitise Island", -69.7641, -68.4105, "G1", "island", 2024, 2024, "present", "C", null, false, []],
["TN-0133", "Todorova Island", -66.4036, -67.265, "G1", "island", 2011, 2012, "present", "C", null, false, []],
["TN-0134", "Belogushev Island", -65.7672, -66.1494, "G1", "island", 2005, 2010, "present", "C", 0.68, false, []],
["TN-0135", "Bona Mansio Island", -66.2517, -67.1069, "G1", "island", 1995, 2005, "present", "C", null, false, []],
["TN-0136", "Biruni Island", -61.109, -54.9844, "G1", "island", 1995, 2005, "present", "C", null, false, []],
["TN-0137", "Alabak Island", -65.9903, -64.7306, "G1", "island", 1990, 1999, "present", "C", null, false, []],
["TN-0138", "Simeonov Island", -60.6881, -45.3131, "G1", "island", 2000, 2009, "present", "C", 0.2, false, []],
["TN-0139", "Tirizis Island", -62.3889, -59.3542, "G1", "island", 2005, 2010, "present", "C", null, false, []],
["TN-0140", "Tatul Island", -62.3342, -59.5394, "G1", "island", 1990, 2010, "present", "C", null, false, []],
["TN-0141", "Dead Seal Island", -64.7814, -63.9686, "G1", "island", 2010, 2019, "present", "C", null, false, []],
["TN-0142", "Kvitøyholmane", 80.2173, 31.9003, "G1", "island", null, 2021, "present", "C", null, false, []],
["TN-0143", "Austskjera", 80.188, 33.4843, "G1", "island", null, 2013, "present", "C", null, false, []],
["TN-0144", "Isisøyane", 79.7005, 26.6582, "G1", "island", null, 2009, "present", "C", null, false, []],
["TN-0145", "Boreholmane", 78.4003, 14.15516, "G1", "island", null, 2011, "present", "C", null, false, []],
["TN-0146", "Mayerholmen", 79.2657, 12.1569, "G1", "island", 2000, 2005, "present", "C", null, false, []],
["TN-0147", "Îlot du golfe de Vilkitski (2020)", 75.56414, 58.3041, "G1", "island", 2020, 2020, "present", "A", 0.056, false, [["2019-07-03", "Sentinel-2B MSI", "in_contact", ["COPERNICUS/S2_HARMONIZED/20190703T091559_20190703T091623_T40XEJ"]], ["2020-07-24", "Sentinel-2B MSI", "island", ["COPERNICUS/S2_HARMONIZED/20200724T090559_20200724T090556_T40XEJ"]]]],
["TN-0148", "Île Boukhmeïer (остров Бухмейера)", 75.96167, 60.42, "G1", "island", 2001, 2015, "present", "A", null, false, [["2001-08-08", "Landsat 7 ETM+", "in_contact", ["LANDSAT/LE07/C02/T1_TOA/LE07_178006_20010808"]], ["2024-07-25", "Sentinel-2A MSI", "island", ["COPERNICUS/S2_HARMONIZED/20240725T085601_20240725T085558_T40XEK", "COPERNICUS/S2_HARMONIZED/20240725T085601_20240725T085558_T41XME"]]]],
["TN-0149", "Amsler Island", -64.7611, -64.0917, "G1", "island", 2005, 2005, "present", "C", null, false, []],
["TN-0150", "Napier Island", -69.2333, -67.7833, "G5", "island", null, 1999, "present", "C", null, false, []],
["TN-0151", "Buffer Island", -69.1667, -67.3167, "G5", "island", null, 1999, "present", "C", null, false, []],
["TN-0152", "Îlot du passage Vladigerov", -66.2825, -66.8972, "G1", "island", 2000, 2013, "present", "C", 0.05, false, []],
["TN-0153", "Kaliman Island", -62.6253, -60.6622, "G1", "attached_land", 2000, 2009, "present", "C", 0.02, false, []],
["TN-0154", "Îlot nord-ouest d'Anak Krakatau (2026)", -6.0885, 105.4144, "V", "island", 2026, 2026, "unknown", "C", null, false, []],
["TN-0155", "Îlot sud-est d'Anak Krakatau (2026)", -6.1098, 105.4359, "V", "island", 2026, 2026, "unknown", "C", null, false, []],
["TN-0156", "Extension d'Anak Krakatau (éruption des 4-6 septembre 2026)", -6.1, 105.416, "V", "attached_land", 2026, 2026, "present", "C", 0.328, false, []],
["TN-0157", "Extension de la côte sud-est d'Iwo Jima (Iōtō), novembre 2026", 24.759, 141.326, "V", "attached_land", 2026, 2026, "present", "A", 0.5, false, [["2026-11-21", "Sentinel-2C MSI", "new_coast", ["COPERNICUS/S2_HARMONIZED/20261121T011921_20261121T011922_T54RWN"]]]],
["TN-0158", "Oodaaq (îlot au nord de Kaffeklubben)", 83.6667, -30.6667, "S", "island", 1978, 1978, "retracted", "B", null, false, []],
["TN-0159", "ATOW1996", 83.67633, -30.64406, "S", "island", 1996, 1996, "retracted", "B", null, false, []],
["TN-0160", "83-42 (Eklipse)", 83.70144, -30.64706, "S", "island", 2003, 2003, "retracted", "B", null, false, []],
["TN-0161", "Stray Dog West (Kitaa Qeqertaq)", 83.67694, -31.18333, "S", "island", 2007, 2007, "retracted", "B", null, false, []],
["TN-0162", "Qeqertaq Avannarleq", 83.68308, -30.69783, "S", "island", 2021, 2021, "retracted", "B", null, false, []]
];
var VERSION = "0.12.1 (12 December 2026)";
var MAP_URL = "https://1newland.github.io/NewLand/";

var COLORS = {G1: '2f6db5', G2: '2f6db5', G3: '2f6db5', G4: '2f6db5', G5: '8fbbe6', V: 'c0392b', S: 'b9863b', L: '3aa6a0', T: '7d5ba6', I: '7d5ba6', M: '555555'};
var GEN = {G1: 'marine-terminating glacier retreat', G2: 'lake-terminating glacier retreat', G3: 'land-terminating glacier retreat', G4: 'emerging nunatak',
  G5: 'ice-shelf break-up', V: 'volcanism', S: 'sedimentation', L: 'lake or closed-sea level fall', T: 'coseismic uplift', I: 'isostatic uplift', M: 'mud volcano'};
var TYPES = {island: 'island', attached_land: 'attached land', zone: 'zone of diffuse gain'};
var THIS_YEAR = new Date().getFullYear();

function rec(i) { var d = DATA[i]; return {id: d[0], name: d[1], lat: d[2], lon: d[3], g: d[4], type: d[5], y0: d[6], y1: d[7], st: d[8], ev: d[9], area: d[10], first: d[11], c: d[12] || []}; }
var ENTRIES = DATA.map(function (d, i) { return rec(i); });
function byId(id) { for (var i = 0; i < ENTRIES.length; i++) { if (ENTRIES[i].id === id) return ENTRIES[i]; } return null; }
function years(e) { if (e.y0 === null && e.y1 === null) return '?'; if (e.y0 !== null && e.y1 !== null && e.y0 !== e.y1) return e.y0 + '–' + e.y1; return String(e.y1 !== null ? e.y1 : e.y0); }

// ---------- imagery ----------
// Each source: collection ids, years covered, cloud property, bands and display range.
var SOURCES = [
  {name: 'Sentinel-2', ids: ['COPERNICUS/S2_HARMONIZED'], from: 2016, to: 2100, cloud: 'CLOUDY_PIXEL_PERCENTAGE', bands: ['B4', 'B3', 'B2'], scale: 0.0001, max: 0.32},
  {name: 'Landsat 8-9 OLI', ids: ['LANDSAT/LC08/C02/T1_TOA', 'LANDSAT/LC09/C02/T1_TOA'], from: 2013, to: 2100, cloud: 'CLOUD_COVER', bands: ['B4', 'B3', 'B2'], scale: 1, max: 0.32},
  {name: 'Landsat 5 TM', ids: ['LANDSAT/LT05/C02/T1_TOA'], from: 1984, to: 2011, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 0.32},
  {name: 'Landsat 7 ETM+', ids: ['LANDSAT/LE07/C02/T1_TOA'], from: 1999, to: 2013, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 0.32},
  {name: 'Landsat 4 TM', ids: ['LANDSAT/LT04/C02/T1_TOA'], from: 1982, to: 1993, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 0.32},
  {name: 'Landsat 1-3 MSS (false colour)', ids: ['LANDSAT/LM01/C02/T1', 'LANDSAT/LM02/C02/T1', 'LANDSAT/LM03/C02/T1'], from: 1972, to: 1983, cloud: 'CLOUD_COVER', bands: ['B6', 'B5', 'B4'], scale: 1, max: 140},
  {name: 'Landsat 4-5 MSS (false colour)', ids: ['LANDSAT/LM04/C02/T1', 'LANDSAT/LM05/C02/T1'], from: 1982, to: 1993, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 140}
];

function season(lat) {               // high summer near the poles (less snow and sea ice), whole year elsewhere
  if (lat >= 60) return [7, 9];
  if (lat >= 50) return [6, 9];
  if (lat <= -60) return [1, 3];
  if (lat <= -50) return [12, 3];      // calendarRange wraps from December to March
  return [1, 12];
}
function collection(src, year, geom, months) {
  var col = ee.ImageCollection(src.ids[0]);
  for (var i = 1; i < src.ids.length; i++) col = col.merge(ee.ImageCollection(src.ids[i]));
  return col.filterBounds(geom).filterDate(ee.Date.fromYMD(year, 1, 1), ee.Date.fromYMD(year + 1, 1, 1))
    .filter(ee.Filter.calendarRange(months[0], months[1], 'month')).sort(src.cloud);
}
// The exact scenes used for the NewLand check, shown with the same bands and stretch as on the website.
var STATES = {under_ice: 'under the glacier ice', in_contact: 'in contact with the ice', island: 'surrounded by water', absent: 'no land yet',
  present: 'land present', new_coast: 'new land along the coast', nearly_isolated: 'almost isolated', nearly_gone: 'almost gone'};
function checkVisual(assets) {
  var a = assets[0], bands = ['B3', 'B2', 'B1'], scale = 1, max = 0.32;
  if (a.indexOf('S2_HARMONIZED') >= 0) { bands = ['B4', 'B3', 'B2']; scale = 0.0001; }
  else if (/LM0[123]/.test(a)) { bands = ['B6', 'B5', 'B4']; max = 140; }
  else if (/LM0[45]/.test(a)) { bands = ['B3', 'B2', 'B1']; max = 140; }
  else if (/LC0[89]/.test(a)) { bands = ['B4', 'B3', 'B2']; }
  return ee.ImageCollection(assets.map(function (id) { return ee.Image(id).resample('bilinear'); })).mosaic()
    .select(bands).multiply(scale).visualize({min: 0, max: max, gamma: 1.15});
}
// Try the sources for that year, in the summer then over the whole year, and call back with the first image found.
function findImage(year, lat, geom, done) {
  var tries = [];
  SOURCES.forEach(function (s) { if (year >= s.from && year <= s.to) { tries.push([s, season(lat)]); } });
  SOURCES.forEach(function (s) { if (year >= s.from && year <= s.to && season(lat)[0] !== 1) { tries.push([s, [1, 12]]); } });
  var k = 0;
  function next() {
    if (k >= tries.length) { done(null); return; }
    var s = tries[k][0], m = tries[k][1]; k++;
    var col = collection(s, year, geom, m);
    col.size().evaluate(function (n, err) {
      if (err || !n) { next(); return; }
      var img = ee.Image(col.first());
      ee.Dictionary({date: ee.Date(img.get('system:time_start')).format('YYYY-MM-dd'), cloud: img.get(s.cloud), id: img.get('system:index')}).evaluate(function (info) {
        done({src: s, image: img, info: info || {}});
      });
    });
  }
  next();
}
function visual(found) {
  var s = found.src;
  return found.image.select(s.bands).multiply(s.scale).visualize({min: 0, max: s.max, gamma: 1.15});
}

// ---------- user interface ----------
var leftMap = ui.Map(), rightMap = ui.Map();
[leftMap, rightMap].forEach(function (m) { m.setOptions('SATELLITE'); m.setControlVisibility({layerList: false, fullscreenControl: false, mapTypeControl: false}); });
var linker = ui.Map.Linker([leftMap, rightMap]);
var split = ui.SplitPanel({firstPanel: leftMap, secondPanel: rightMap, orientation: 'horizontal', wipe: true, style: {stretch: 'both'}});
var labL = ui.Label('', {position: 'top-left', fontWeight: 'bold', backgroundColor: 'rgba(11,74,111,0.85)', color: 'white', padding: '4px 8px'});
var labR = ui.Label('', {position: 'top-right', fontWeight: 'bold', backgroundColor: 'rgba(11,74,111,0.85)', color: 'white', padding: '4px 8px'});
leftMap.add(labL); rightMap.add(labR);

var panel = ui.Panel({style: {width: '340px', padding: '10px 12px'}});
var title = ui.Label('NewLand viewer', {fontSize: '22px', fontWeight: 'bold', margin: '4px 0 2px 0'});
var intro = ui.Label('Land that appeared naturally since 1972. For the entries that NewLand checked on dated images, the two maps open on the very scenes used for the check; for the others, and for any years you choose, the least cloudy summer scenes are shown. Drag the bar on the map to compare. Version ' + VERSION + '.', {fontSize: '12px', color: '555555'});
var items = ENTRIES.map(function (e) { return {label: e.id + ' · ' + (e.name || 'unnamed') + ' (' + years(e) + ')' + (e.st === 'retracted' ? ' [retracted]' : ''), value: e.id}; });
var select = ui.Select({items: items, placeholder: 'Choose an entry', style: {stretch: 'horizontal'}});
var info = ui.Label('', {whiteSpace: 'pre-wrap', fontSize: '13px'});
var mapLink = ui.Label('', {fontSize: '13px'});
var y0box = ui.Textbox({placeholder: 'before', style: {width: '90px'}}), y1box = ui.Textbox({placeholder: 'after', style: {width: '90px'}});
var latest = ui.Checkbox('Right map: latest summer instead', false);
var showBtn = ui.Button('Show these years');
var checkBtn = ui.Button({label: 'Back to the images used for the check', style: {shown: false}});
var mode = 'check';
var statusLab = ui.Label('', {fontSize: '12px', color: '555555', whiteSpace: 'pre-wrap'});
panel.add(title).add(intro).add(select).add(info).add(mapLink)
  .add(ui.Panel([ui.Label('Before', {margin: '8px 4px 0 0'}), y0box, ui.Label('After', {margin: '8px 4px 0 8px'}), y1box], ui.Panel.Layout.flow('horizontal')))
  .add(latest).add(showBtn).add(checkBtn).add(statusLab)
  .add(ui.Label('Images: Landsat courtesy of USGS; Sentinel-2 contains modified Copernicus Sentinel data. Data: NewLand, CC BY 4.0.', {fontSize: '11px', color: '777777'}));

ui.root.clear();
ui.root.setLayout(ui.Panel.Layout.flow('horizontal'));
ui.root.add(panel); ui.root.add(split);

// All entries as coloured points on both maps.
var fc = ee.FeatureCollection(ENTRIES.map(function (e) {
  return ee.Feature(ee.Geometry.Point([e.lon, e.lat]), {style: {color: e.st === 'retracted' ? '999999' : (e.first ? '000000' : 'ffffff'), fillColor: (e.st === 'retracted' ? 'bbbbbb' : COLORS[e.g] || '2f6db5') + 'dd', pointSize: 5, width: e.first ? 2 : 1}});
}));
var pointsLayer = fc.style({styleProperty: 'style'});

var current = null;
function setLayers(map, imgLayer, marker) {
  map.layers().reset([]);
  if (imgLayer) map.layers().add(imgLayer);
  map.layers().add(ui.Map.Layer(pointsLayer, {}, 'NewLand entries'));
  if (marker) map.layers().add(marker);
}
function markerFor(e) {
  var r = Math.max(350, Math.sqrt(e.area || 0.05) * 700);
  return ui.Map.Layer(ee.Image().byte().paint(ee.FeatureCollection([ee.Feature(ee.Geometry.Point([e.lon, e.lat]).buffer(r))]), 1, 2).visualize({palette: ['ff7f2a']}), {}, 'Selected');
}
function redraw() { if (current) draw(current); }
function show(e) {
  current = e;
  ui.url.set('id', e.id);
  var geom = ee.Geometry.Point([e.lon, e.lat]);
  var zoom = e.type === 'zone' ? 9 : (e.area > 500 ? 8 : e.area > 20 ? 10 : e.area > 2 ? 12 : 13);
  // Put the entry a little above the middle, so that the swipe handle does not hide it.
  var dLat = 150 * 156543.03 * Math.cos(e.lat * Math.PI / 180) / Math.pow(2, zoom) / 111320;
  leftMap.setCenter(e.lon, e.lat - dLat, zoom); rightMap.setCenter(e.lon, e.lat - dLat, zoom);
  info.setValue(e.id + ' · ' + (e.name || 'unnamed') + '\n' + (TYPES[e.type] || e.type) + ', ' + (GEN[e.g] || e.g) + '\nEmerged: ' + years(e) + ' · status: ' + e.st + ' · evidence: ' + e.ev + (e.area ? ' · ' + e.area + ' km²' : '') + (e.first ? '\nFirst reported by NewLand' : ''));
  if (MAP_URL) { mapLink.setValue('Open the full record in the NewLand map'); mapLink.setUrl(MAP_URL + '#' + e.id); } else { mapLink.setValue(''); }
  var yb, ya;
  if (e.y0 !== null && e.y0 === e.y1) { yb = e.y0 - 1; ya = e.y1; }   // one-year events: the year before against the year itself
  else { yb = e.y0 !== null ? e.y0 : (e.y1 !== null ? e.y1 - 1 : 1990); ya = e.y1 !== null ? e.y1 : THIS_YEAR - 1; }
  yb = Math.max(1972, yb); ya = Math.min(Math.max(ya, yb + 1), THIS_YEAR);
  if (e.c.length > 1) { yb = parseInt(e.c[0][0], 10); ya = parseInt(e.c[e.c.length - 1][0], 10); }
  else if (e.c.length === 1) { ya = parseInt(e.c[0][0], 10); yb = Math.min(yb, ya - 1); }
  y0box.setValue(String(yb)); y1box.setValue(String(ya));
  mode = 'check'; checkBtn.style().set('shown', false);
  draw(e);
}
function draw(e) {   // each map gets its own ring layer: a layer can belong to one map only
  var geom = ee.Geometry.Point([e.lon, e.lat]);
  var yb = parseInt(y0box.getValue(), 10), ya = latest.getValue() ? THIS_YEAR - 1 : parseInt(y1box.getValue(), 10);
  statusLab.setValue('Looking for images…');
  var ringL = markerFor(e), ringR = markerFor(e);
  labL.setValue('Before: ' + yb + ' …'); labR.setValue('After: ' + ya + ' …');
  setLayers(leftMap, null, ringL); setLayers(rightMap, null, ringR);
  var pending = 2, msg = ['', ''];
  function finish() { pending--; if (pending === 0) statusLab.setValue(msg.join('\n') + '\nThe point marks the catalogue position; the orange ring helps to find small islands.'); }
  var useCheck = mode === 'check' && e.c.length > 0;
  function exact(img, map, ring, lab, side, k) {
    setLayers(map, ui.Map.Layer(checkVisual(img[3]), {}, side), ring);
    lab.setValue(side + ' · ' + img[0] + ' · ' + img[1] + ' (check image)');
    msg[k] = (k ? 'Right: ' : 'Left: ') + img[1] + ', ' + img[0] + ', ' + (STATES[img[2]] || img[2]) + ' (image used for the NewLand check; ' + img[3].map(function (a) { return a.split('/').pop(); }).join(', ') + ')';
    finish();
  }
  if (useCheck) {
    exact(e.c[e.c.length - 1], rightMap, ringR, labR, 'After', 1);
    if (e.c.length > 1) { exact(e.c[0], leftMap, ringL, labL, 'Before', 0); return; }
  }
  findImage(yb, e.lat, geom, function (f) {
    if (current !== e) return;
    if (f) { setLayers(leftMap, ui.Map.Layer(visual(f), {}, 'Before'), ringL); labL.setValue('Before · ' + f.info.date + ' · ' + f.src.name); msg[0] = 'Left: ' + f.src.name + ', ' + f.info.date + ' (' + f.info.id + ')'; }
    else { labL.setValue('Before · no image in ' + yb); msg[0] = 'Left: no image found in ' + yb + ' (try another year).'; }
    finish();
  });
  if (useCheck) return;
  findImage(ya, e.lat, geom, function (f) {
    if (current !== e) return;
    if (f) { setLayers(rightMap, ui.Map.Layer(visual(f), {}, 'After'), ringR); labR.setValue('After · ' + f.info.date + ' · ' + f.src.name); msg[1] = 'Right: ' + f.src.name + ', ' + f.info.date + ' (' + f.info.id + ')'; }
    else { labR.setValue('After · no image in ' + ya); msg[1] = 'Right: no image found in ' + ya + ' (try another year).'; }
    finish();
  });
}
function nearest(lon, lat) {
  var best = null, bd = 1e9;
  ENTRIES.forEach(function (e) {
    var dx = (e.lon - lon) * Math.cos(lat * Math.PI / 180), dy = e.lat - lat, d = Math.sqrt(dx * dx + dy * dy);
    if (d < bd) { bd = d; best = e; }
  });
  return bd < 0.3 ? best : null;
}
select.onChange(function (id) { var e = byId(id); if (e) show(e); });
showBtn.onClick(function () { mode = 'auto'; if (current && current.c.length) checkBtn.style().set('shown', true); redraw(); });
checkBtn.onClick(function () { if (current) show(current); });
latest.onChange(function () { mode = 'auto'; if (current && current.c.length) checkBtn.style().set('shown', true); redraw(); });
[leftMap, rightMap].forEach(function (m) { m.onClick(function (c) { var e = nearest(c.lon, c.lat); if (e) select.setValue(e.id); }); });

var start = byId(ui.url.get('id', 'TN-0124')) || byId('TN-0124') || ENTRIES[0];
ui.util.setTimeout(function () { select.setValue(start.id); }, 500);   // after the maps are drawn; triggers show()
