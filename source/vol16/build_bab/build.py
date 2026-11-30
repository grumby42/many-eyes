import json, sys

OUT = sys.argv[1]

U_MAT = "https://bahai-library.com/browne_materials_study_babi&chapter=all"
U_CORM = "https://www.bahai-library.com/231"
U_TN_M = "https://bahai-library.com/books/tn/tn.m.html"
U_TN_INTRO = "https://bahai-library.com/browne_travellers_narrative_introduction"
U_DB_FN = "https://www.bahai-library.com/books/dawnbreakers/footnotes/3/III-61-1.html"
U_SEL = "https://www.miscellanie.com/allthetexts/bab/selections/s107.html"
U_SHEIL11 = "https://www.bahai-library.com/shiel_glimpses_life_persia&chapter=11"
U_SHEIL18 = "https://www.bahai-library.com/shiel_glimpses_life_persia&chapter=18"
U_PRESS = "https://mail.bahai-library.com/first_newspaper_accounts_babism"
U_PRESS2 = "https://bahaipedia.org/Press_coverage_during_the_Ministry_of_the_B%C3%A1b"
U_EXEC = "https://www.wikiwand.com/en/articles/Execution_of_the_Bab"
U_UPRIS = "https://www.bahai-library.com/maceoin_iranica_babi_uprisings"
U_CHR1848 = "https://www.bahai-library.com/chronology/1848"
U_CHR1844 = "https://bahai-library.com/chronology/1844"
U_CHR1850 = "https://bahai-library.com/chronology/1850"
U_CHR184 = "https://bahai-library.com/chronology/184"
U_CURZ501 = "https://www.qdl.qa/archive/81055/vdc_100052785608.0x0000a1"
U_CURZ498 = "https://qdl.qa/en/archive/81055/vdc_100052785608.0x00009e"
U_MOMEN = "https://bahai-library.com/pdf/m/momen_babi_bahai_religions_1844-1944.pdf"
U_RECANT = "https://wiki.krisyotam.com/content/wikipedia_en_all_nopic_2026-03/Bab's_recantation"
U_BASTAMI = "https://en.wikipedia.org/wiki/Mull%C3%A1_%CA%BBAl%C3%ADy-i-Bast%C3%A1m%C3%AD"

eyes = [
 {"id":"bab","short":"The Báb","name":"Sayyid ʿAli Muhammad Shirazi, the Báb","life":"1819–1850",
  "role":"Merchant of Shiraz, aged 24 in May 1844, descended from the Prophet's family; from 1844 claimed to be the Báb ('gate'), and from 1848 openly the Qaʾim, the promised one of Shiʿi Islam",
  "side":"Bábí movement (founder)",
  "where":"Shiraz and Bushehr (1844–46), pilgrimage to Mecca (1844–45), Isfahan (1846–47), the fortresses of Maku (1847–48) and Chihriq (1848–50), Tabriz (July 1848, July 1850)",
  "lat":29.61,"lon":52.54,
  "waypoints":[{"lat":29.61,"lon":52.54,"label":"Shiraz, declaration, May 1844"},{"lat":21.42,"lon":39.83,"label":"Mecca, December 1844"},{"lat":32.65,"lon":51.67,"label":"Isfahan, 1846–47"},{"lat":39.29,"lon":44.45,"label":"Maku fortress, 1847–48"},{"lat":38.08,"lon":44.62,"label":"Chihriq, 1848–50"},{"lat":38.08,"lon":46.29,"label":"Tabriz, examination 1848, execution 1850"}],
  "vantage":0,"vantage_label":"the claimant, in his own writings",
  "form":"scripture, commentaries and letters (his own writings), plus a disputed recantation note",
  "language":"Arabic and Persian",
  "authenticity":"His writings survive in many manuscript copies made by followers; the earliest major work, the Qayyum al-Asmaʾ (commentary on the Sura of Joseph), was begun in 1844, and the Persian Bayan was composed at Maku in 1847–48. An unsigned, undated note of recantation printed by E. G. Browne in 1918 from Persian state papers is disputed: Abbas Amanat (1989) thought it likely fabricated by Tabriz officials, Denis MacEoin thought it may be genuine. No English translation before 1929 exists, so his words appear here only as digests.",
  "bio":"Raised by a merchant uncle in Shiraz and drawn to the Shaykhi school of Shiʿi thought, he announced in May 1844 that he was the gate to a hidden truth, and within four years claimed openly to be the awaited Qaʾim. Officials of the Qajar state and most Shiʿi clerics judged the claim heresy; his followers, the Bábís, took his writings as revelation. He spent most of his last six years in confinement and was shot in Tabriz in July 1850, aged thirty.",
  "sources":[{"title":"Excerpts from the Persian Bayan (Selections from the Writings of the Báb)","url":U_SEL},{"title":"E. G. Browne, Materials for the Study of the Babi Religion (1918), Section IV","url":U_MAT}]},

 {"id":"husayn","short":"Mulla Husayn","name":"Mulla Husayn Bushruʾi","life":"c. 1813–1849",
  "role":"Shaykhi cleric from Bushruyih in Khurasan, about 30 in 1844; the first to accept the Báb's claim; later led the Bábís at Shaykh Tabarsi",
  "side":"Bábí (first believer)",
  "where":"Shiraz (May 1844), Tehran and Khurasan (1844–48), Mashhad, then Shaykh Tabarsi in Mazandaran (1848–49)",
  "lat":29.61,"lon":52.54,
  "waypoints":[{"lat":29.61,"lon":52.54,"label":"Shiraz, May 1844"},{"lat":36.3,"lon":59.6,"label":"Mashhad, black standard, July 1848"},{"lat":36.43,"lon":52.86,"label":"Shaykh Tabarsi shrine, 1848–49"}],
  "vantage":0,"vantage_label":"the first believer, heard through others",
  "form":"no surviving writings of his own on these events; his account is known through Nabil's narrative",
  "language":"Persian (as reported)",
  "authenticity":"His story of the night of 22 May 1844 survives only as retold by Nabil Zarandi, who wrote in 1888–90 from what earlier Bábís had told him; Nabil names Mulla Husayn's own account, passed on by his companions, as the basis. The English version is Shoghi Effendi's abridged translation, The Dawn-Breakers (1932), so it is digested, not quoted.",
  "bio":"A senior pupil of the Shaykhi teacher Sayyid Kazim Rashti, he set out after his teacher's death in 1843 to look for the promised successor and found him, by his account, in a young merchant of Shiraz. He became the movement's most trusted messenger and, in 1848–49, its military leader at Tabarsi, where he was killed in February 1849.",
  "sources":[{"title":"Nabil Zarandi, The Dawn-Breakers (tr. Shoghi Effendi, 1932): footnote on the date of the declaration","url":U_DB_FN}]},

 {"id":"nabil","short":"Nabil","name":"Mulla Muhammad Zarandi, called Nabil-i Aʿzam","life":"1831–1892",
  "role":"Young Bábí from Zarand who joined the movement about 1847–48; later a follower of Bahaʾuʾllah and the community's chronicler",
  "side":"Bábí, later Bahaʾi",
  "where":"Qom and Tehran in the 1840s–50s; Baghdad, Adrianople and Acre later; wrote his history in Acre and Haifa in 1888–90",
  "lat":35.69,"lon":51.39,
  "waypoints":[{"lat":35.69,"lon":51.39,"label":"Tehran, 1840s–50s"},{"lat":33.31,"lon":44.36,"label":"Baghdad, 1850s–60s"},{"lat":32.92,"lon":35.08,"label":"Acre, writing 1888–90"}],
  "vantage":2,"vantage_label":"believer and chronicler, writing forty years on",
  "form":"narrative history (written later, from interviews and his own memory)",
  "language":"Persian",
  "authenticity":"Written 1888–90 and reviewed in part by Bahaʾuʾllah and ʿAbduʾl-Baha; the first part, to 1853, was translated and abridged by Shoghi Effendi as The Dawn-Breakers (1932), with added notes. The Persian original has not been published in full. It is the fullest believers' account and the main source for scenes such as the declaration night, Badasht and the execution; historians use it alongside Qajar chronicles and Western reports.",
  "bio":"Nabil met many of the early Bábís and collected their recollections, often naming who told him what. His narrative is devotional history, written for believers, and is the voice through which Mulla Husayn, Tahirih and the defenders of Tabarsi reach most readers. Its long distance from the events (up to 46 years) is part of its character.",
  "sources":[{"title":"The Dawn-Breakers footnotes (Bahaʾi Library Online)","url":U_DB_FN}]},

 {"id":"tahirih","short":"Tahirih","name":"Fatimih Baraghani, called Qurrat al-ʿAyn and Tahirih","life":"c. 1814–1852",
  "role":"Poet and scholar from a leading clerical family of Qazvin; one of the Báb's eighteen 'Letters of the Living', accepted without meeting him",
  "side":"Bábí",
  "where":"Karbala (1844–47), Baghdad, Qazvin (1847), Badasht (summer 1848), house arrest in Tehran (1850–52)",
  "lat":36.27,"lon":50.0,
  "waypoints":[{"lat":32.6,"lon":44.02,"label":"Karbala, 1844–47"},{"lat":36.27,"lon":50.0,"label":"Qazvin, 1847"},{"lat":36.43,"lon":55.0,"label":"Badasht, summer 1848"},{"lat":35.69,"lon":51.39,"label":"Tehran, 1850–52"}],
  "vantage":0,"vantage_label":"the radical believer, seen by friend and foe",
  "form":"some letters, treatises and poems survive; her actions are known mainly through others' accounts",
  "language":"Persian and Arabic",
  "authenticity":"Several of her letters and treatises survive in Bábí manuscript collections; many poems ascribed to her are of uncertain attribution. The scenes of her life told here come from Nabil (written 1888–90), Lady Sheil (1856) and Gobineau (1865), none of them eyewitnesses to Badasht. The date of her death, 31 August 1852, is the date given in Bahaʾi chronologies.",
  "bio":"Learned in theology at a time when few Iranian women were allowed to teach, she argued in Karbala that the Báb's claim opened a new religious age and broke with her husband's and uncle's families over it. At the gathering at Badasht in 1848 she appeared before the men unveiled, a scene told by believers as a proclamation and by opponents as scandal. She was killed in Tehran during the 1852 persecution.",
  "sources":[{"title":"Lady Sheil, Glimpses of Life and Manners in Persia (1856), ch. 18","url":U_SHEIL18}]},

 {"id":"aslan","short":"Amir Aslan Khan","name":"Amir Aslan Khan","life":"fl. 1848",
  "role":"Maternal uncle of the sixteen-year-old crown prince Naser al-Din Mirza, governor of Azerbaijan; senior official present at the Tabriz examination",
  "side":"Qajar court",
  "where":"Tabriz, July 1848",
  "lat":38.08,"lon":46.29,
  "vantage":1,"vantage_label":"official in the room, reporting to the Shah",
  "form":"report letter to Muhammad Shah (official record)",
  "language":"Persian",
  "authenticity":"An undated Persian letter to Muhammad Shah describing the examination, printed and translated by E. G. Browne in 1918 from papers in the Persian state archives (Browne's Document A). Browne judged that its writer was almost certainly Amir Aslan Khan. Its closing statement that the Báb recanted after a beating is contested by other sources, including hostile ones.",
  "bio":"As the crown prince's uncle, Amir Aslan Khan stood between the court in Tehran and the clerics of Tabriz. His letter is the nearest thing to minutes of the examination: it names the questioners, records the Báb's claims and replies, and ends with the beating and a reported recantation.",
  "sources":[{"title":"E. G. Browne, Materials for the Study of the Babi Religion (1918), Section IV, Document A","url":U_MAT}]},

 {"id":"aliasghar","short":"Shaykh al-Islam","name":"Mirza ʿAli Asghar, Shaykh al-Islam of Tabriz (with Abuʾl-Qasim al-Hasani)","life":"fl. 1848",
  "role":"Senior cleric of Tabriz; with a colleague, sealed the written ruling addressed to the Báb after the examination",
  "side":"Shiʿi clergy of Tabriz",
  "where":"Tabriz, July 1848",
  "lat":38.08,"lon":46.29,
  "vantage":1,"vantage_label":"the clerical judge",
  "form":"written legal ruling (fatwa), official record",
  "language":"Arabic and Persian",
  "authenticity":"Browne's Document B1 (1918) is a short ruling sealed by Abuʾl-Qasim al-Hasani al-Husayni and ʿAli Asghar al-Hasani al-Husayni; Browne identified ʿAli Asghar as probably the Shaykh al-Islam who had the Báb beaten. Undated, but tied by content to the 1848 examination.",
  "bio":"The ruling speaks for the clerical side of the Tabriz proceedings: it treats the Báb as an apostate whose repentance cannot be accepted and says only doubt about his sanity has postponed a death sentence. It is the clearest statement of the Shiʿi jurists' position in their own words.",
  "sources":[{"title":"E. G. Browne, Materials for the Study of the Babi Religion (1918), Section IV, Document B1","url":U_MAT}]},

 {"id":"cormick","short":"Dr Cormick","name":"Dr William Cormick","life":"c. 1820–1877",
  "role":"British physician long resident in Tabriz, attached to the crown prince's household",
  "side":"British resident in Persia",
  "where":"Tabriz",
  "lat":38.08,"lon":46.29,
  "vantage":1,"vantage_label":"the only Western visitor known to have met the Báb",
  "form":"letter (written about 21 years after the meeting)",
  "language":"English",
  "authenticity":"Extracts from his letters to the Rev. Benjamin Labaree of the American mission at Urmia, copied in the hand of the Rev. J. H. Shedd before June 1870 and printed by Browne in 1918. The letter is undated; the editor judged it written after 1862, probably in 1869 or 1870. Browne knew of no other European who met the Báb and recorded it.",
  "bio":"Cormick was sent with two Persian doctors to judge whether the Báb was sane, and later treated him after the beating. His account is short, sympathetic and personal, and stands outside both the believers' and the clerics' frames.",
  "sources":[{"title":"Dr Cormick's account of the Báb (Browne, Materials, 1918), Bahaʾi Library Online","url":U_CORM}]},

 {"id":"sipihr","short":"Sipihr","name":"Mirza Muhammad Taqi Sipihr, Lisan al-Mulk","life":"c. 1801–1880",
  "role":"Court historian to Muhammad Shah and Naser al-Din Shah",
  "side":"Qajar court",
  "where":"Tehran",
  "lat":35.69,"lon":51.39,
  "vantage":3,"vantage_label":"the court's official chronicler",
  "form":"court chronicle (Nasikh al-Tawarikh, Qajar volumes)",
  "language":"Persian",
  "authenticity":"Nasikh al-Tawarikh is the official Qajar history; its Qajar volumes were compiled in the 1850s from court information. E. G. Browne (1891) judged its account of the Tabriz examination substantially a condensation of the other court chronicles, Rawzat al-Safa and Qisas al-ʿUlama. It writes from the state's side and treats the Bábís as heretics and rebels.",
  "bio":"Sipihr wrote what the court wished remembered: a pretender put down by the ulama and the army. His chronicle is the official counterpart to Nabil's devotional history, and both are later reconstructions; reading them together shows the same events named as martyrdom on one side and rebellion on the other.",
  "sources":[{"title":"E. G. Browne, A Traveller's Narrative (1891), Note M on the four accounts of the Tabriz examination","url":U_TN_M}]},

 {"id":"sheil","short":"Justin Sheil","name":"Lieutenant-Colonel Sir Justin Sheil","life":"1803–1871",
  "role":"British envoy at the Persian court in Tehran",
  "side":"British legation",
  "where":"Tehran",
  "lat":35.69,"lon":51.39,
  "vantage":3,"vantage_label":"the British envoy, reporting by dispatch",
  "form":"diplomatic dispatches (official record)",
  "language":"English",
  "authenticity":"Dispatches to Lord Palmerston in the Foreign Office papers (The National Archives, Kew). The dispatch of 22 July 1850 on the execution was first printed in Moojan Momen, The Babi and Bahaʾi Religions 1844–1944: Some Contemporary Western Accounts (1981), so it is digested here, not quoted. Sheil was in Tehran, not Tabriz, and wrote from reports.",
  "bio":"Sheil watched the Bábí upheavals as a matter of public order and British interest. His dispatches record the official and street versions of events within days or weeks, and he passed on what crowds were saying even when he did not believe it.",
  "sources":[{"title":"Momen, The Babi and Bahaʾi Religions 1844–1944 (1981), PDF","url":U_MOMEN}]},

 {"id":"ladysheil","short":"Lady Sheil","name":"Mary Leonora Sheil (Lady Sheil)","life":"c. 1825–1869",
  "role":"Wife of the British envoy; lived in Tehran from 1849 to 1853",
  "side":"British legation",
  "where":"Tehran and its summer camps",
  "lat":35.69,"lon":51.39,
  "vantage":3,"vantage_label":"legation household in the capital",
  "form":"travel memoir (written later, published 1856)",
  "language":"English",
  "authenticity":"Glimpses of Life and Manners in Persia (London, 1856), written from her residence and partly from journal-like notes. Her chapters on the Bábís mix what she heard in Tehran with the official Tehran Gazette; she is hostile to the movement's doctrine but critical of the cruelty used against it.",
  "bio":"An Irish Catholic diplomat's wife with no reason to favour either side, she recorded the Tehran executions of 1850 and 1852 from the capital, the Zanjan siege from report, and a version of the Tabriz execution that differs from both the believers' and the British envoy's.",
  "sources":[{"title":"Glimpses of Life and Manners in Persia (1856), ch. 11","url":U_SHEIL11},{"title":"Glimpses, ch. 18","url":U_SHEIL18}]},

 {"id":"press","short":"London press","name":"The Times and other London papers","life":"1845–1853",
  "role":"Newspapers printing letters and digests of Persian news received by way of India and the Levant",
  "side":"British press",
  "where":"London, from correspondents at Bushehr and elsewhere",
  "lat":51.51,"lon":-0.13,
  "vantage":4,"vantage_label":"abroad, news by sea mail",
  "form":"newspaper reports",
  "language":"English",
  "authenticity":"The Times, 1 November 1845, p. 5, printed a letter dated Bushire, 10 August 1845; it is among the first English reports of the movement (brief German and London notices of April 1845 have also been traced). The Morning Post of 18 July 1850, p. 5, printed a report of a new sect led by 'Bab'. Texts collected by Bahaʾi Library Online and Bahaipedia from the newspaper files.",
  "bio":"The London papers knew the movement only as a curiosity from a distant country, weeks or months late. Their reports matter because they were printed at the time, without the hindsight of either believers or the Qajar chroniclers.",
  "sources":[{"title":"First newspaper accounts of Babism (compilation)","url":U_PRESS},{"title":"Bahaipedia: Press coverage during the Ministry of the Báb","url":U_PRESS2}]},

 {"id":"gobineau","short":"Gobineau","name":"Joseph Arthur, comte de Gobineau","life":"1816–1882",
  "role":"French diplomat, first secretary of the French legation in Tehran 1855–58 and minister 1862–63",
  "side":"French legation",
  "where":"Tehran (from 1855), writing in France",
  "lat":35.69,"lon":51.39,
  "vantage":4,"vantage_label":"foreign diplomat collecting the story after the fact",
  "form":"published study (secondhand, 1865)",
  "language":"French",
  "authenticity":"Les religions et les philosophies dans l'Asie centrale (Paris, 1865), which gave the first long European account of the Bábís, drawing on Persian informants and chronicles some years after the events. It is in French; digested here.",
  "bio":"Gobineau arrived five years after the execution and wrote from what Tehran told him. His book carried the Bábí story to European readers, made Tahirih famous in the West, and shaped later writers including E. G. Browne, who first heard of the Bábís through it.",
  "sources":[{"title":"E. G. Browne, introduction to A Traveller's Narrative (1891)","url":U_TN_INTRO}]},

 {"id":"browne","short":"E. G. Browne","name":"Edward Granville Browne","life":"1862–1926",
  "role":"Cambridge orientalist; travelled in Persia 1887–88; translator and editor of Bábí and Bahaʾi texts",
  "side":"British scholar",
  "where":"Persia (1887–88), Cyprus and Acre (1890), Cambridge",
  "lat":52.2,"lon":0.12,
  "waypoints":[{"lat":38.08,"lon":46.29,"label":"Tabriz, late 1887"},{"lat":29.61,"lon":52.54,"label":"Shiraz, 1888"},{"lat":32.94,"lon":35.09,"label":"Bahji near Acre, April 1890"},{"lat":52.2,"lon":0.12,"label":"Cambridge"}],
  "vantage":4,"vantage_label":"the scholar who went to see for himself",
  "form":"published translations, notes and a firsthand account of his visit (1891, 1893, 1918)",
  "language":"English",
  "authenticity":"A Traveller's Narrative (Cambridge, 1891) translates an anonymous Persian history written, Browne thought, about 1886 by a member of the community (now known to be ʿAbduʾl-Baha); Browne's introduction and notes are his own. Materials for the Study of the Babi Religion (1918) prints Cormick's letters and the Tabriz documents.",
  "bio":"Browne read Gobineau as a student, went to Persia partly to find the Bábís, and spent the rest of his career gathering their texts and their opponents'. He met Bahaʾuʾllah at Bahji in April 1890 and recorded the meeting; he also published the Azali side of the later split and the Qajar documents, which makes him a hinge between all the other witnesses.",
  "sources":[{"title":"A Traveller's Narrative, introduction (1891)","url":U_TN_INTRO},{"title":"A Traveller's Narrative, Note M","url":U_TN_M},{"title":"Materials for the Study of the Babi Religion (1918)","url":U_MAT}]},

 {"id":"curzon","short":"Curzon","name":"George Nathaniel Curzon","life":"1859–1925",
  "role":"Conservative MP and traveller; toured Persia in 1889–90; later Viceroy of India",
  "side":"British politician and writer",
  "where":"Persia (1889–90); writing in London",
  "lat":51.51,"lon":-0.13,
  "vantage":4,"vantage_label":"imperial observer, forty years on",
  "form":"published survey (1892)",
  "language":"English",
  "authenticity":"Persia and the Persian Question (London, 1892), vol. 1, pp. 496–504, drawing on Browne, Gobineau and his own enquiries. Page images and transcription are in the Qatar Digital Library from the British Library copy.",
  "bio":"Curzon wrote as a strategist assessing Persia's stability, not as a student of religion, and expected little from the Bábís politically. Even so his chapter rejects the charge that they were revolutionaries by creed and praises their courage, a judgement often quoted by later Bahaʾis.",
  "sources":[{"title":"Curzon, Persia and the Persian Question, p. 498 (QDL)","url":U_CURZ498},{"title":"Curzon, Persia and the Persian Question, p. 501 (QDL)","url":U_CURZ501}]},
]

E = []
def e(date_iso, date_display, precision, eye, place, headline, digest, quote, confidence, source_kind, source_note):
    E.append(dict(date_iso=date_iso, date_display=date_display, precision=precision, eye=eye, place=place,
                  headline=headline, digest=digest, quote=quote, confidence=confidence,
                  source_kind=source_kind, source_note=source_note))

e("1844-05-22","Evening of Wednesday 22 May 1844 (eve of 5 Jumada al-Ula 1260)","day","husayn","Upper room of a house in Shiraz",
  "A traveller from Khurasan is told the gate has come",
  "In the story Mulla Husayn later told his companions, a young merchant met him outside the city gate, took him home, and after the evening prayer declared himself the Báb, the awaited gateway to the hidden Imam. Mulla Husayn had come with private tests in mind; by his account the host met them unasked, began writing a commentary on the Sura of Joseph before him, and kept him talking until dawn. The telling reached print only through Nabil, who wrote it down more than forty years later.",
  "","approx","secondhand",
  "Nabil, The Dawn-Breakers (written 1888–90; English 1932), ch. 3; date from the Persian Bayan as cited in its footnote.")
e("1844-05-22","Eve of 5 Jumada al-Ula 1260 (as dated by the Báb in 1847–48)","day","bab","Shiraz (recalled at Maku)",
  "The Báb fixes his own beginning to the minute",
  "In the Persian Bayan, written in confinement at Maku about three and a half years later, the Báb dated the start of his mission to two hours and eleven minutes into the eve of the fifth of Jumada al-Ula 1260, which he called the year 1270 of Muhammad's mission. In Gregorian terms that is the evening of 22 May 1844. It is the only exact dating of the night by the claimant himself.",
  "","verified","later firsthand",
  "Persian Bayan, Vahid 2, Bab 7, as cited in the Dawn-Breakers footnote (III, p. 61, n. 1) and translated in Selections from the Writings of the Báb, p. 107.")
e("1844-07","Summer 1844 (c. Rajab 1260)","month","nabil","Shiraz",
  "Eighteen 'Letters of the Living' are sent out",
  "Nabil's history says that over the following weeks seventeen men came to Shiraz and accepted the claim, and an eighteenth, the woman scholar later called Tahirih, was counted among them by letter from Karbala without ever meeting the Báb. Before leaving on pilgrimage the Báb sent them to their home provinces with instructions not yet to name him. One of them, Mulla ʿAli Bastami, carried the news to the Shiʿi shrine cities of Iraq.",
  "","approx","secondhand",
  "Dawn-Breakers chs. 3–4 (Nabil, 1888–90); dating 'c. July–August 1844' from Bahaʾi Library chronology.")
e("1844-09-10","10 September 1844","day","bab","Shiraz to Bushehr",
  "Leaving Shiraz for the pilgrimage to Mecca",
  "With Quddus, the last of the eighteen, and an Ethiopian servant, the Báb left Shiraz for the Gulf port of Bushehr, arriving about 19 September, and sailed for Arabia in early October. Believers' chronologies record a rough two-month voyage. The journey is known only from later Bábí and Bahaʾi accounts, not from a diary.",
  "","approx","secondhand",
  "Bahaʾi Library chronology 1844 (10 Sept. departure; sailing 2 or 3 Oct.), drawing on Nabil and Balyuzi.")
e("1844-12-20","c. 20–24 December 1844 (Dhuʾl-Hijja 1260)","range","bab","The Kaʿba, Mecca",
  "At the Kaʿba, believers say, the claim is spoken",
  "By Bahaʾi accounts the Báb reached Mecca about 12 December, performed the pilgrimage rites, and then, holding the ring of the Kaʿba's door, announced to those present that he was the one they awaited; he also wrote to the Sharif of Mecca. No Meccan or Ottoman record of such a scene is known. Chronologies differ by a few days over the date.",
  "","approx","secondhand",
  "Bahaʾi Library chronology 1844 (arrival 12 Dec.; proclamation dated 20–21 or 24 Dec.).")
e("1845-06-23","Evening of 23 June 1845 (as reported from Bushehr)","day","nabil","Shiraz",
  "Beards burned in Shiraz: the first public punishment",
  "Nabil tells how Quddus and Mulla Sadiq Khurasani, having added the Báb's new formula to the call to prayer in Shiraz, were seized on the governor's orders, their beards burned, their noses pierced and led through the streets, then expelled. His account was written four decades later; a letter written in August 1845 (see the London press, below) describes the same punishment within weeks.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 8 (Nabil); date of the arrests from the Bushehr letter printed in The Times, 1 Nov. 1845.")
e("1845-06","Summer 1845 (Jumada al-Akhira–Rajab 1261)","month","bab","Bushehr road and Shiraz",
  "Back from Arabia, arrested and made to speak in the mosque",
  "Returning by sea to Bushehr, the Báb was met by the governor's horsemen and taken to Shiraz, where Governor Husayn Khan had him struck in the face and placed under his uncle's surety. Believers' accounts say he was then made to address the congregation in the Vakil mosque and that he denied claiming to be the representative of the Imam in the sense his accusers meant. Opponents and believers read that statement differently.",
  "","approx","secondhand",
  "Dawn-Breakers chs. 8–9 (Nabil); Bahaʾi Library chronology (21 June 1845 in Bushehr).")
e("1845-11-01","Saturday 1 November 1845 (letter dated Bushire, 10 August)","day","press","London (from Bushehr)",
  "The Times prints a Persian 'impostor' story from Bushehr",
  "The Times printed a letter from Bushehr reporting that a merchant lately back from Mecca claimed to be one of Muhammad's successors and had followers. Four men in Shiraz who repeated his profession of faith were found guilty, beards burned, faces blackened and paraded, and the mullahs sent men to Bushehr to seize the claimant, who denied the charge of apostasy at his trial. It reached London about eleven weeks after it was written, by way of India.",
  "unpardonable blasphemy","verified","firsthand",
  "The Times, 1 Nov. 1845, p. 5, as transcribed in the compilation of first newspaper accounts; the Bradford Observer, 6 Nov. 1845, explains the letter came via India.")
e("1846-09","September 1846 (Ramadan 1262)","month","bab","Shiraz to Isfahan",
  "Leaving Shiraz for Isfahan under a governor's protection",
  "After more than a year under watch in Shiraz, the Báb left the city as cholera struck it in the late summer of 1846 and made for Isfahan, where the Georgian-born governor Manuchihr Khan, Muʿtamad al-Dawla, received him and kept him in his own residence. Nabil describes the governor as convinced by the visitor; court sources say little. The governor's death in early 1847 ended the shelter.",
  "","approx","secondhand",
  "Dawn-Breakers chs. 10–11 (Nabil); month from Bahaʾi chronologies.")
e("1847-07","July 1847 (Rajab–Shaʿban 1263)","month","bab","Maku fortress, near the Ottoman and Russian frontiers",
  "Sent to a frontier fortress at the edge of the empire",
  "On the orders of Muhammad Shah's chief minister Hajji Mirza Aqasi, the Báb was taken north and confined in the mountain fortress of Maku in Azerbaijan, in country whose Kurdish warden and people were expected to have no sympathy for him. Believers record that the warden softened and visitors came. It was here, with time and copyists, that he wrote the Persian Bayan.",
  "","approx","secondhand",
  "Bahaʾi Library chronology (arrival at Maku, July 1847); Dawn-Breakers ch. 13.")
e("1848-01","Maku, late 1847–early 1848 (1263–64)","range","bab","Maku fortress",
  "Writing a new law: the Persian Bayan",
  "In the Persian Bayan the Báb set out a new religious law and calendar in place of the Islamic one, presented his own coming as a resurrection of the previous religion, and spoke repeatedly of a greater figure to follow, 'He whom God shall make manifest'. It is the text in which he also dated the night of 22 May 1844. Opponents later cited such works as proof of apostasy; believers read them as revelation.",
  "","approx","firsthand",
  "Selections from the Writings of the Báb, Persian Bayan excerpts; composition at Maku per the Dawn-Breakers and standard chronologies.")
e("1848-04-10","10 April 1848","day","bab","Chihriq fortress, near Salmas",
  "Moved to Chihriq, which believers called the Grievous Mountain",
  "The Báb was removed from Maku on 9 April 1848 and placed in the fortress of Chihriq, further from the Russian border, under a stricter warden. Believers' accounts say Russian representations about his nearness to the frontier lay behind the move. He would leave Chihriq only twice more: for the examination in Tabriz that summer and for his execution two years later.",
  "","approx","secondhand",
  "Bahaʾi Library chronology 1848 (9–10 April).")
e("1848-06-26","c. 26 June – 17 July 1848","range","tahirih","Badasht, near Shahrud",
  "At Badasht she appears unveiled, and the old law is declared ended",
  "About eighty Bábís met for some three weeks in gardens at the hamlet of Badasht, among them Quddus, Tahirih and Mirza Husayn ʿAli Nuri (later Bahaʾuʾllah), who rented the gardens. In Nabil's later telling Tahirih entered the assembly without a veil, some present fled in shock, and the meeting proclaimed the end of Islamic law. Believers remember it as the break with the past; opponents later used it as evidence of immorality.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 16 (Nabil, 1888–90, not present); dates from Bahaʾi Library chronology 1848 (22 days).")
e("1848-07","Last week of July 1848 (late Shaʿban 1264)","range","aslan","Governor's residence, Tabriz",
  "The examination: the crown prince presides, the clerics question",
  "Writing to the Shah, Amir Aslan Khan reported that the Báb was brought in chains, that the chief mujtahid of Tabriz declined to renew the debate, and that three mullas questioned him before the sixteen-year-old crown prince Naser al-Din Mirza. Asked about his writings and claims, the Báb answered that he was the Imam's vicegerent and the Báb, and of his disputed words said only that they had been spoken by the one who spoke them. The letter ends with the beating and a reported recantation.",
  "He uttered them who uttered them","verified","official record",
  "Browne, Materials (1918), Section IV, Document A, Browne's English translation; month from Bahaʾi Library chronology 1848.")
e("1848-07","Late July 1848","range","bab","Tabriz",
  "A recantation note, undated and unsigned",
  "Among the Persian state papers Browne found an unsigned, unsealed, undated note in which the writer renounces any superhuman claim and asks God's forgiveness; Browne thought it in the Báb's hand. Abbas Amanat (1989) judged it probably fabricated by the Tabriz officials; Denis MacEoin (1992) argued it may be genuine. Hostile writers, among them Karim Khan Kirmani and Mamaqani's son, nonetheless state that the Báb did not recant, and believers deny it.",
  "I ask forgiveness of God my Lord","approx","official record",
  "Browne, Materials (1918), Document B; positions from the summary of Amanat 1989, MacEoin 1992 and others in 'Báb's recantation'.")
e("1848-07","Late July 1848","range","aliasghar","Tabriz",
  "The clerics' ruling: repentance refused, sentence postponed",
  "A short ruling sealed by two Tabriz clerics told Sayyid ʿAli Muhammad that as an apostate his repentance would not be accepted, and that only a doubt about his sanity had put off the sentence of death. Browne judged that one sealer, ʿAli Asghar, was probably the Shaykh al-Islam who had him beaten on the soles of the feet. It is the jurists' position in their own words.",
  "incorrigible apostate","verified","official record",
  "Browne, Materials (1918), Section IV, Document B1, Browne's translation.")
e("1848-07","Late July 1848 (letter written c. 1869–70)","range","cormick","Tabriz",
  "A doctor is sent to decide if he is sane",
  "Cormick wrote that he and two Persian doctors were ordered to report whether the Báb was of sound mind; the Báb answered him only once, on Cormick's saying that he was not a Muslim. Later he was called to treat a wound to the face, struck by an attendant during the beating, and found him a gentle, soft-spoken man who asked little. He heard that the Báb had been reading the Bible in prison. He wrote this about twenty-one years later.",
  "He was a very mild and delicate-looking man, rather small in stature","verified","later firsthand",
  "Cormick to Rev. B. Labaree, undated, copied before June 1870; printed in Browne, Materials (1918), Document I.")
e("1848-07","Late July 1848 (as told 1888–90)","range","nabil","Tabriz",
  "The believers' telling: 'I am the Qaʾim'",
  "Nabil's account has the Báb enter the assembly and, asked who he claimed to be, announce three times that he was the promised Qaʾim whose coming they had awaited for a thousand years. The clerics then quiz him on grammar and law and mock his answers, and the crown prince keeps aloof. Nabil does not mention any recantation. His account was written forty years later from survivors' memories.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 17 (Nabil); compared with the court chronicles in Browne, Traveller's Narrative (1891), Note M.")
e("1848-07","1263 AH (as dated by the court chronicle)","year","sipihr","Tehran (chronicle)",
  "The court chronicle places the trial in the wrong year",
  "Sipihr's Nasikh al-Tawarikh tells the examination as a scholarly rout of a pretender, much as two other court histories do, and places it in 1263, a year that ended on 8 December 1847. Browne, comparing all four Persian accounts in 1891, judged Sipihr's a condensation of the others and doubted the date, since the Báb was not brought to Tabriz until 1848. The episode thus survives in two official versions, a believers' version and a doctor's letter.",
  "","approx","secondhand",
  "Browne, A Traveller's Narrative (1891), Note M.")
e("1848-07-21","21 July 1848","day","husayn","Mashhad, Khurasan",
  "Mulla Husayn raises a black standard and marches west",
  "Nabil records that Mulla Husayn left Mashhad with some two hundred companions under a black standard, a sign associated in Shiʿi tradition with the coming of the Mahdi from Khurasan. The column's aim, by believers' accounts, was to reach the Báb or join the other Bábís; to the authorities of Mazandaran it was an armed band. The march ended at the shrine of Shaykh Tabarsi.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 19 (Nabil); date from Bahaʾi Library chronology 1848.")
e("1848-09-12","12 September 1848","day","sipihr","Tabriz and Tehran",
  "Muhammad Shah dies; the young examiner becomes Shah",
  "Muhammad Shah died on 4 September 1848, and his son Naser al-Din, who had sat over the Báb's examination in Tabriz six weeks earlier, was proclaimed Shah there on 12 September before travelling to Tehran. The chief minister Aqasi fell, and Mirza Taqi Khan, the Amir Kabir, took his place. The new government would treat the Bábí risings as rebellion.",
  "","approx","official record",
  "Dates from Bahaʾi Library chronology 1848; succession as recorded in the court chronicles.")
e("1848-10-12","12–13 October 1848 (14 Dhuʾl-Qaʿda 1264)","day","husayn","Shrine of Shaykh Tabarsi, Mazandaran",
  "Taking refuge at the shrine of Shaykh Tabarsi",
  "After clashes near Barfurush, Mulla Husayn's company fortified the shrine of Shaykh Tabarsi in the forest of Mazandaran, later joined by Quddus. The Encyclopaedia Iranica dates the start to 14 Dhuʾl-Qaʿda 1264, 13 October 1848; Bahaʾi chronologies give 12 October. Government forces began a regular siege that winter.",
  "","approx","secondhand",
  "MacEoin, 'Babism ii. Babi executions and uprisings', Encyclopaedia Iranica; Bahaʾi Library chronology 1848.")
e("1849-02-02","2 February 1849","day","husayn","Shaykh Tabarsi",
  "Mulla Husayn is killed leading a night sortie",
  "According to Nabil, soon after midnight Mulla Husayn led a sortie of three hundred and thirteen men against the besiegers and was shot in the chest; he died inside the fort and was buried in the shrine. The number echoes the 313 companions of the Mahdi in Shiʿi tradition. He was in his mid-thirties.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 20 (Nabil); Bahaʾi Library chronology 1849.")
e("1849-05-10","9–16 May 1849 (16 Jumada al-Akhira 1265)","range","nabil","Shaykh Tabarsi and Barfurush",
  "Tabarsi ends under a promise of safety, then executions",
  "After seven months, the surviving defenders left the shrine on a sworn promise of safe conduct and most were then killed or taken prisoner; Nabil and the Iranica both describe the end as a ruse. On 16 May Quddus was put to death in the square of Barfurush. Iranica gives no total but notes heavy losses on both sides.",
  "","approx","secondhand",
  "MacEoin, Encyclopaedia Iranica (end 9 May 1849); Dawn-Breakers ch. 21; Bahaʾi Library chronology (10 and 16 May 1849).")
e("1850-02-20","c. 19–20 February 1850","range","ladysheil","Tehran",
  "Seven Bábís executed in Tehran after refusing to recant",
  "Lady Sheil wrote that seven Bábís were put to death in Tehran on a charge of plotting against the chief minister, which she thought a pretext, and that each was offered his life if he would repeat the Muslim creed and refused. She had arrived in Persia only months before. Believers remember them as the Seven Martyrs of Tehran.",
  "for an alleged conspiracy against the life of the Prime Minister","verified","later firsthand",
  "Glimpses of Life and Manners in Persia (1856), ch. 11, pp. 180–81; date from Bahaʾi Library chronology 1850.")
e("1850-05-13","From c. 13 May 1850 (Rajab 1266)","range","ladysheil","Zanjan (from report in Tehran)",
  "Zanjan: half a town holds out against the army",
  "Lady Sheil described a Bábí stand in Zanjan, led by a respected mulla (Hujjat), against troops and artillery sent from Tehran, and said the defenders fought from street to street for months. The siege ran from May 1850 to early January 1851. Iranica gives between 1,000 and 1,800 Bábí dead and notes that the town was almost evenly divided between Bábís and their opponents.",
  "for several months they defended themselves","verified","later firsthand",
  "Glimpses (1856), ch. 11, p. 181; dates from Bahaʾi Library chronology; casualty range from MacEoin, Encyclopaedia Iranica.")
e("1850-06-21","27 May – 21 June 1850 (Rajab–Shaʿban 1266)","range","nabil","Nayriz, Fars",
  "Nayriz: Vahid's stand ends under a promise of safety",
  "Sayyid Yahya Darabi, called Vahid, a learned cleric once sent by the Shah to examine the Báb, came to Nayriz, gathered followers in the old fort of Khwaja and held it against the governor's forces. On 17 June he accepted a written promise of safety and left; the remaining defenders were killed and he himself was put to death on 29 June. Iranica gives about 500 Bábí dead, and describes long-standing local tensions with the governor as part of the cause.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 22 (Nabil); MacEoin, Encyclopaedia Iranica; Bahaʾi Library chronology 1850.")
e("1850-07-08","Night of 8–9 July 1850","day","nabil","Barracks prison, Tabriz",
  "The last night: a young follower asks to die with him",
  "Brought from Chihriq to Tabriz, the Báb was held in a cell by the barracks square. Nabil tells how a young man of Tabriz, Mirza Muhammad ʿAli Zunuzi, called Anis, threw himself at his feet and begged not to be parted from him, and was condemned with him after refusing to recant. The scene comes from Bábí memory, written down four decades later.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 23 (Nabil).")
e("1850-07-09","Tuesday 9 July 1850 (28 Shaʿban 1266)","day","nabil","Barracks square, Tabriz",
  "The execution, as believers tell it",
  "In Nabil's account an Armenian Christian regiment under Sam Khan fired on the Báb and Anis, suspended by ropes against a wall before a large crowd; when the smoke cleared Anis stood unhurt and the Báb was gone, found back in his cell finishing what he had been saying to his secretary. Sam Khan refused to fire again, and a Muslim regiment shot both at a second volley. Believers regard the first volley as a sign; Nabil's version was written about forty years later.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 23 (Nabil, 1888–90; English 1932); date as given in Bahaʾi chronologies.")
e("1850-07-18","Thursday 18 July 1850","day","press","London",
  "The Morning Post reports a new book to replace the Koran",
  "Nine days after the execution, and without knowing of it, the Morning Post reported that a new sect had arisen in Persia under a man called Bab, who had written a book meant to replace the Koran, claimed several thousand converts, and that eighteen of his followers had been publicly beheaded on the Shah's order. Such news was weeks old on arrival.",
  "","approx","firsthand",
  "Morning Post, 18 July 1850, p. 5, as summarised on Bahaipedia's press-coverage page.")
e("1850-07-22","22 July 1850 (dispatch on the execution of 9 July)","day","sheil","British legation, Tehran",
  "The British envoy reports the volley and the crowd's verdict",
  "Writing to Palmerston from Tehran thirteen days later, Sheil reported that after the first volley, when smoke and dust cleared, the Báb could not be seen, that the populace was proclaiming he had gone up to the skies, and that the balls had broken the ropes; he was found and shot. Sheil was not present and wrote from report. The dispatch stayed in the Foreign Office files until 1981.",
  "","verified","official record",
  "Sheil to Palmerston, 22 July 1850 (FO 60), printed in Momen (1981); wording as summarised in 'Execution of the Báb'.")
e("1850-07-09","July 1850 (published 1856)","day","ladysheil","Tehran (from report)",
  "Lady Sheil's version: he ran to the guard-room",
  "Lady Sheil wrote that soldiers were ordered to despatch the Báb by a volley, that none of the balls struck him, and that he ran, not towards the bazaar, where she thought he might have escaped, but into the guard-room, where he was found, brought out and shot. She added that his body was thrown into the town ditch. Her version, written six years later from Tehran talk, is closer to the officials' than to the believers'.",
  "ordered to despatch Bāb by a volley","verified","secondhand",
  "Glimpses (1856), ch. 11, pp. 177–78.")
e("1850-12-29","29 December 1850 – early January 1851","range","nabil","Zanjan",
  "Hujjat dies of wounds; Zanjan falls",
  "Nabil records that Hujjat, the mulla who led the Zanjan Bábís, died of his wounds on 29 December 1850 and that the remaining defenders surrendered or were overrun in early January 1851, after which many were executed. The siege had lasted nearly eight months. Lady Sheil heard that the defenders died at their posts.",
  "","approx","secondhand",
  "Dawn-Breakers ch. 24 (Nabil); Bahaʾi Library chronology 1850–51.")
e("1852-08-15","Sunday 15 August 1852","day","ladysheil","Niyavaran, the Shah's summer camp near Tehran",
  "Three or four Bábís attack the Shah on the hunting road",
  "Lady Sheil described how a few Bábís came up to Naser al-Din Shah during a ride, under cover of presenting a petition, and fired at him; he was thrown from his horse, slightly wounded, and the attackers were seized. She reported a wider plot and about thirty executions, and that the alleged chief conspirator, Sulayman Khan, was tortured before death. Bahaʾi sources describe the attack as the act of a few individuals.",
  "","verified","later firsthand",
  "Glimpses (1856), ch. 18; date from Bahaʾi chronologies.")
e("1852-08-31","31 August 1852 (as dated in Bahaʾi chronologies)","day","tahirih","Tehran",
  "Tahirih is put to death in a Tehran garden",
  "Held under house arrest in Tehran since 1850, Tahirih was killed secretly in the persecution that followed the attempt on the Shah. Lady Sheil wrote that the woman the Bábís venerated as a prophetess was strangled, and called it a cruel and useless deed.",
  "a cruel and useless deed","approx","secondhand",
  "Glimpses (1856), ch. 18; date per Bahaʾi chronologies (August 1852 in Bahaʾi Library chronology).")
e("1852-08","Late August 1852","month","nabil","Siyah Chal prison, Tehran",
  "Bahaʾuʾllah chained in the Black Pit",
  "Among those arrested after the attempt was Mirza Husayn ʿAli Nuri, who had hosted Badasht. He was held for some four months in the underground prison known as the Siyah Chal, then released for lack of evidence and exiled to Baghdad in January 1853. He later wrote that in that prison he first became conscious of his own mission; believers date the beginning of the Bahaʾi Faith from there.",
  "","approx","secondhand",
  "Bahaʾi Library chronology 1852–53; Nabil's narrative closes with these events.")
e("1863-04-21","21 April – 2 May 1863","range","curzon","Najibiyya garden (Ridvan), Baghdad",
  "Epilogue: in Baghdad, a new claim among the exiles",
  "On the eve of his removal from Baghdad, Bahaʾuʾllah spent twelve days in a garden by the Tigris, where believers date his announcement to companions that he was the one the Báb had foretold. Curzon, writing in 1892, summarised the outcome: Bahaʾuʾllah claimed to be 'He whom God shall manifest', and a dissension followed with his half-brother Mirza Yahya, Subh-i Azal, whom many had recognised as the Báb's successor.",
  "","approx","secondhand",
  "Curzon, Persia and the Persian Question (1892), i, p. 498; dates as in Bahaʾi chronologies.")
e("1865","1865 (Paris)","year","gobineau","Paris",
  "Gobineau gives Europe the Bábí story",
  "In Les religions et les philosophies dans l'Asie centrale, Gobineau told the rise and suppression of the Bábís at length from Persian informants and chronicles, including the Tabriz execution, the sieges and the death of Qurrat al-ʿAyn, whom he presented as a figure of great learning and beauty. He wrote fifteen years after the execution, and his sources were in Tehran rather than Tabriz. The book became the main European account for a generation.",
  "","approx","secondhand",
  "Gobineau, Les religions et les philosophies dans l'Asie centrale (1865), as discussed by Browne, Traveller's Narrative introduction (1891).")
e("1888-10","1887–88 (returned to England October 1888)","range","browne","Tabriz, Zanjan, Shiraz, Shaykh Tabarsi",
  "A Cambridge scholar goes looking for the Bábís",
  "Browne crossed into Persia in late 1887 and, by his own account, visited Zanjan, Tabriz, Shiraz and the shrine of Shaykh Tabarsi before returning to England in October 1888; he went to Shiraz because it was the Báb's birthplace. Along the way he sought out believers who still met in secret. His travel book followed in 1893.",
  "","verified","later firsthand",
  "Browne, introduction to A Traveller's Narrative (1891).")
e("1890-04-15","Tuesday 15 – Sunday 20 April 1890","range","browne","Bahji, near Acre",
  "Browne meets Bahaʾuʾllah",
  "Browne stayed at Bahji from 15 to 20 April 1890 and was admitted four times to Bahaʾuʾllah, then about seventy-two, whose face, he wrote, he could never forget though he could not describe it. There he received a manuscript history of the Báb, which he published in 1891 as A Traveller's Narrative. It is the only Western firsthand description of Bahaʾuʾllah.",
  "The face of him on whom I gazed I can never forget","verified","firsthand",
  "Browne, introduction to A Traveller's Narrative (1891).")
e("1891","1891 (Cambridge)","year","browne","Cambridge",
  "A Traveller's Narrative sets the four Tabriz accounts side by side",
  "Browne published his translation of the anonymous Persian history given him at Bahji, written, he thought, about 1886, with notes comparing it to the court chronicles. In Note M he laid out the Tabriz examination from Rawzat al-Safa, Qisas al-ʿUlama, Nasikh al-Tawarikh and the Bábí Tarikh-i Jadid, and remarked how far they agreed and differed, much as this chapter does.",
  "","verified","secondhand",
  "Browne, A Traveller's Narrative (1891), introduction and Note M.")
e("1892","1892 (London)","year","curzon","London",
  "Curzon: 'tales of magnificent heroism', not a conspiracy",
  "In his survey of Persia, Curzon divided Bábí history into persecution, retreat and schism, rejected the view that the movement was a political conspiracy by creed, and said the massacres had given it a vitality nothing else could. He wrote that the Bábís were as loyal as any other subjects of the Shah and judged the charges of communism and immorality unfounded. His chapter drew on Browne and Gobineau.",
  "Tales of magnificent heroism illumine the blood-stained pages of Babi history","verified","secondhand",
  "Curzon, Persia and the Persian Question (1892), i, pp. 498, 501 (Qatar Digital Library transcription).")

claims = [
 {"date_iso":"1844-05-22","date_display":"22 May 1844","eye":"husayn","claim":"Heard the host declare himself the Báb and saw him write a commentary unbidden; told by Mulla Husayn, first written by Nabil 1888–90","form":"oral history","evidence":"Nabil, The Dawn-Breakers, ch. 3","confidence":"approx"},
 {"date_iso":"1844-05-22","date_display":"eve of 5 Jumada I 1260","eye":"bab","claim":"Dated the beginning of his mission to 2 hours 11 minutes into that evening; written at Maku c. 1847–48","form":"scripture","evidence":"Persian Bayan 2:7","confidence":"verified"},
 {"date_iso":"1844-12-20","date_display":"Dec. 1844","eye":"bab","claim":"Proclaimed himself the Qaʾim at the Kaʿba, by believers' later accounts; no Meccan record known","form":"other","evidence":"Bahaʾi chronologies after Nabil","confidence":"approx"},
 {"date_iso":"1845-08-10","date_display":"letter of 10 Aug. 1845, printed 1 Nov. 1845","eye":"press","claim":"A returned pilgrim claims to be Muhammad's successor; followers punished in Shiraz for 'unpardonable blasphemy'","form":"newspaper","evidence":"The Times, 1 Nov. 1845, p. 5","confidence":"verified"},
 {"date_iso":"1848-06-26","date_display":"summer 1848","eye":"tahirih","claim":"Appeared unveiled at Badasht; the gathering announced the end of Islamic law (as told 1888–90 by Nabil, not present)","form":"oral history","evidence":"Dawn-Breakers, ch. 16","confidence":"approx"},
 {"date_iso":"1848-07","date_display":"July 1848","eye":"aslan","claim":"Reported that the Báb claimed to be the Imam's vicegerent and the Báb, then recanted after a beating","form":"report","evidence":"Browne, Materials (1918), Doc. A","confidence":"verified"},
 {"date_iso":"1848-07","date_display":"July 1848","eye":"aliasghar","claim":"Ruled him an apostate whose repentance could not be accepted; death postponed only for doubt of sanity","form":"court record","evidence":"Browne, Materials (1918), Doc. B1","confidence":"verified"},
 {"date_iso":"1848-07","date_display":"July 1848","eye":"bab","claim":"Unsigned recantation asking God's forgiveness; attribution disputed (Amanat: likely forged; MacEoin: possibly genuine)","form":"other","evidence":"Browne, Materials (1918), Doc. B","confidence":"approx"},
 {"date_iso":"1848-07","date_display":"July 1848, written c. 1869–70","eye":"cormick","claim":"Found him mild and gentle; sent to judge his sanity and treated his face after the bastinado; written about 21 years later","form":"letter","evidence":"Cormick to Labaree; Browne, Materials (1918)","confidence":"verified"},
 {"date_iso":"1848-07","date_display":"July 1848, told 1888–90","eye":"nabil","claim":"The Báb declared to the assembly that he was the promised Qaʾim; no recantation mentioned","form":"oral history","evidence":"Dawn-Breakers, ch. 17","confidence":"approx"},
 {"date_iso":"1850-07-09","date_display":"9 July 1850, told 1888–90","eye":"nabil","claim":"After the first volley the Báb was found unharmed in his cell; a second regiment killed him","form":"oral history","evidence":"Dawn-Breakers, ch. 23","confidence":"approx"},
 {"date_iso":"1850-07-22","date_display":"22 July 1850","eye":"sheil","claim":"Reported that after the first volley the Báb was not to be seen, the crowd said he had risen to the skies, the balls had cut the ropes","form":"report","evidence":"Sheil to Palmerston, FO 60; printed Momen 1981","confidence":"verified"},
 {"date_iso":"1850-07-09","date_display":"July 1850, published 1856","eye":"ladysheil","claim":"Wrote that no ball struck him at the first volley and he ran into the guard-room before being shot","form":"other","evidence":"Glimpses (1856), ch. 11","confidence":"verified"},
 {"date_iso":"1852-08-31","date_display":"Aug. 1852, published 1856","eye":"ladysheil","claim":"Reported the venerated 'prophetess' strangled in the 1852 executions, 'a cruel and useless deed'","form":"other","evidence":"Glimpses (1856), ch. 18","confidence":"verified"},
 {"date_iso":"1890-04-15","date_display":"15–20 April 1890","eye":"browne","claim":"Met Bahaʾuʾllah four times at Bahji and received the anonymous history of the Báb","form":"other","evidence":"Traveller's Narrative (1891), introduction","confidence":"verified"},
 {"date_iso":"1892","date_display":"1892","eye":"curzon","claim":"Judged the Bábís not revolutionaries by creed and praised their courage under persecution","form":"other","evidence":"Persia and the Persian Question, i, 498–501","confidence":"verified"},
]
claims.sort(key=lambda c: c["date_iso"])

convergences = [
 {"date":"1844-05-22","label":"The declaration night in Shiraz, 22 May 1844","eyes":["bab","husayn","nabil"],
  "note":"No account was written that night. The Báb's own dating comes from the Persian Bayan about three and a half years later; Mulla Husayn's scene reaches us only through Nabil, forty-four years later. They agree on the evening; the Báb gives the minute, Nabil gives the conversation."},
 {"date":"1845-06-23","label":"The first punishments in Shiraz, June 1845","eyes":["press","nabil","bab"],
  "note":"A Bushehr letter printed in The Times within months and Nabil's history four decades later describe the same beard-burning, one calling the victims followers of an impostor, the other naming them as early believers. The Times letter also records the claimant's denial before his judges, which believers and opponents read differently."},
 {"date":"1848-07","label":"The examination at Tabriz, late July 1848","eyes":["aslan","aliasghar","bab","cormick","nabil","sipihr"],
  "note":"Six records of one hearing: the official's report to the Shah (with a recantation), the clerics' ruling (refusing repentance), an unsigned recantation of disputed authorship, the physician's letter written two decades later (no word of theology, only the man and his wound), Nabil's believers' account (a bold proclamation and no recantation), and a court chronicle that misdates the event. Browne laid four of them side by side in 1891."},
 {"date":"1848-06-26","label":"Badasht and Mashhad, summer 1848","eyes":["tahirih","husayn","nabil"],
  "note":"In the same weeks as the Tabriz examination, Tahirih unveiled at Badasht and Mulla Husayn raised the black standard at Mashhad: the movement's break with Islamic law and its first armed column. Both are known chiefly through Nabil, who was at neither."},
 {"date":"1850-07-09","label":"The execution in Tabriz, 9 July 1850","eyes":["nabil","sheil","ladysheil","press","gobineau"],
  "note":"On the first volley the named sources differ, and no verdict is offered here. Sheil (dispatch, 22 July 1850, from Tehran) reported that the Báb vanished in the smoke, that the crowd said he had risen to the skies and that the balls had cut the ropes. Lady Sheil (1856) wrote that no ball struck him and he ran into the guard-room. Nabil (1888–90) has him found finishing a conversation in his cell. Za'im al-Dawla, son of one of the clerics who signed the sentence, wrote about 1896 that the bullets cut the rope and wounded Anis. All agree he was killed by a second volley. The Morning Post, nine days later, did not yet know he was dead."},
 {"date":"1850-05-13","label":"Zanjan, Nayriz and the Tehran executions, 1850","eyes":["ladysheil","nabil","sheil"],
  "note":"Within five months of 1850 the state executed seven Bábís in Tehran, crushed the stand at Nayriz and besieged Zanjan. Lady Sheil saw them as a diplomat's wife in the capital, hostile to the doctrine and uneasy at the cruelty; Nabil recorded them as martyrdoms; the Iranica's modern summary weighs local quarrels alongside religion."},
 {"date":"1852-08-15","label":"The attempt on the Shah and the 1852 persecution","eyes":["ladysheil","tahirih","nabil"],
  "note":"Lady Sheil, in Tehran that summer, reported the attack, the torture of the alleged ringleader and the killing of the 'prophetess'. Believers date both Tahirih's death and Bahaʾuʾllah's imprisonment, the seed of the Bahaʾi Faith, to the same weeks."},
 {"date":"1890-04-15","label":"Looking back, 1888–1892","eyes":["browne","curzon","gobineau"],
  "note":"Gobineau (1865) gave Europe the story; Browne went to the places in 1887–88, met Bahaʾuʾllah in 1890 and compared the sources in 1891; Curzon (1892) turned their findings into a political judgement. All three wrote decades after, and none saw the Báb."},
]

ties = [
 {"a":"bab","b":"husayn","kind":"met","note":"Host and first believer on the night of 22 May 1844; Mulla Husayn later visited him at Maku."},
 {"a":"bab","b":"aslan","kind":"met","note":"The Báb was questioned in Amir Aslan Khan's presence at Tabriz in July 1848, and the official reported the hearing to the Shah."},
 {"a":"bab","b":"aliasghar","kind":"opposite sides","note":"The Shaykh al-Islam ordered the beating after the examination and co-sealed the ruling that refused the Báb's repentance."},
 {"a":"bab","b":"cormick","kind":"met","note":"The physician examined him for sanity and treated his face in Tabriz in 1848: the only Western meeting on record."},
 {"a":"husayn","b":"tahirih","kind":"mentioned","note":"Both were counted among the eighteen Letters of the Living in 1844; Tahirih's acceptance was sent by letter."},
 {"a":"nabil","b":"husayn","kind":"mentioned","note":"Nabil, who never wrote with Mulla Husayn's own pen, is the source through which his story survives."},
 {"a":"sheil","b":"ladysheil","kind":"relative","note":"Husband and wife at the British legation in Tehran; his dispatches and her memoir describe the same execution differently."},
 {"a":"cormick","b":"browne","kind":"read each other","note":"Browne printed Cormick's letters, copied at the American mission in Urmia, in his Materials of 1918."},
 {"a":"gobineau","b":"browne","kind":"influenced","note":"Browne read Gobineau's 1865 book as a young man, and it drew him to seek out the Bábís in Persia."},
 {"a":"browne","b":"curzon","kind":"influenced","note":"Curzon's 1892 chapter on the Bábís rests heavily on Browne's work and acknowledges it."},
 {"a":"sipihr","b":"nabil","kind":"opposite sides","note":"The court chronicle and the believers' history narrate the same sieges and the same trial as rebellion and as martyrdom."},
]

threads_out = [
 {"to":"v10:naser-1873","note":"The sixteen-year-old crown prince who presided over the Báb's examination at Tabriz in July 1848 became Naser al-Din Shah two months later, ruled through the execution of 1850, survived the Bábí attack of August 1852, and in 1873 made the first European tour by a Persian monarch."},
 {"to":"mahdi-1881","note":"Both claims drew on dated expectations of the Mahdi: the Báb's in 1260 AH, a thousand lunar years after the Twelfth Imam's occultation in 260 AH, and Muhammad Ahmad's in Sudan on the eve of the Islamic year 1300. The Báb's claim to be the Qaʾim and the Sudanese Mahdi's claim show two very different answers to the same promise."},
 {"to":"v6:seneca-falls","note":"In the same weeks of July 1848, Tahirih appeared unveiled before the Bábís at Badasht and the women's rights convention met at Seneca Falls, New York. There was no contact between them; later writers on women's history have often set the two side by side."},
]

images = [
 {"url":"https://media.bahai.org/bicentenary/photographs-related-bab/","title":"House of the Báb, Shiraz","caption":"Photograph of the upper part of the house in Shiraz where, by believers' accounts, the Báb declared his mission to Mulla Husayn; taken before the house was destroyed in 1979. Published by the Bahaʾi World Centre's media bank, which also shows the Shrine of the Báb in Haifa.","date":"before 1979","credit":"Bahaʾi Media Bank"},
 {"url":"https://bahai.org/the-bab/visualjourney/shrine-of-the-bab","title":"The Shrine of the Báb, Haifa","caption":"The shrine on Mount Carmel where the Báb's remains, hidden in Persia for decades after the execution, were laid in 1909. A modern photograph from the Bahaʾi International Community's official site.","date":"modern","credit":"Bahaʾi International Community"},
 {"url":"https://ia800200.us.archive.org/3/items/materialsforstud00browuoft/materialsforstud00browuoft.pdf","title":"Browne, Materials for the Study of the Babi Religion (1918)","caption":"Scanned copy of Browne's 1918 volume, which first printed the Tabriz examination documents and Dr Cormick's letter about the Báb.","date":"1918","credit":"Cambridge University Press; University of Toronto copy, Internet Archive"},
 {"url":U_CURZ501,"title":"Curzon, Persia and the Persian Question, vol. 1, p. 501","caption":"Page image from the British Library copy of Curzon's 1892 survey, with his passage on Bábí courage under persecution.","date":"1892","credit":"British Library, via Qatar Digital Library"},
 {"url":"https://archive.spectator.co.uk/article/7th-june-1856/26/lady-sheils-glimpses-of-life-and-manners-in-persia","title":"The Spectator reviews Lady Sheil, 7 June 1856","caption":"The Spectator's review of Glimpses of Life and Manners in Persia on its publication, in the magazine's scanned archive.","date":"1856-06-07","credit":"The Spectator Archive"},
 {"url":"https://bahai-library.org/pdf/b/browne_abdul-baha_travellers_narrative_scan.pdf","title":"A Traveller's Narrative (1891), scan","caption":"Scan of Browne's 1891 edition of the anonymous Persian history he received at Bahji, with his introduction describing the meeting with Bahaʾuʾllah.","date":"1891","credit":"Cambridge University Press; Bahaʾi Library Online"},
]

further = [
 {"title":"E. G. Browne, Materials for the Study of the Babi Religion (1918), full text","url":U_MAT},
 {"title":"Moojan Momen, The Babi and Bahaʾi Religions 1844–1944: Some Contemporary Western Accounts (1981), PDF","url":U_MOMEN},
 {"title":"Denis MacEoin, 'Babi executions and uprisings', Encyclopaedia Iranica (via Bahaʾi Library Online)","url":U_UPRIS},
 {"title":"Abbas Amanat, early years of the Babi movement (PDF)","url":"https://bahai-library.com/pdf/a/amanat_early_years_babi.pdf"},
 {"title":"Lady Sheil, Glimpses of Life and Manners in Persia (1856), online text","url":"https://digital.library.upenn.edu/women/sheil/persia/persia.html"},
 {"title":"Bahaipedia: Press coverage during the Ministry of the Báb","url":U_PRESS2},
 {"title":"E. G. Browne, A Traveller's Narrative (1891), introduction","url":U_TN_INTRO},
 {"title":"Curzon, Persia and the Persian Question (1892), Bábí chapter, p. 498 (QDL)","url":U_CURZ498},
]

intro = [
 "On the evening of 22 May 1844, in an upper room in Shiraz, a twenty-four-year-old merchant named Sayyid ʿAli Muhammad told a visiting cleric from Khurasan, Mulla Husayn Bushruʾi, that he was the Báb, the gate to the hidden twelfth Imam of Shiʿi Islam. Six years later, on 9 July 1850, he was shot by a firing squad in the barracks square of Tabriz. Between those dates his claim grew from 'gate' to Qaʾim, the promised one himself; his followers broke with Islamic law; armed Bábí stands at Shaykh Tabarsi, Nayriz and Zanjan were crushed by the Qajar army with thousands of deaths; and the young crown prince who had sat over his examination became Shah.",
 "Almost nothing here is a diary. The honest record is scripture written in confinement, a state official's report to the Shah, a clerical ruling, a physician's letter written twenty years after, a court chronicle, British dispatches and a diplomat's wife's memoir, London newspapers, and the believers' history compiled by Nabil Zarandi in 1888–90. Each entry carries its source kind and, where it matters, the gap between the event and the writing. Much of the most vivid detail (the declaration night, Badasht, the last night in Tabriz) reaches us only through Nabil, writing four decades later.",
 "Three moments are seen from several sides. At the Tabriz examination of July 1848, six records disagree over whether the Báb proclaimed himself or recanted. At the execution, the first volley is reported differently by Nabil, by the British envoy Sir Justin Sheil, by Lady Sheil and by the son of one of the clerics who signed the sentence; the chapter sets their words side by side with their dates and draws no conclusion. And at Badasht, Tahirih's unveiling is remembered by believers as a proclamation and by opponents as scandal.",
 "Bábí and later Bahaʾi terms appear as believers use them; the positions of the Shiʿi clergy, who judged the claim apostasy, and of the Qajar state, which treated the risings as rebellion, are reported in the same neutral voice. Before the Báb's own trial, one of his first messengers, Mulla ʿAli Bastami, had already been tried in Baghdad on 13 January 1845 by a joint panel of Sunni and Shiʿi clerics, the first official condemnation of the movement. The deaths of the sieges and the persecution of 1852 are told soberly and with scale.",
 "The chapter closes with a brief epilogue: the attempt on Naser al-Din Shah in August 1852 and the killings that followed, among them Tahirih's; the imprisonment of Mirza Husayn ʿAli Nuri, later Bahaʾuʾllah, whose declaration in a Baghdad garden in April 1863 began the Bahaʾi Faith; and the Western scholars, Gobineau, Browne and Curzon, who pieced the story together decades later.",
]

calendar_note = ("Persia used the Islamic lunar (Hijri) calendar, in which the day begins at sunset; dates are converted to the Gregorian calendar and sorted by date_iso. "
 "The Báb dated his declaration to the eve of 5 Jumada al-Ula 1260, which began at sunset on Wednesday 22 May 1844; Bahaʾis, whose days also begin at sunset, keep it on 23 May, and some publications say 'the night of 23 May'. "
 "The execution fell on 28 Shaʿban 1266, Tuesday 9 July 1850. Where sources differ by a day (Tabarsi began on 12 or 13 October 1848; it ended on 9 or 10 May 1849), both are given and the entry is marked approx. "
 "The court chronicle Nasikh al-Tawarikh puts the Tabriz examination in 1263 AH (ended 8 December 1847), which E. G. Browne doubted. Dates of Tahirih's death (31 August 1852) and of several early episodes follow Bahaʾi chronologies and are labelled so.")

doc = {
 "id":"bab-1844","title":"The Gate: the Báb in Shiraz and Tabriz","short_title":"The Gate: the Báb",
 "subtitle":"Shiraz, Maku, Chihriq and Tabriz, 1844–1850, with the persecution of 1852 and later accounts to 1892",
 "span":"1844–1892","intro":intro,"calendar_note":calendar_note,
 "eyes":eyes,"entries":sorted(E,key=lambda x:x["date_iso"]),"claims":claims,"convergences":convergences,
 "ties":ties,"threads_out":threads_out,"images":images,"further":further,
 "vantage_key":"0 = the Báb and his first believers; 1 = officials, clerics and the physician in the room at Tabriz; 2 = the believers' chronicler; 3 = the court historian and the British legation in Tehran; 4 = abroad or decades later: the London press, Gobineau, Browne and Curzon."
}
json.dump(doc, open(OUT,"w"), ensure_ascii=False, indent=1)
print(len(eyes), len(E), len(claims), len(convergences), len(ties))
