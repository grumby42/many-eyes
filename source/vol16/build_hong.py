import json

OUT = "/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol16/ch-hong-1837.json"

URL_ELGIN = "https://www.gutenberg.org/cache/epub/10610/pg10610.html"
URL_YUNG = "https://standardebooks.org/ebooks/yung-wing/my-life-in-china-and-america/text/chapter-10"
URL_YUNG_GB = "https://gutenberg.org/ebooks/54635"
URL_LIND1 = "https://www.gutenberg.org/ebooks/39180"
URL_LIND2 = "https://www.gutenberg.org/ebooks/39735"
URL_HAMB_HATHI = "https://catalog.hathitrust.org/Record/012503597"
URL_HAMB_BM = "https://www.bmarchives.org/items/show/33943"
URL_HAMB_REPORT = "https://www.bmarchives.org/items/show/8599"
URL_BDCC_HX = "https://www.bdcconline.net/en/stories/hong-xiuquan/"
URL_BDCC_HR = "https://www.bdcconline.net/en/stories/hong-rengan-hung-jen"
URL_CALLERY = "https://distantreader.org/stacks/trust/uc2/uc2_ark+=13960=t93779k9z.txt"
URL_ROBERTS_WP = "https://en.wikipedia.org/wiki/Issachar_Jacox_Roberts"
URL_NANJING3 = "https://www.wikiwand.com/en/articles/Third_Battle_of_Nanjing"
URL_LI_EXEC = "https://www.executedtoday.com/2013/08/07/1864-li-xiucheng-taiping-rebellion-general/"
URL_MACKIE = "https://archive.org/stream/lifeoftaipingwan00mackrich/lifeoftaipingwan00mackrich_djvu.txt"
URL_ROBERTS_JAS = "https://cambridge.org/core/journals/journal-of-asian-studies/article/reverend-issachar-jacox-roberts-and-the-taiping-rebellion/32E987EFF9DFE115032286D22AFA3083"

ch = {
 "id": "hong-1837",
 "title": "The Heavenly Brother: Hong Xiuquan's Visions",
 "short_title": "The Heavenly Brother",
 "subtitle": "Guangdong, Guangxi and Nanjing (Tianjing), 1837–1864",
 "span": "1837–1864",
 "intro": [
  "In the spring of 1837 a village schoolteacher from Hua county near Guangzhou, Hong Huoxiu, failed the provincial examination for the third time, was carried home ill, and for about forty days saw things his family could not see: an ascent to heaven, a venerable old man with a golden beard who gave him a sword, and a middle-aged man who helped him drive out demons. Six years later, after a fourth failure, he read a set of Christian tracts by the Chinese evangelist Liang Fa that he had been handed in Guangzhou in 1836, and concluded that the old man had been God the Heavenly Father and the younger man Jesus, his elder brother. He took the name Xiuquan, preached to his relatives, and in 1847 studied for some weeks with the American Baptist missionary Issachar Roberts in Guangzhou.",
  "What followed was one of the largest wars of the nineteenth century. In the hills of Guangxi, the God Worshippers organised by Hong's friend Feng Yunshan rose at Jintian in January 1851 and proclaimed the Taiping Tianguo, the Heavenly Kingdom of Great Peace. They took Nanjing in March 1853, renamed it Tianjing, the Heavenly Capital, and held it until July 1864. Historians estimate the deaths across the war years at about 20 to 30 million, a figure that remains uncertain. Hong died in his palace on 1 June 1864, seven weeks before the city fell to the Hunan Army of Zeng Guofan.",
  "The vision itself survives in three main versions, set here side by side in the order they were written. The earliest is the Taiping court's own chronicle, the Taiping tianri (Taiping Heavenly Chronicle), composed about 1848 and printed at Nanjing in 1862, which describes heaven in court language: a Heavenly Mother, a heavenly wife, a sword and a seal, Confucius rebuked. The second is the Swedish missionary Theodore Hamberg's The Visions of Hung-Siu-Tshuen (Hong Kong, 1854), written down from the telling of Hong's cousin Hong Rengan in 1852–53 and the only version written by an outsider who did not believe it. The third is Hong Rengan's own statement to his Qing captors in the autumn of 1864, made weeks before his execution. They agree on the illness, the old man and the sword; they differ in detail, in tone and in what each writer needed the story to do.",
  "Around them stand people who heard the voice second- or third-hand, or met its effects. Yang Xiuqing, a charcoal burner who from 1848 fell into trances in which the God Worshippers heard the Heavenly Father speak through him, became the movement's most powerful man until he was killed in 1856. Foreign visitors came up the Yangzi and wrote down what they were told: the interpreter Thomas Taylor Meadows in April 1853, Lord Elgin's squadron in November and December 1858, the Yale graduate Yung Wing in 1859, the former Royal Navy man Augustus Lindley, who served the Taiping, and Roberts himself, who lived in the Heavenly Capital from 1860 to January 1862 and left denouncing it. On the other side, Zeng Guofan, the Confucian scholar-general who destroyed the kingdom, and the Qing court in Beijing wrote memorials and edicts; and the Taiping general Li Xiucheng, captured in July 1864, wrote a long deposition in a cage before he was executed.",
  "Very little here is diary. The honest record is a court chronicle, printed edicts and trance transcripts, a missionary's book, official reports, journals and letters of foreign envoys, memoirs written decades later and depositions written under sentence of death. Each entry is tagged by kind and by the gap between event and writing. No verdict is offered on whether anything was revealed to Hong in 1837 or spoken through Yang after 1848: believers, missionaries, Confucian officials and later historians are reported in their own terms, and the war's dead are counted as historians count them."
 ],
 "calendar_note": "Qing China counted years by imperial reign and months by the lunar calendar: 1837 is the 17th year of the Daoguang emperor, 1843 is Daoguang 23, 1847 is Daoguang 27; the Jintian rising of 11 January 1851 fell late in Daoguang 30 (on Hong's birthday, the 10th day of the 12th lunar month, as the rising is usually dated); 1853 is Xianfeng 3 and 1864 is Tongzhi 3, Hong's death on 1 June 1864 falling in the fourth lunar month. From 1852 the Taiping state used its own solar Heavenly Calendar (Tianli) of 366 days, with months of 31 and 30 days, and changed some cyclical characters it held to be unlucky (so the year guichou, 1853, became 'guihao', which Meadows's interpreters wrote 'Kweihaou'); the Taiping reply to the British of the 26th day of the third month of that year is the Western 1 May 1853. All date_iso values are Gregorian. Where an event is known only by season or by a later telling, it is placed on its approximate date and marked approx; the year in which each account was written is given in date_display.",
 "eyes": [
  {
   "id": "hong",
   "short": "Hong Xiuquan",
   "name": "Hong Xiuquan (Hong Huoxiu; Hung Siu-tshuen), the Heavenly King (Tian Wang)",
   "life": "1814–1864",
   "role": "Hakka village schoolteacher and failed examination candidate from Guanlubu, Hua county, Guangdong; from 1851 Heavenly King of the Taiping Tianguo",
   "side": "Taiping Heavenly Kingdom",
   "where": "Guanlubu and Guangzhou (1837–47); Thistle Mountain and Jintian, Guangxi (1847–51); Yongan (1851–52); Nanjing/Tianjing (1853–64)",
   "lat": 32.06, "lon": 118.78,
   "waypoints": [
    {"lat": 23.40, "lon": 113.22, "label": "Guanlubu, Hua county: the 1837 illness and visions"},
    {"lat": 23.13, "lon": 113.26, "label": "Guangzhou: examinations; with Roberts, 1847"},
    {"lat": 23.52, "lon": 110.05, "label": "Jintian, Guangxi: rising of January 1851"},
    {"lat": 24.20, "lon": 110.52, "label": "Yongan: kings proclaimed, 1851–52"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing (Tianjing), 1853–64"}
   ],
   "vantage": 0,
   "vantage_label": "the visionary, told through his court",
   "form": "court chronicle and printed edicts (Taiping tianri, compiled c. 1848, printed 1862; edicts and poems)",
   "language": "Chinese",
   "authenticity": "Almost nothing survives in Hong's own hand. The Taiping tianri, the court's narrative of his life to 1848, was compiled about 1848 and printed by the Taiping government in 1862; the printed copies that survive were mostly carried to Europe by foreign visitors and are held in libraries in London, Cambridge and elsewhere. His edicts, poems and Bible annotations were printed by his court. All are court products, shaped by the movement's needs; modern English translations exist (post-1928) and are digested here only.",
   "bio": "Born into a Hakka farming family, Hong spent his twenties failing the civil-service examinations that were the only road to office. After the 1837 illness and the 1843 reading of Liang Fa's tracts he understood himself to be the second son of God, sent to destroy the demons, by which he came to mean idols and then the Manchu Qing dynasty. As Heavenly King at Nanjing he withdrew into his palace after 1856, issuing edicts and revising the Bible, and died there on 1 June 1864.",
   "sources": [
    {"title": "Hong Xiuquan, Biographical Dictionary of Chinese Christianity", "url": URL_BDCC_HX},
    {"title": "J. Milton Mackie, Life of Tai-ping-wang (1857), drawing on Hamberg", "url": URL_MACKIE}
   ]
  },
  {
   "id": "hamberg",
   "short": "Hamberg",
   "name": "Theodore Hamberg (Theodor Hamberg)",
   "life": "1819–1854",
   "role": "Swedish missionary of the Basel Mission in Hong Kong and the Hakka districts, aged about 33 when Hong Rengan came to him",
   "side": "Protestant missions (Basel Mission)",
   "where": "Hong Kong and the Hakka villages of the Xin'an (Bao'an) coast",
   "lat": 22.28, "lon": 114.16,
   "vantage": 3,
   "vantage_label": "the missionary who wrote the cousin's telling down",
   "form": "missionary report and published book (1853 manuscript; printed Hong Kong 1854)",
   "language": "English (Hamberg's working languages also German and Swedish)",
   "authenticity": "The Basel Mission Archives hold Hamberg's report for the second half of 1853, whose first 24 pages appear to be the manuscript of the printed book. The Visions of Hung-Siu-Tshuen, and Origin of the Kwang-si Insurrection was printed at the China Mail office, Hong Kong, in 1854 (63 pages) and reprinted in London; its information came mainly from Hong Rengan in 1852–53, so it is a secondhand account of Hong Xiuquan's experience, written by a sceptical but sympathetic outsider.",
   "bio": "Hamberg was among the first Protestant missionaries to learn Hakka. When a refugee cousin of the rebel leader arrived in Hong Kong in April 1852, Hamberg questioned him at length, baptised him in September 1853, and published the result as the first account in English of the visions behind the rising. He died in Hong Kong in 1854, weeks after the book appeared.",
   "sources": [
    {"title": "Hamberg, The Visions of Hung-Siu-tshuen (HathiTrust record)", "url": URL_HAMB_HATHI},
    {"title": "Basel Mission Archives A.194: printed 1854 edition", "url": URL_HAMB_BM},
    {"title": "Basel Mission Archives: Hamberg's report for the second half of 1853", "url": URL_HAMB_REPORT}
   ]
  },
  {
   "id": "rengan",
   "short": "Hong Rengan",
   "name": "Hong Rengan (Hung Jin), the Shield King (Gan Wang)",
   "life": "1822–1864",
   "role": "Paternal cousin and early convert of Hong Xiuquan; refugee and mission preacher in Hong Kong (1852–58); from 1859 prime minister of the Taiping state",
   "side": "Taiping Heavenly Kingdom; London Missionary Society circle in Hong Kong",
   "where": "Hua county (to 1851); Hong Kong (1852–58); Nanjing (1859–64); captured in Jiangxi and executed at Nanchang, 1864",
   "lat": 22.28, "lon": 114.16,
   "waypoints": [
    {"lat": 23.40, "lon": 113.22, "label": "Hua county, early convert, 1843"},
    {"lat": 23.13, "lon": 113.26, "label": "Guangzhou with Hong and Roberts, 1847"},
    {"lat": 22.28, "lon": 114.16, "label": "Hong Kong with Hamberg and Legge, 1852–58"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, Shield King, 1859–64"},
    {"lat": 28.68, "lon": 115.86, "label": "Nanchang, deposition and execution, 1864"}
   ],
   "vantage": 1,
   "vantage_label": "the cousin who told it twice",
   "form": "oral account recorded by Hamberg (1852–53); reform treatise (1859); deposition to Qing officials (1864)",
   "language": "Hakka and Chinese",
   "authenticity": "His 1852–53 telling survives only as Hamberg wrote it. His treatise Zizheng xinpian (A New Treatise on Aids to Administration) was printed at Nanjing in 1859. His statements in captivity in 1864 survive in Chinese in Qing archives; no English translation published before 1929 has been confirmed, so they are digested here.",
   "bio": "Eight years younger than Hong Xiuquan, Rengan was among the first relatives to accept the visions and was with Hong at Roberts's chapel in 1847, but missed the rising in Guangxi. In Hong Kong he worked with Hamberg and then with James Legge of the London Missionary Society; in 1859 he reached Nanjing, was made a king and prime minister, and proposed railways, banks and newspapers. Captured after the fall of the capital, he was executed on 23 November 1864.",
   "sources": [
    {"title": "Hong Rengan, Biographical Dictionary of Chinese Christianity", "url": URL_BDCC_HR}
   ]
  },
  {
   "id": "roberts",
   "short": "Roberts",
   "name": "Issachar Jacox Roberts",
   "life": "1802–1871",
   "role": "American Southern Baptist missionary from Tennessee, in China from 1837 (Hong Kong from 1842, Guangzhou from 1844); Hong's teacher in 1847; adviser in Nanjing 1860–62",
   "side": "Protestant missions (American Baptist)",
   "where": "Guangzhou (1847); Nanjing (1860–62)",
   "lat": 23.13, "lon": 113.26,
   "waypoints": [
    {"lat": 23.13, "lon": 113.26, "label": "Guangzhou chapel, 1847"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, 1860–January 1862"},
    {"lat": 31.23, "lon": 121.47, "label": "Shanghai, after leaving, 1862"}
   ],
   "vantage": 1,
   "vantage_label": "Hong's teacher, later a guest in his capital",
   "form": "published letters and articles (1852–62)",
   "language": "English",
   "authenticity": "Roberts described his 1847 pupil in letters printed in mission periodicals and in Putnam's Monthly; his letters from Nanjing and his denunciation after leaving were printed in the Shanghai and missionary press in 1861–62. Their full texts were not checked for this chapter, so they are digested only.",
   "bio": "An eccentric, self-funded missionary, Roberts received Hong and his cousin at his Guangzhou chapel in 1847, taught Hong for about two months and declined to baptise him. When his former pupil became Heavenly King, Roberts went to Nanjing at Hong's invitation, lived there for over a year as an adviser, and then fled in January 1862, after which he condemned the Taiping without reserve.",
   "sources": [
    {"title": "Issachar Jacox Roberts (Wikipedia)", "url": URL_ROBERTS_WP},
    {"title": "Yuan Chung Teng, 'Reverend Issachar Jacox Roberts and the Taiping Rebellion', Journal of Asian Studies", "url": URL_ROBERTS_JAS}
   ]
  },
  {
   "id": "yang",
   "short": "Yang Xiuqing",
   "name": "Yang Xiuqing, the Eastern King (Dong Wang)",
   "life": "c. 1823–1856",
   "role": "Charcoal burner of Thistle Mountain, Guangxi; from 1848 the mouthpiece of the Heavenly Father among the God Worshippers; Eastern King and commander-in-chief",
   "side": "Taiping Heavenly Kingdom",
   "where": "Thistle Mountain (Zijingshan), Guangxi (1848–51); Yongan (1851–52); Nanjing (1853–56)",
   "lat": 32.06, "lon": 118.78,
   "waypoints": [
    {"lat": 23.55, "lon": 110.05, "label": "Thistle Mountain, trances from 1848"},
    {"lat": 24.20, "lon": 110.52, "label": "Yongan, 1851–52"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, killed 1856"}
   ],
   "vantage": 0,
   "vantage_label": "the voice of the Heavenly Father",
   "form": "trance utterances transcribed and printed by the Taiping court (from 1852)",
   "language": "Chinese",
   "authenticity": "What the Heavenly Father said through Yang was written down and some of it printed, notably the Tianfu xiafan zhaoshu (Book of Declarations of the Heavenly Father's Descent, printed 1852); a longer manuscript record of the descents was identified in the twentieth century. These are official records made by believers. Dates of individual descents before 1851 rest on later Taiping records and are approximate.",
   "bio": "Poor and illiterate, Yang first fell into trance in spring 1848, while Hong was away in Guangzhou, and the God Worshippers accepted that the Heavenly Father spoke through him; a companion, Xiao Chaogui, spoke for Jesus. Hong accepted both voices. As Eastern King Yang ran the government and the army, and in the Heavenly Father's voice could rebuke even Hong. In 1856 his claims to further honour led to his killing and that of thousands of his followers.",
   "sources": [
    {"title": "Hong Xiuquan, Biographical Dictionary of Chinese Christianity (on the 1856 crisis)", "url": URL_BDCC_HX}
   ]
  },
  {
   "id": "meadows",
   "short": "Meadows",
   "name": "Thomas Taylor Meadows",
   "life": "1815–1868",
   "role": "Interpreter to the British plenipotentiary Sir George Bonham, aged 37; later consul",
   "side": "Britain (Hong Kong government and Shanghai consulate)",
   "where": "Aboard HMS Hermes and ashore at Nanjing, April–May 1853",
   "lat": 32.06, "lon": 118.78,
   "waypoints": [
    {"lat": 31.23, "lon": 121.47, "label": "Shanghai, March–April 1853"},
    {"lat": 32.06, "lon": 118.78, "label": "Ashore at Nanjing, 27 April 1853"}
   ],
   "vantage": 2,
   "vantage_label": "first British official ashore in the Heavenly Capital",
   "form": "official report (Parliamentary Papers, 1853) and book (1856)",
   "language": "English",
   "authenticity": "Meadows's report of the Nanjing interviews was printed in the British Parliamentary Papers in August 1853 and reprinted in the supplementary chapter of the English translation of Callery and Yvan's History of the Insurrection in China (London, 1853). His own book, The Chinese and their Rebellions, appeared in 1856.",
   "bio": "A fluent Chinese speaker and one of the shrewdest British observers of Qing China, Meadows went ashore within hours of the Hermes anchoring and was the first foreign official to question Taiping leaders face to face. He came away convinced they were sincere and formidable, and argued for British neutrality.",
   "sources": [
    {"title": "Callery and Yvan, History of the Insurrection in China (English trans., 1853), with Meadows's report", "url": URL_CALLERY}
   ]
  },
  {
   "id": "elgin",
   "short": "Lord Elgin",
   "name": "James Bruce, 8th Earl of Elgin",
   "life": "1811–1863",
   "role": "British High Commissioner and plenipotentiary to China, aged 47, taking a squadron up the Yangzi after the Treaty of Tianjin",
   "side": "Britain",
   "where": "Aboard HMS Furious on the Yangzi, Shanghai to Hankou and back, November 1858–January 1859",
   "lat": 32.06, "lon": 118.78,
   "waypoints": [
    {"lat": 31.23, "lon": 121.47, "label": "Shanghai, departs 8 November 1858"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, fired on 20 November"},
    {"lat": 31.33, "lon": 118.38, "label": "Wuhu, rebel-held, 23 November"},
    {"lat": 30.58, "lon": 114.27, "label": "Hankou, 6–12 December"},
    {"lat": 32.06, "lon": 118.78, "label": "Off Nanjing again, 29–30 December"}
   ],
   "vantage": 2,
   "vantage_label": "envoy passing through the war on the river",
   "form": "journal and letters (published 1872)",
   "language": "English",
   "authenticity": "Elgin's private journal-letters to his wife were edited by Theodore Walrond in Letters and Journals of James, Eighth Earl of Elgin (London, 1872); the editor selected and occasionally abridged them.",
   "bio": "Having forced the Treaty of Tianjin on the Qing in June 1858, Elgin sailed up the Yangzi to see the river ports the treaty would open, passing through stretches held by the Taiping. His journal records being fired on at Nanjing, letters from rebel chiefs calling the British brothers, the ruin of the riverside towns, and a long verse letter on yellow silk sent from the Heavenly Capital.",
   "sources": [
    {"title": "Letters and Journals of James, Eighth Earl of Elgin (1872), Project Gutenberg", "url": URL_ELGIN}
   ]
  },
  {
   "id": "yungwing",
   "short": "Yung Wing",
   "name": "Yung Wing (Rong Hong)",
   "life": "1828–1912",
   "role": "Cantonese graduate of Yale (1854), aged 31, working in Shanghai; later organiser of the Chinese Educational Mission",
   "side": "Independent; later in Qing service",
   "where": "From Shanghai through Suzhou to Nanjing and back, November 1859–January 1860 (as dated in his memoir)",
   "lat": 32.06, "lon": 118.78,
   "waypoints": [
    {"lat": 31.23, "lon": 121.47, "label": "Shanghai, leaves 6 November"},
    {"lat": 31.30, "lon": 120.62, "label": "Suzhou"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, 18 November–27 December"}
   ],
   "vantage": 2,
   "vantage_label": "a Christian Chinese visitor weighing the cause",
   "form": "memoir (written later, published 1909)",
   "language": "English",
   "authenticity": "My Life in China and America (New York, 1909) was written about fifty years after the visit. Its chapter 'My Visit to the Taipings' dates the departure from Shanghai to 6 November 1859 but the return to 'January, 1861', and describes as past a siege of early 1860; historians therefore question whether the visit was in 1859 or 1860.",
   "bio": "The first Chinese graduate of an American university, Yung Wing went to Nanjing to judge whether the Taiping could build a modern China. He met Hong Rengan, whom he had known in Hong Kong, put seven proposals to him, declined a Taiping rank, and came away doubting the cause. He later served the Qing reformers, including Zeng Guofan.",
   "sources": [
    {"title": "My Life in China and America, ch. 10 (Standard Ebooks)", "url": URL_YUNG},
    {"title": "My Life in China and America (Project Gutenberg)", "url": URL_YUNG_GB}
   ]
  },
  {
   "id": "lindley",
   "short": "Lindley",
   "name": "Augustus Frederick Lindley (Lin-Le)",
   "life": "1840–1873",
   "role": "Former Royal Navy midshipman and Yangzi steamer officer, about 20, who joined the Taiping and served Li Xiucheng (1860–64)",
   "side": "Taiping Heavenly Kingdom (foreign volunteer)",
   "where": "Hong Kong (1859); Suzhou, Nanjing and the lower Yangzi (1860–64)",
   "lat": 31.30, "lon": 120.62,
   "waypoints": [
    {"lat": 22.28, "lon": 114.16, "label": "Arrives Hong Kong, summer 1859"},
    {"lat": 31.30, "lon": 120.62, "label": "Suzhou, with the Loyal King"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing"}
   ],
   "vantage": 2,
   "vantage_label": "foreign partisan inside Taiping country",
   "form": "memoir-history (written later, published 1866)",
   "language": "English",
   "authenticity": "Ti-Ping Tien-Kwoh: The History of the Ti-Ping Revolution (London, 1866, two volumes) mixes Lindley's own adventures with a partisan history; some of its personal episodes have been questioned by historians, and it is openly polemical against British policy.",
   "bio": "Lindley arrived in Hong Kong in 1859, met the Taiping on the Yangzi, and became their fiercest British champion, fighting and running guns for the Loyal King. His book argued that the Taiping were Christians betrayed by Britain's decision to help the Qing.",
   "sources": [
    {"title": "Ti-Ping Tien-Kwoh, vol. I (Project Gutenberg)", "url": URL_LIND1},
    {"title": "Ti-Ping Tien-Kwoh, vol. II (Project Gutenberg)", "url": URL_LIND2}
   ]
  },
  {
   "id": "lixiucheng",
   "short": "Li Xiucheng",
   "name": "Li Xiucheng, the Loyal King (Zhong Wang)",
   "life": "1823–1864",
   "role": "Taiping general from a poor Guangxi family; from 1859 the Loyal King and the kingdom's leading commander; defender of Nanjing in 1864",
   "side": "Taiping Heavenly Kingdom",
   "where": "Suzhou (1860–63); Nanjing (1864); captured near Fangshan, south-east of Nanjing",
   "lat": 32.06, "lon": 118.78,
   "waypoints": [
    {"lat": 31.30, "lon": 120.62, "label": "Suzhou, his capital, 1860–63"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, the last siege, 1864"},
    {"lat": 31.90, "lon": 118.88, "label": "Fangshan, captured 22 July 1864"}
   ],
   "vantage": 1,
   "vantage_label": "the king's last general, writing in captivity",
   "form": "deposition written in captivity (July–August 1864; English trans. 1865)",
   "language": "Chinese",
   "authenticity": "Li wrote his statement in the weeks between his capture and his execution; Zeng Guofan edited it before sending a copy to Beijing, and the manuscript was published in facsimile in the twentieth century, showing his cuts. W. T. Lay's English translation, The Autobiography of the Chung-Wang, was printed in Shanghai in 1865 from the edited text; its wording was not checked for this chapter, so no quotation is given.",
   "bio": "Li rose from the ranks to command the Taiping armies in the lower Yangzi and took Suzhou in 1860. He urged Hong to abandon Nanjing in 1864 and was refused. His deposition, written under sentence, is the fullest insider account of the kingdom's last years and of Hong's death.",
   "sources": [
    {"title": "Third Battle of Nanjing (Wikiwand)", "url": URL_NANJING3},
    {"title": "Executed Today: Li Xiucheng, 7 August 1864", "url": URL_LI_EXEC}
   ]
  },
  {
   "id": "zeng",
   "short": "Zeng Guofan",
   "name": "Zeng Guofan",
   "life": "1811–1872",
   "role": "Hunanese Confucian scholar-official who raised the Hunan (Xiang) Army in 1853; from 1860 viceroy of Liangjiang and commander against the Taiping",
   "side": "Qing dynasty (Hunan Army)",
   "where": "Hunan (1853–54); the Yangzi valley; Anqing (1861–64); Nanjing (from 28 July 1864)",
   "lat": 30.52, "lon": 117.05,
   "waypoints": [
    {"lat": 28.23, "lon": 112.94, "label": "Changsha, Hunan Army raised, 1853–54"},
    {"lat": 30.52, "lon": 117.05, "label": "Anqing, headquarters, 1861–64"},
    {"lat": 32.06, "lon": 118.78, "label": "Nanjing, from 28 July 1864"}
   ],
   "vantage": 2,
   "vantage_label": "the Confucian general who destroyed the kingdom",
   "form": "proclamation, memorials to the throne and diary",
   "language": "Chinese",
   "authenticity": "Zeng's diary, letters and memorials were published by his family and later editors and are standard sources; they are in Chinese, and modern translations are digested here. His 1854 proclamation against the Taiping is widely reprinted; its exact date is given variously.",
   "bio": "Zeng saw the Taiping less as rebels against the Qing than as enemies of Chinese civilisation, because their foreign god required the destruction of Confucian temples, ancestral tablets and books. His Hunan Army, built on personal and provincial loyalty, broke the kingdom between 1860 and 1864; his younger brother Zeng Guoquan led the final siege.",
   "sources": [
    {"title": "Third Battle of Nanjing (Wikiwand)", "url": URL_NANJING3}
   ]
  },
  {
   "id": "qing",
   "short": "Qing court",
   "name": "The Qing court (Grand Council edicts in the names of the Daoguang, Xianfeng and Tongzhi emperors)",
   "life": "reigns 1821–1875",
   "role": "The imperial government in Beijing, issuing edicts and appointments against the rising",
   "side": "Qing dynasty",
   "where": "Beijing",
   "lat": 39.91, "lon": 116.39,
   "vantage": 3,
   "vantage_label": "the throne, reading reports from the south",
   "form": "edicts and official records",
   "language": "Chinese and Manchu",
   "authenticity": "Qing edicts survive in the Veritable Records (Shilu) and the Grand Council archives; they are cited here through the secondary literature and were not checked in the original for this chapter.",
   "bio": "To the court the God Worshippers were first 'bandits' in Guangxi, then the 'Yue bandits' (rebels of Guangdong and Guangxi) or 'long-haired rebels'. It sent its most famous official, Lin Zexu, against them in 1850; it lost the southern capital in 1853; and from 1860 it depended on provincial armies like Zeng Guofan's to recover it.",
   "sources": [
    {"title": "Third Battle of Nanjing (Wikiwand)", "url": URL_NANJING3}
   ]
  }
 ]
}

E = []
def e(date_iso, date_display, precision, eye, place, headline, digest, quote, confidence, source_kind, source_note):
    E.append(dict(date_iso=date_iso, date_display=date_display, precision=precision, eye=eye, place=place,
                  headline=headline, digest=digest, quote=quote, confidence=confidence,
                  source_kind=source_kind, source_note=source_note))

# 1837 — three versions
e("1837-04-05", "Spring 1837 (Daoguang 17), as told in the Taiping tianri, compiled c. 1848, printed 1862", "range", "hong",
  "Guanlubu, Hua county, Guangdong", "Version one: the court chronicle's ascent to heaven",
  "The earliest surviving telling is the Taiping court's own. In it, after the failed examination, Hong is carried up to heaven, his body washed and his heart and organs replaced; he meets the Heavenly Father, an old man in a black dragon robe with a golden beard, and a Heavenly Mother, an elder brother and a heavenly wife, and is given a sword and a seal to slay the demons who lead mankind astray. Confucius is brought before the Father and rebuked for books that misled the world. The chronicle was compiled about eleven years after the illness, when Hong already led a movement, and printed in 1862, when he ruled one.",
  "", "approx", "official record",
  "Taiping tianri, compiled c. 1848, printed Nanjing 1862 (modern English translations only; digest). The day of the ascent is given in some reconstructions as about 5 April 1837 and is not verified here.")
e("1837-04-06", "Spring 1837, about forty days (Hamberg, written 1853, printed 1854)", "range", "hamberg",
  "Guanlubu, Hua county", "Version two: forty days of illness, as a cousin told it",
  "Hamberg, writing from Hong Rengan's account, has Hong carried home from Guangzhou too weak to walk, taking leave of his family as if dying, and then lying ill for about forty days. In his visions a venerable old man with a golden beard complained that men worshipped demons instead of him, and gave Hong a sword to exterminate them; a middle-aged man helped him in the fight. Relatives watched over a young man who leapt up, shouted at demons and called himself an emperor, and some judged him mad. Hamberg reports that Hong himself could not explain the figures until six years later.",
  "", "verified", "secondhand",
  "Hamberg, Visions of Hung-Siu-Tshuen (Hong Kong, 1854); the forty days, the golden-bearded old man, the sword and the middle-aged 'elder brother' are confirmed in Mackie's 1857 retelling from Hamberg (archive.org). Wording not quoted, as Hamberg's text was not seen directly.")
e("1843-06", "1843 (Daoguang 23), as told in Hamberg, 1854", "year", "hamberg",
  "Guanlubu, Hua county", "A cousin finds the forgotten tracts on the shelf",
  "After a fourth failure at the examinations, Hong's relative of the Li family (Li Jingfang) took down from his bookcase the tracts Hong had been handed in Guangzhou in 1836, Liang Fa's Good Words to Exhort the Age, and remarked how strange they were. Reading them properly at last, Hong concluded that the old man of his illness was God the Heavenly Father and the middle-aged man Jesus, his elder brother, and that he himself was charged to destroy idols. He and Li, by Hamberg's account, baptised themselves and threw away their idols, and soon his cousin Hong Rengan and his friend Feng Yunshan followed.",
  "", "verified", "secondhand",
  "BDCC, Hong Xiuquan (Li Jingfang, 1836 tracts, 1843 reading after fourth failure); Mackie (1857) from Hamberg (1843, relative of the Li family, self-baptism).")
e("1847-04", "Spring 1847 (Daoguang 27), about two months", "range", "roberts",
  "Roberts's chapel, Guangzhou", "A Baptist missionary declines to baptise his new pupil",
  "Hong and Hong Rengan came to the American Baptist Issachar Roberts in Guangzhou, and Hong studied the Bible with him for about two months. Roberts later recalled a serious student who told him of a vision, but he put off baptism, doubting Hong's motives; Chinese assistants at the chapel, by other accounts, had suggested Hong wanted employment. Hong left for Guangxi, where Feng Yunshan had gathered several thousand God Worshippers.",
  "", "verified", "later firsthand",
  "BDCC Hong Xiuquan ('a few months', baptism declined); BDCC Hong Rengan (both in Canton 1847); Wikipedia, Issachar Jacox Roberts ('about two months'). Roberts's own recollections, printed from 1852, not checked.")
e("1847-04-15", "Spring 1847 (Daoguang 27)", "range", "rengan",
  "Guangzhou", "The cousin at the missionary's door",
  "Hong Rengan went with his cousin to Roberts's chapel in Guangzhou. He would tell Hamberg the story of these years five years later; at Nanjing in 1860 he and Roberts would meet again, as minister of a kingdom and its reluctant foreign adviser.",
  "", "verified", "secondhand",
  "BDCC, Hong Rengan: 'In 1847 he was in Canton with Hong Xiuquan to meet missionary Issachar Roberts.'")
e("1848-04-06", "Spring 1848 (Daoguang 28), third lunar month (traditionally dated 6 April)", "range", "yang",
  "Thistle Mountain, Guiping, Guangxi", "The Heavenly Father speaks through a charcoal burner",
  "With Hong in Guangzhou and Feng Yunshan in a Qing jail, the God Worshippers were leaderless; Yang Xiuqing, an illiterate charcoal burner, fell into a trance and spoke as the Heavenly Father, and later that year Xiao Chaogui spoke as Jesus. When Hong returned he accepted both voices as genuine. Believers took the descents as heaven's direct government of the community; for the next eight years the Father's words through Yang could overrule anyone, Hong included.",
  "", "approx", "official record",
  "Taiping records of the Heavenly Father's descents (Tianfu shengzhi; Tianfu xiafan zhaoshu, 1852), as cited in the secondary literature; the date of the first descent was not verified in this pass.")
e("1850-10", "October 1850 (Daoguang 30, ninth lunar month)", "month", "qing",
  "Beijing", "The throne sends Lin Zexu against the Guangxi risings",
  "Faced with spreading disorder in Guangxi, the new Xianfeng emperor recalled Lin Zexu, the commissioner who had confronted the British over opium in 1839, and appointed him imperial commissioner to suppress it. Lin, aged 65 and ill, set out from Fujian but died at Chaozhou in Guangdong on the way, in November 1850, before reaching the province.",
  "", "approx", "official record",
  "Secondary literature on Lin Zexu's last appointment (dates not verified in this pass); Volume II, Opium War chapter, records his death in 1850 on his way to fight the Taiping.")
e("1851-01-11", "11 January 1851 (Daoguang 30, 12th month, 10th day: Hong's 37th birthday)", "day", "hong",
  "Jintian, Guiping county, Guangxi", "The God Worshippers rise at Jintian",
  "The God Worshippers, gathered at Jintian village with their families and property pooled in a common treasury, declared the Taiping Tianguo, the Heavenly Kingdom of Great Peace; Hong was hailed as Heavenly King, though the formal proclamation of his title and of the subordinate kings followed in 1851 at Wuxuan and Yongan. The aim was now open: not only to destroy idols but to overthrow the Manchu 'demons' on the throne.",
  "", "approx", "official record",
  "BDCC, Hong Xiuquan: in January 1851 the followers set up the Taiping Tianguo and Hong was declared Heavenly King; the exact day (his birthday) follows the standard reconstruction and was not verified in this pass.")
e("1852-01", "Winter 1851–52, Yongan (printed 1852)", "range", "yang",
  "Yongan, Guangxi", "The Father unmasks a traitor in the camp",
  "Besieged in Yongan, the Taiping leaders heard the Heavenly Father, speaking through Yang, name a soldier, Zhou Xineng, as a traitor plotting with the Qing. Zhou was interrogated before the assembly and executed with his accomplices. The episode was printed in 1852 as the Tianfu xiafan zhaoshu, so that every Taiping reader would know the Father saw hidden things; to believers it was proof, and to later historians it is the clearest example of how the trances served discipline and Yang's power.",
  "", "approx", "official record",
  "Tianfu xiafan zhaoshu (1852), as summarised in the secondary literature; the exact date of the Zhou Xineng episode was not verified in this pass.")
e("1852-04", "April 1852 (Xianfeng 2)", "month", "hamberg",
  "Hong Kong", "A refugee cousin of the rebel king arrives",
  "Hong Rengan, who had missed the rising and escaped Qing arrests in Guangdong, reached Hong Kong and came to Hamberg. Over the next year Hamberg questioned him about the visions, the tracts, the God Worshippers and the first battles, filling in a story that foreigners had so far known only as rumour of a Christian rebellion.",
  "", "verified", "secondhand",
  "BDCC, Hong Rengan: in April 1852 he fled to Hong Kong and met Theodore Hamberg.")
e("1853-03-19", "19 March 1853 (Xianfeng 3, second lunar month)", "day", "hong",
  "Nanjing", "The Heavenly King takes Nanjing and names it Tianjing",
  "After a march down the Yangzi from Wuchang, Taiping forces arrived before Nanjing on 8 March and took the city on 19 March, killing much of the Manchu garrison and its families. Hong entered and made the former Ming capital his Heavenly Capital, Tianjing, which he would not leave again.",
  "", "verified", "official record",
  "BDCC, Hong Xiuquan (Nanjing taken March 1853, renamed Tianjing); Lindley, Ti-Ping Tien-Kwoh vol. I ('on the 8th the Ti-ping forces sat down before the walls'); capture date as standard.")
e("1853-04-27", "Wednesday 27 April 1853", "day", "meadows",
  "Ashore at Nanjing, from HMS Hermes", "'The same as ourselves!': a British interpreter among the kings",
  "Within an hour or two of the Hermes anchoring, Meadows went ashore and was received by two Taiping chiefs, the Northern King and the Assistant King (identified by historians as Wei Changhui and Shi Dakai). Told to kneel, he refused. Asked whether the English worshipped God the Heavenly Father, he said they had done so for eight or nine hundred years, and the Northern King exclaimed that they were all brethren. A paper they gave him declared the Taiping sovereign the true lord of the whole world and warned the British not to help the Manchus.",
  "he is the second Son of God", "verified", "firsthand",
  "Meadows's report (Parliamentary Papers, Aug. 1853), reprinted in Callery and Yvan, History of the Insurrection in China, English trans. 1853, supplementary chapter (distantreader text).")
e("1853-05-01", "1 May 1853 (Taiping calendar: Guihao year, 3rd month, 26th day)", "day", "meadows",
  "HMS Hermes off Nanjing", "The kings' decree: Heaven has commissioned a ruler",
  "Before the Hermes left, the Taiping chiefs sent Bonham a written decree stating that Heaven had commissioned their sovereign to rule all under heaven, inviting the English to help destroy the 'impish foes' or to trade as before, and permitting them to come and go as brethren. It made no demand for tribute, but its language placed Britain below the Heavenly King; Bonham rejected the claim to supremacy and declared neutrality. An apology for the Taiping batteries' firing on the ship at Zhenjiang followed.",
  "", "verified", "official record",
  "Callery and Yvan (English trans. 1853), supplementary chapter, from the Parliamentary Papers.")
e("1853-09", "September 1853", "month", "hamberg",
  "Hong Kong", "The missionary baptises the visionary's cousin",
  "Hamberg baptised Hong Rengan, the first of the Heavenly King's family to receive baptism from a missionary. He did so while drafting the account of the visions, whose manuscript forms part of his half-yearly report to Basel for the second half of 1853.",
  "", "verified", "official record",
  "BDCC, Hong Rengan (baptised by Hamberg, Sept. 1853); Basel Mission Archives A-01.02(1853),47 (report whose first 24 pages appear to be the manuscript of the printed Visions).")
e("1853-12", "Second half of 1853 (report to Basel)", "range", "hamberg",
  "Hong Kong", "The manuscript of the first outsider's account",
  "In his report to the Basel Mission for July–December 1853 Hamberg set out the Taiping story in detail: the illness, the visions, the tracts, the God Worshippers in Guangxi; the report also contains a biography of a cousin of the leader. Its first 24 pages appear to be the manuscript of the book printed the following year. Hamberg wrote as a missionary who thought Hong sincere but his teaching mixed with error, and who hoped the movement could be guided toward orthodox Christianity.",
  "", "verified", "firsthand",
  "Basel Mission Archives, Hamberg's bi-annual report for the second half of 1853 (description).")
e("1854-02", "Early 1854 (Hong Kong, China Mail office)", "year", "zeng",
  "Hunan", "A Confucian general's proclamation against the 'Yue bandits'",
  "As his new Hunan Army set out, Zeng Guofan issued a proclamation calling on scholars and gentry to rise against the rebels from Guangdong and Guangxi. He did not dispute their visions; he attacked what followed from them: a foreign god, the burning of Confucian books, the smashing of temples and ancestral tablets, and the claim that all men's property belonged to the Heavenly Father. The war, he argued, was for the Chinese moral order itself, not only for the dynasty.",
  "", "approx", "official record",
  "Zeng Guofan, 'Proclamation against the Yue bandits' (Tao Yue fei xi), 1854, as summarised in the secondary literature; the exact month was not verified in this pass.")
E[-1]["date_display"] = "Early 1854 (Xianfeng 4)"
e("1854-04", "1854, printed by the China Mail office, Hong Kong", "year", "hamberg",
  "Hong Kong", "The Visions of Hung-Siu-Tshuen is printed",
  "Hamberg's 63-page book appeared in Hong Kong and was soon reprinted in London, giving English readers the first connected account of the man behind the rising. It set out the visions as Rengan had told them, without endorsing them, and gave the movement a biography, a Christian source in Liang Fa's tracts, and a missionary's sympathy. Hamberg died in Hong Kong in May 1854.",
  "", "verified", "firsthand",
  "Basel Mission Archives A.194 (Hong Kong, 1854, 63 pp.); e-aoi/HathiTrust records (China Mail Office, 1854). Death month as standard, not re-verified.")
e("1856", "1856", "year", "meadows",
  "London", "Meadows argues the rebels are sincere and must be let alone",
  "In The Chinese and their Rebellions Meadows argued from his Nanjing interviews that the Taiping leaders believed what they said and that their creed, however strange to Europeans, gave them a discipline the Qing lacked. Britain, he urged, should stay strictly neutral and let China settle which dynasty would rule.",
  "", "approx", "later firsthand",
  "Meadows, The Chinese and their Rebellions (London, 1856); argument summarised from the secondary literature, text not checked in this pass.")
e("1856-09-02", "2 September 1856 (Xianfeng 6)", "day", "yang",
  "Nanjing", "The voice of the Father is silenced",
  "In August 1856, speaking as the Heavenly Father, Yang demanded that Hong grant him the title of 'Ten Thousand Years', reserved for the sovereign. Hong appeared to agree and summoned his other kings; on 2 September Wei Changhui's troops killed Yang and his household, and in the following weeks thousands of his followers. Wei was himself killed soon after. After the crisis the Heavenly Father no longer spoke through anyone, and Hong governed alone through his edicts and his relatives.",
  "", "approx", "official record",
  "BDCC, Hong Xiuquan (1856 attempt on the throne and deaths of four leaders); the day follows the standard chronology and was not re-verified in this pass.")
# Elgin cluster
e("1858-11-20", "Saturday 20 – Sunday 21 November 1858", "range", "elgin",
  "HMS Furious off Nanjing", "Fired on beneath the walls of the Heavenly Capital",
  "Elgin's squadron, led by the Lee under orders to show a flag of truce if fired on, was fired on by the Taiping forts at Nanjing despite its white flag. The Retribution had a man killed and two badly wounded, and one ball entered Elgin's own cabin. Next morning the ships bombarded the nearest forts, and Elgin wrote that he regretted having been forced to do it.",
  "forced to do what we have done", "verified", "firsthand",
  "Elgin, Letters and Journals (1872), journal for 20–21 Nov. 1858.")
e("1858-11-22", "Monday 22 November 1858", "day", "elgin",
  "On the Yangzi above Nanjing", "A rebel chief writes to his 'humble younger brother'",
  "In the night a letter arrived from a Taiping chief, written in the movement's family language and asking the British to join in annihilating the 'demons', the Imperialists; the attack, he said, had been a mistake. Elgin answered with a proclamation that he had come up the river peacefully and punished the forts for an insult. Villagers brought twelve fowls and two pieces of red bunting.",
  "praying us to join them in annihilating the 'demons' (Imperialists).", "verified", "firsthand",
  "Elgin, Letters and Journals (1872), journal for 22 Nov. 1858.")
e("1858-12-02", "Thursday 2 December 1858", "day", "elgin",
  "On the Yangzi, between Wuhu and Hankou", "Temples destroyed, and a worship of their own",
  "Passing ruined river towns, Elgin noted that the Taiping did away with the rival temples of China's many cults by destroying them all, and that they had a worship of their own. His journal through these weeks records towns 'almost entirely destroyed' and people fleeing at the rumour of an attack.",
  "they have a worship of their own.", "verified", "firsthand",
  "Elgin, Letters and Journals (1872), journal for 2 and 7 Dec. 1858.")
e("1858-12-17", "Friday 17 December 1858", "day", "elgin",
  "Countryside on the lower Yangzi", "A landowner on rebels who pray before meat",
  "Walking ashore, Elgin visited a small landowner whose brother held the highest literary degree. The man told him that the rebels took what they pleased in the countryside, saying it belonged to their Heavenly Father, and that before meals they prayed to the Heavenly Father with a vow to destroy the 'demons'. He added, Elgin wrote, that the Heavenly Father did not seem to do much for them.",
  "saying that it belonged to their Heavenly Father.", "verified", "secondhand",
  "Elgin, Letters and Journals (1872), journal for 17 Dec. 1858.")
e("1858-12-29", "Wednesday 29 December 1858", "day", "elgin",
  "Off Nanjing, in snow", "Three fathoms of yellow silk from the Heavenly Capital",
  "Returning downriver, Elgin stayed aboard and sent Laurence Oliphant, Thomas Wade, Horatio Lay and another officer ashore. The Nanjing authorities sent him a letter written on a roll of yellow silk some three fathoms long, which he called a rhapsody in verse full of their theology. Historians identify it as an edict in Hong Xiuquan's own name, recounting his ascent to heaven and calling the foreigners to worship the Heavenly Father and Elder Brother.",
  "a rhapsody, in verse, with a vast infusion of their extraordinary theology.", "verified", "firsthand",
  "Elgin, Letters and Journals (1872), journal for 29 Dec. 1858; identification of the silk letter with Hong's edict to Elgin from the secondary literature (approx).")
e("1858-12-29", "December 1858 (Xianfeng 8; Taiping year Wuwu)", "range", "hong",
  "Tianjing (Nanjing)", "The Heavenly King retells his ascent to a British envoy",
  "Hong's verse edict for Elgin, as historians translate it, told the foreign 'younger brothers' that he had been taken up to heaven in 1837, had seen the Father and the Elder Brother, and had been sent down to rule; it invited them to join in worship and in the destruction of the demons. It is one of the few places where Hong told the vision to foreigners in his own voice, twenty-one years after the event.",
  "", "approx", "later firsthand",
  "Edict to Elgin, 1858, known through modern translations (digest); delivery on yellow silk confirmed by Elgin's journal for 29 Dec. 1858.")
e("1858-12-30", "Thursday 30 December 1858", "day", "elgin",
  "Off Nanjing", "The Heavenly King is 'invisible'",
  "The emissaries returned at seven in the evening from the yamen of a chief who said he ranked third in the Nanjing government. He told them the November bombardment had killed three officers and twenty men, and that the gunners who fired on the British had been beheaded. Of the original chief, Hong, Elgin heard that he was shut up with some three hundred wives and was never seen. Nanjing struck him as more desolate than any town he had visited.",
  "they had beheaded the soldiers who fired at us!", "verified", "secondhand",
  "Elgin, Letters and Journals (1872), journal for 30 Dec. 1858.")
e("1859-04", "April 1859 (Xianfeng 9)", "month", "rengan",
  "Tianjing (Nanjing)", "The cousin reaches the Heavenly Capital and is made a king",
  "After six years among missionaries in Hong Kong, Hong Rengan made his way overland to Nanjing. His cousin, without trusted kin since 1856, made him the Shield King, generalissimo and prime minister within weeks. For the missionaries who had known him, it seemed a chance that a baptised Christian might reform the Heavenly Kingdom from within.",
  "", "verified", "official record",
  "BDCC, Hong Rengan: Nanjing April 1859, made generalissimo and prime minister.")
e("1859-08", "1859 (Taiping year Jiwei)", "year", "rengan",
  "Tianjing (Nanjing)", "A New Treatise: railways, banks and newspapers for Heaven's kingdom",
  "Rengan's Zizheng xinpian proposed that the Taiping state build railways and steamships, open banks and a postal service, issue patents, publish newspapers and deal with Western nations as equals. Hong annotated the printed text, approving some proposals and rejecting others; few were ever carried out.",
  "", "approx", "firsthand",
  "BDCC, Hong Rengan (reforms rejected by Hong in the early 1860s); month of printing not verified.")
e("1859-11-06", "Sunday 6 November 1859 (as dated in 1909)", "day", "yungwing",
  "Shanghai", "A Yale graduate sets out to judge the rebels",
  "Yung Wing left Shanghai with a small party, travelling by Suzhou toward Nanjing, to see for himself whether the Taiping were fit to govern China. He wrote it all down some fifty years later.",
  "On the 6th of November, 1859, we left Shanghai.", "approx", "later firsthand",
  "Yung Wing, My Life in China and America (1909), ch. 10; the year is internally contradicted (return dated January 1861), so the date is marked approx.")
e("1859-11-18", "18 November (1859 by the memoir's opening date)", "day", "yungwing",
  "Nanjing", "Old friends in the Heavenly Capital",
  "At Nanjing Yung Wing called on the Shield King, Hong Rengan, whom he had known in Hong Kong in 1856 as a preacher under James Legge. He put to him seven proposals: a modern army and military and naval schools, a civil government of experienced men, a banking system and standard weights, graded public schools using the Bible as a textbook, and industrial schools. A Taiping official explained that the Heavenly King was a younger brother of Christ.",
  "", "approx", "later firsthand",
  "Yung Wing (1909), ch. 10 (meeting with Kan Wong; seven proposals; 'younger brother of Christ').")
e("1859-12-27", "27 December (1859 by the memoir's opening date)", "day", "yungwing",
  "Nanjing", "He returns the seal and asks for a passport",
  "Hong Rengan sent him a wooden seal and a yellow satin commission conferring a Taiping rank of the fourth grade. Yung Wing returned it, offering help only if his proposals were adopted, and asked instead for a pass to travel through Taiping country. He left with strong doubts that the cause would succeed, judging the imperialists as culpable as the rebels in the war's cruelty.",
  "of the final success of which I had strong doubts", "approx", "later firsthand",
  "Yung Wing (1909), ch. 10; year contradicted by the memoir's own return date ('January, 1861').")
e("1859-07", "Summer 1859", "month", "lindley",
  "Victoria, Hong Kong", "A young sailor arrives in China",
  "Lindley arrived at Hong Kong in the ship Emeu. Within a year, working on Yangzi steamers, he had met the Taiping and been won over by their worship and discipline, as he would tell it in his 1866 book.",
  "In the summer of 1859, I arrived before the town of Victoria", "verified", "later firsthand",
  "Lindley, Ti-Ping Tien-Kwoh (1866), vol. I, ch. I.")
e("1860-10", "Autumn 1860 (Xianfeng 10)", "month", "roberts",
  "Tianjing (Nanjing)", "The teacher arrives in his pupil's capital",
  "At Hong Xiuquan's invitation Roberts came to Nanjing, where he was given a place in the household of Hong Rengan and a role in foreign affairs. He was received as the Heavenly King's old teacher but found he was expected to accept Hong's revelations, including his place as God's son, rather than to correct them.",
  "", "approx", "later firsthand",
  "Wikipedia, Issachar Jacox Roberts (Nanjing 1860, adviser to Hong Rengan); the month of arrival was not verified in this pass.")
e("1860-11", "1860 (Xianfeng 10; Taiping year Gengshen)", "year", "lindley",
  "Suzhou", "In the Loyal King's camp",
  "Lindley met Li Xiucheng at Suzhou, newly taken by the Taiping, and entered his service. His book describes Saturday-sabbath worship there and, later, households taught the Lord's Prayer; to him the Taiping were Christians whose errors were those of new converts, not impostors.",
  "", "approx", "later firsthand",
  "Lindley, Ti-Ping Tien-Kwoh (1866), vol. I, chs. III ff. (Suzhou, Chung-wang; sabbath worship; illustration 'Teaching the Lord's Prayer in a middle-class Ti-ping household'); date of first meeting not given exactly.")
e("1862-01-20", "January 1862 (Xianfeng 11, twelfth lunar month)", "month", "roberts",
  "Nanjing to Shanghai", "Roberts flees and denounces his former pupil",
  "After a quarrel in which he accused Hong Rengan of killing his servant, Roberts left Nanjing aboard the British gunboat Renard. In letters printed in the Shanghai and missionary press he now condemned the Taiping religion as blasphemy and Hong Xiuquan as unfit to rule, and urged that the movement be opposed. For Protestant opinion abroad, the testimony of Hong's own teacher counted heavily.",
  "", "approx", "firsthand",
  "Wikipedia, Issachar Jacox Roberts (left Jan. 1862 aboard the Renard; accused Hong of murdering his servant; 'thereafter fiercely critical'); the wording and publication date of his letter were not verified, so no quotation is given.")
e("1862-06", "1862 (printed Tianjing, Taiping year Renxu)", "year", "hong",
  "Tianjing (Nanjing)", "The court prints the earliest version of the vision",
  "The Taiping government printed the Taiping tianri, the court chronicle of Hong's life to 1848, including the ascent of 1837. Compiled some fourteen years earlier, it became the official version at the moment Hong's kingdom was losing the lower Yangzi to Qing and foreign-led armies.",
  "", "approx", "official record",
  "Taiping tianri, printed 1862 (month not known); described in the secondary literature.")
# 1864
e("1864-06-01", "1 June 1864 (Tongzhi 3, fourth lunar month)", "day", "hong",
  "The Heavenly King's palace, Tianjing (Nanjing)", "The Heavenly King dies in the besieged capital",
  "Hong died in his palace with the Hunan Army's lines drawn around the city and its people short of food. Accounts of the cause differ: Li Xiucheng's deposition describes an illness after Hong had told the starving city to live on 'sweet dew', wild plants gathered as heavenly food, while Zeng Guofan reported to the throne, from a palace woman's testimony, that he had taken poison. Historians leave the question open. His sixteen-year-old son was enthroned on 6 June.",
  "", "verified", "official record",
  "BDCC, Hong Xiuquan (died 1 June 1864; son succeeded 6 June); causes as reported by Li and Zeng (see their entries).")
e("1864-06-02", "Late May–June 1864, as written in July–August 1864", "range", "lixiucheng",
  "Tianjing (Nanjing)", "'Sweet dew' and a king who trusted only Heaven",
  "In his deposition Li recalled urging Hong to break out of the doomed capital and being told that the Heavenly Father and Elder Brother would protect the city and that he, Hong, held the true mandate. When food ran out Hong ordered the people to eat 'sweet dew', and himself ate it; he fell ill and died. Li wrote this as a prisoner of the man who had destroyed the kingdom, and Zeng later cut parts of the text.",
  "", "approx", "later firsthand",
  "Li Xiucheng's deposition (1864; English trans. W. T. Lay, 1865), as summarised in the secondary literature; wording not checked, so no quotation.")
e("1864-07-19", "19 July 1864 (Tongzhi 3)", "day", "zeng",
  "Nanjing", "The walls are breached; the Heavenly Capital falls",
  "Zeng Guoquan's troops exploded a mine under the wall by the Taiping Gate early in the afternoon and by evening held every gate. Fires set in the looting burned for a week. Zeng Guofan reported to the throne that 100,000 or more rebels had died in the city, a commander's figure that historians treat with caution.",
  "", "verified", "official record",
  "Third Battle of Nanjing (Wikiwand): mine under Taiping Gate about 1 p.m., 19 July; fires to 26 July; Zeng's reported toll of 200,000–300,000 is unverified.")
E[-1]["digest"] = E[-1]["digest"].replace("100,000 or more rebels had died in the city", "two to three hundred thousand rebels had died in and around the city")
e("1864-07-22", "22 July 1864", "day", "lixiucheng",
  "Fangshan, south-east of Nanjing", "The Loyal King is captured",
  "Li had broken out of the city with the young Heavenly King on the night of the fall, Separated in the confusion, he was found hiding near Fangshan by villagers and handed over to the Qing.",
  "", "verified", "official record",
  "Third Battle of Nanjing (Wikiwand): captured 22 July 1864 near Square Mountain (Fangshan).")
e("1864-07-28", "28 July 1864", "day", "zeng",
  "Nanjing", "Zeng arrives and questions the prisoner",
  "Zeng Guofan came down from Anqing and took over the interrogation of Li Xiucheng, who was writing a long account of the kingdom in his cage. Over the following evenings Zeng read and edited it, removing passages unflattering to his army, and had it copied for the throne.",
  "", "verified", "firsthand",
  "Third Battle of Nanjing (Wikiwand) (Zeng arrives 28 July); Executed Today, Li Xiucheng (Zeng takes over interrogation 28 July and edits the confession).")
e("1864-07-30", "About 30 July 1864 (Tongzhi 3, sixth lunar month)", "range", "zeng",
  "Nanjing", "The body is found, examined and burned",
  "Guided by a woman of the palace, Zeng's men dug up Hong's body, buried within the palace grounds wrapped in yellow silk. Zeng examined it, reported to Beijing that the rebel chief had poisoned himself, and ordered the body burned and the ashes scattered, so that nothing would remain to be venerated.",
  "", "approx", "official record",
  "Zeng Guofan's memorial of July–August 1864 as summarised in the secondary literature; the date of exhumation and the poison report were not verified in this pass.")
e("1864-07-31", "Late July 1864 (Tongzhi 3)", "range", "qing",
  "Beijing", "The throne rewards the brothers Zeng",
  "On receiving Zeng's reports of the capital's fall, the court of the Tongzhi emperor, under the regency of the empresses dowager, rewarded Zeng Guofan with the rank of marquis and his brother Zeng Guoquan with that of earl, and ordered that the captured leaders be sent to Beijing; Zeng had Li Xiucheng executed before the order could be obeyed.",
  "", "approx", "official record",
  "Secondary literature on the Qing rewards of 1864 (not verified in this pass); Executed Today on Zeng executing Li despite expected orders from Beijing.")
e("1864-08-07", "7 August 1864", "day", "lixiucheng",
  "Nanjing", "The Loyal King is executed",
  "Having finished a deposition of some fifty thousand characters, Li Xiucheng was put to death at Nanjing on Zeng Guofan's order. The edited text reached Beijing; an English translation by W. T. Lay was printed in Shanghai the next year, the first insider history of the Heavenly Kingdom to reach foreign readers.",
  "", "verified", "official record",
  "Executed Today, 7 Aug. 1864 (Platt's 'fifty-thousand-word confession'); Third Battle of Nanjing (Wikiwand).")
e("1864-10-25", "October–November 1864, as stated in captivity", "range", "rengan",
  "Nanchang, Jiangxi", "Version three: the cousin's last telling",
  "Captured in Jiangxi with remnants of the Taiping court in October, Hong Rengan gave written statements to his Qing interrogators. He again told the story of his cousin's illness and ascent, the tracts and the God Worshippers, now for enemies who would execute him, and he defended his own conduct and faith. It is the latest of the three main versions: written twenty-seven years after the visions, by the man whose telling Hamberg had recorded.",
  "", "approx", "later firsthand",
  "Hong Rengan's depositions (1864), Qing archives; known through modern translations (digest). Capture month not verified; no pre-1929 English translation confirmed.")
e("1864-11-23", "23 November 1864 (Tongzhi 3)", "day", "qing",
  "Nanchang, Jiangxi", "The Shield King is executed",
  "Hong Rengan was put to death at Nanchang by the Qing authorities of Jiangxi, together with others of the Taiping court captured with him; the young Heavenly King, Hong Tianguifu, had by standard accounts been executed in the same city a few days earlier. With them the line of Hong Xiuquan's family government ended, though Taiping armies fought on in the south for some years.",
  "", "verified", "official record",
  "BDCC, Hong Rengan (executed 23 Nov. 1864; place from the secondary literature). Execution of Hong Tianguifu in Nov. 1864 at Nanchang as standard, not re-verified.")
E[-1]["digest"] = E[-1]["digest"].replace("had been executed in the same city the month before", "had been executed in the same city a few days earlier")
e("1866-06", "1866 (London)", "year", "lindley",
  "London", "A partisan calls it the first Christian movement in modern Asia",
  "Two years after the fall of Nanjing, Lindley published his two-volume history, denouncing Britain for having helped the Qing crush a people who had abandoned idols for the Bible. His preface called the Taiping rising the first Christian movement in modern Asia; British officials and many missionaries, by then, called it a blasphemous rebellion. Neither verdict is adopted here; both are positions of 1866.",
  "the first Christian movement in modern Asia", "verified", "later firsthand",
  "Lindley, Ti-Ping Tien-Kwoh (1866), vol. I, Preface.")

E.sort(key=lambda x: x["date_iso"])
ch["entries"] = E

ch["claims"] = [
 {"date_iso": "1837-04-05", "date_display": "spring 1837", "eye": "hong", "claim": "Taken up to heaven in illness, met the golden-bearded Father and the Elder Brother, received a sword; seen 1837, first written c. 1848", "form": "vision account", "evidence": "Taiping tianri (compiled c. 1848, printed 1862)", "confidence": "approx"},
 {"date_iso": "1837-04-06", "date_display": "spring 1837 (told 1852–53)", "eye": "hamberg", "claim": "Hong lay ill about forty days, saw an old man and a middle-aged man, and was thought mad by some; written 1853 from the cousin's telling", "form": "report", "evidence": "Hamberg, Visions of Hung-Siu-Tshuen (1854); Basel Mission report, 1853", "confidence": "verified"},
 {"date_iso": "1843-06", "date_display": "1843", "eye": "hamberg", "claim": "On reading Liang Fa's tracts Hong identified the old man as God and the younger man as Jesus, his elder brother", "form": "report", "evidence": "Hamberg (1854); BDCC, Hong Xiuquan", "confidence": "verified"},
 {"date_iso": "1847-04", "date_display": "spring 1847", "eye": "roberts", "claim": "Taught Hong about two months and declined to baptise him, doubting his motives", "form": "letter", "evidence": "BDCC, Hong Xiuquan; Roberts's later published recollections", "confidence": "verified"},
 {"date_iso": "1848-04-06", "date_display": "spring 1848", "eye": "yang", "claim": "The Heavenly Father speaks through Yang in trance; the God Worshippers and then Hong accept the voice", "form": "church record", "evidence": "Taiping records of the Father's descents (printed from 1852)", "confidence": "approx"},
 {"date_iso": "1851-01-11", "date_display": "January 1851", "eye": "hong", "claim": "The Taiping Tianguo proclaimed at Jintian; Hong hailed as Heavenly King", "form": "other", "evidence": "BDCC, Hong Xiuquan", "confidence": "verified"},
 {"date_iso": "1853-04-27", "date_display": "27 April 1853", "eye": "meadows", "claim": "The Northern King tells a British envoy that the Taiping lord is 'the second Son of God' and ruler of the world", "form": "report", "evidence": "Meadows's report, Parliamentary Papers 1853 (in Callery and Yvan, Eng. trans. 1853)", "confidence": "verified"},
 {"date_iso": "1853-09", "date_display": "September 1853", "eye": "hamberg", "claim": "Hamberg baptises Hong Rengan, his source for the visions", "form": "church record", "evidence": "BDCC, Hong Rengan", "confidence": "verified"},
 {"date_iso": "1854-02", "date_display": "1854", "eye": "zeng", "claim": "Zeng's proclamation condemns the Taiping as destroyers of Confucian teaching and worshippers of a foreign god", "form": "other", "evidence": "Tao Yue fei xi, as summarised in the secondary literature", "confidence": "approx"},
 {"date_iso": "1856-09-02", "date_display": "2 September 1856", "eye": "yang", "claim": "After demanding imperial honours in the Father's voice, Yang is killed; the Father's voice is heard no more", "form": "other", "evidence": "BDCC, Hong Xiuquan; standard chronology", "confidence": "approx"},
 {"date_iso": "1858-12-29", "date_display": "29 December 1858", "eye": "elgin", "claim": "Receives a verse letter on yellow silk, 'a rhapsody' of Taiping theology, from the Heavenly Capital", "form": "diary", "evidence": "Elgin, Letters and Journals (1872)", "confidence": "verified"},
 {"date_iso": "1859-11-18", "date_display": "18 November 1859 (year disputed)", "eye": "yungwing", "claim": "Told that the Heavenly King is Christ's younger brother; offers seven reforms, refuses rank; written c. 1909", "form": "other", "evidence": "Yung Wing, My Life in China and America (1909), ch. 10", "confidence": "approx"},
 {"date_iso": "1862-01-20", "date_display": "January 1862", "eye": "roberts", "claim": "Hong's former teacher leaves Nanjing and publicly condemns the Taiping and their king", "form": "letter", "evidence": "Wikipedia, Issachar Jacox Roberts; Shanghai press, 1862 (not checked)", "confidence": "approx"},
 {"date_iso": "1864-06-01", "date_display": "1 June 1864", "eye": "lixiucheng", "claim": "Hong trusted Heaven to save the city, ordered the people to eat 'sweet dew', fell ill and died; written July–August 1864", "form": "court record", "evidence": "Li Xiucheng's deposition (Eng. trans. W. T. Lay, 1865)", "confidence": "approx"},
 {"date_iso": "1864-07-30", "date_display": "c. 30 July 1864", "eye": "zeng", "claim": "Reports that Hong took poison; has the body exhumed and burned", "form": "report", "evidence": "Zeng's memorial to the throne, as summarised in the secondary literature", "confidence": "approx"},
 {"date_iso": "1864-11-23", "date_display": "23 November 1864", "eye": "qing", "claim": "Hong Rengan, whose telling of the visions Hamberg recorded, is executed at Nanchang", "form": "court record", "evidence": "BDCC, Hong Rengan", "confidence": "verified"}
]

ch["convergences"] = [
 {"date": "1837-04-05", "label": "The illness of spring 1837, in three versions", "eyes": ["hong", "hamberg", "rengan"],
  "note": "The court chronicle (c. 1848) gives a heaven with a Mother, a wife and Confucius on trial; Hamberg (1853–54), from Rengan's telling, gives forty days of illness, an old man, a middle-aged man and a family afraid he was mad; Rengan's own 1864 statement retells it for his executioners. All three agree on the old man and the sword."},
 {"date": "1847-04", "label": "Spring 1847: two cousins at a Baptist chapel in Guangzhou", "eyes": ["roberts", "hong", "rengan"],
  "note": "Roberts saw an earnest pupil whose motives he doubted and did not baptise him; for the cousins, it was their only formal instruction in the faith they had already preached for four years."},
 {"date": "1853-04-27", "label": "April–May 1853: the first British visit to the Heavenly Capital", "eyes": ["meadows", "hong", "hamberg"],
  "note": "While Meadows was being told at Nanjing that the Taiping lord was the second Son of God, Hamberg in Hong Kong was hearing from the lord's cousin how that belief had begun. Both concluded the leaders were sincere; neither accepted the claim."},
 {"date": "1856-09-02", "label": "1856: the Father's voice ends; the British case for neutrality", "eyes": ["yang", "meadows", "hong"],
  "note": "In the year Meadows published his argument that the Taiping's faith gave them strength, the movement's own oracle was killed in Nanjing on Hong's order, and the kingdom never recovered its unity."},
 {"date": "1858-12-29", "label": "December 1858: a verse edict on yellow silk", "eyes": ["elgin", "hong"],
  "note": "Hong retold his ascent to heaven for a British envoy; Elgin, who had bombarded his forts a month earlier, called the letter a rhapsody of extraordinary theology and heard that its author was never seen."},
 {"date": "1859-11-18", "label": "1859–60: visitors in the Shield King's house", "eyes": ["yungwing", "rengan", "roberts", "lindley"],
  "note": "Yung Wing put modernising proposals to the cousin he had known in Hong Kong; Roberts arrived in 1860 as an honoured adviser; Lindley, newly arrived, was turning partisan. If Yung Wing's visit was really in late 1860, as his own dates suggest, Roberts was already in the city."},
 {"date": "1864-06-01", "label": "June–August 1864: the death of the Heavenly King and the fall of Tianjing", "eyes": ["hong", "lixiucheng", "zeng", "qing"],
  "note": "Li, writing in a cage, records illness after eating 'sweet dew'; Zeng, his jailer and editor, reports poison and burns the body; the court rewards the victors. The cause of death stays contested."},
 {"date": "1864-11-23", "label": "Autumn 1864: the last teller of the vision", "eyes": ["rengan", "qing", "hamberg"],
  "note": "The cousin whose account Hamberg printed in 1854 gave his final version to Qing officials and was executed at Nanchang; the missionary who baptised him had been dead ten years."}
]

ch["ties"] = [
 {"a": "hong", "b": "rengan", "kind": "relative", "note": "Paternal cousins; Rengan was among the first to accept the visions in 1843 and became Hong's prime minister in 1859."},
 {"a": "rengan", "b": "hamberg", "kind": "met", "note": "Rengan came to Hamberg in Hong Kong in April 1852, told him the story of the visions and was baptised by him in September 1853."},
 {"a": "hamberg", "b": "hong", "kind": "mentioned", "note": "Hamberg never met Hong; his book is built on the cousin's account and on Taiping documents."},
 {"a": "hong", "b": "roberts", "kind": "met", "note": "Roberts taught Hong in Guangzhou in 1847 and lived in his capital from 1860 to 1862, ending as his denouncer."},
 {"a": "roberts", "b": "rengan", "kind": "met", "note": "Roberts lived in Rengan's household in Nanjing and left in January 1862 accusing him of killing his servant."},
 {"a": "yungwing", "b": "rengan", "kind": "met", "note": "They had known each other in Hong Kong in 1856; at Nanjing Rengan tried to bind Yung Wing to the cause with a Taiping rank."},
 {"a": "hong", "b": "yang", "kind": "influenced", "note": "Hong accepted Yang's trances as the Heavenly Father's voice, which could rebuke him; in 1856 Hong's other kings killed Yang."},
 {"a": "meadows", "b": "hong", "kind": "opposite sides", "note": "Meadows never saw Hong but was the first British official told, at Nanjing, of his claim to be God's second son."},
 {"a": "elgin", "b": "hong", "kind": "opposite sides", "note": "Elgin's squadron shelled the Nanjing forts in November 1858; a month later Hong's verse edict was sent to him on yellow silk."},
 {"a": "lindley", "b": "lixiucheng", "kind": "met", "note": "Lindley served under the Loyal King from 1860 and made him the hero of his history."},
 {"a": "zeng", "b": "lixiucheng", "kind": "met", "note": "Zeng interrogated Li after his capture, edited his deposition and ordered his execution."},
 {"a": "zeng", "b": "hong", "kind": "opposite sides", "note": "The Confucian general's war against the Heavenly King ended with Zeng examining Hong's exhumed body."},
 {"a": "yungwing", "b": "zeng", "kind": "met", "note": "After rejecting the Taiping, Yung Wing entered Zeng Guofan's service in 1863 to buy machinery abroad (later career, outside this chapter's records)."}
]

ch["threads_out"] = [
 {"to": "v2:opium-war", "note": "Lin Zexu, the commissioner whose seizure of opium at Guangzhou in 1839 began the First Opium War, was recalled in 1850 to suppress the Guangxi risings and died on the way. Hong had sat the examinations in the same Guangzhou in the 1830s, and the treaty that ended that war was signed off Nanjing in 1842, eleven years before it became the Heavenly Capital."},
 {"to": "mahdi-1881", "note": "Charles Gordon commanded the foreign-officered Ever-Victorious Army against the Taiping in 1863–64, earning the name 'Chinese Gordon'; twenty years later he died at Khartoum in January 1885 when the forces of the Sudanese Mahdi, another leader acting on what he held to be a divine call, took the city."},
 {"to": "v10:guo-1877", "note": "Guo Songtao, China's first resident envoy in London, had helped Zeng Guofan raise and fund the Hunan Army against the Taiping in the 1850s; Zeng's son Zeng Jize succeeded Guo in London."},
 {"to": "v2:black-ships", "note": "News of the Taiping war reached Japan through Chinese accounts such as Luo Sen's, which Yoshida Shōin annotated in prison in 1854–55 as a warning of what foreign pressure and internal revolt could do to an Asian state."}
]

ch["images"] = [
 {"url": URL_HAMB_REPORT, "title": "Hamberg's report for the second half of 1853", "caption": "Theodore Hamberg's half-yearly report to the Basel Mission, whose first 24 pages appear to be the manuscript of The Visions of Hung-Siu-Tshuen: the second, secondhand version of the 1837 visions, taken down from Hong Rengan.", "date": "1853", "credit": "Basel Mission Archives, A-01.02(1853),47"},
 {"url": URL_HAMB_BM, "title": "The Visions of Hung-Siu-Tshuen (Hong Kong, 1854)", "caption": "Catalogue record of the 63-page printed book, issued from the China Mail office in Hong Kong in 1854, the first account in English of the visions behind the rising.", "date": "1854", "credit": "Basel Mission Archives, A.194"},
 {"url": "https://cudl.lib.cam.ac.uk/view/PR-CHINESE-SHEETS-00001", "title": "Taiping protection notice for a missionary's house, Ningbo", "caption": "A sheet issued under the seals of two Taiping commanders, Huang Wenjin and Fan Ruzeng, protecting the house of the missionary George Moule at Ningbo during the Taiping occupation of 1861–62: the kingdom's dealings with foreign Christians in a single document.", "date": "c. 1861–62", "credit": "Cambridge University Library (Moule collection), Cambridge Digital Library"},
 {"url": "https://collections.penn.museum/collections/object/42800", "title": "Coin of the Taiping Heavenly Kingdom", "caption": "A bronze coin reading 太平天国 (Taiping Tianguo, Heavenly Kingdom of Great Peace) with 聖寶 (sacred currency) on the reverse: the state the vision founded, in its own coinage.", "date": "1861–1864", "credit": "Penn Museum, object 29-127-3286"},
 {"url": "https://data.fitzmuseum.cam.ac.uk/id/object/238337", "title": "Large 'Tai Ping Tian Guo' copper coin", "caption": "A large copper piece inscribed Tai Ping Tian Guo; the museum judges it probably a fantasy piece because of an extra character and its size, so it is shown as an example of how uncertain the attribution of Taiping objects can be.", "date": "attributed 1850–1864", "credit": "Fitzwilliam Museum, Cambridge, CM.1087-2015"}
]

ch["further"] = [
 {"title": "Hamberg, The Visions of Hung-Siu-tshuen (HathiTrust catalogue)", "url": URL_HAMB_HATHI},
 {"title": "Letters and Journals of James, Eighth Earl of Elgin (1872), Project Gutenberg", "url": URL_ELGIN},
 {"title": "Yung Wing, My Life in China and America (1909), Standard Ebooks", "url": URL_YUNG},
 {"title": "Lindley, Ti-Ping Tien-Kwoh (1866), vols I and II, Project Gutenberg", "url": URL_LIND1},
 {"title": "Callery and Yvan, History of the Insurrection in China (English trans. 1853), with Meadows's report", "url": URL_CALLERY},
 {"title": "Biographical Dictionary of Chinese Christianity: Hong Xiuquan", "url": URL_BDCC_HX},
 {"title": "Biographical Dictionary of Chinese Christianity: Hong Rengan", "url": URL_BDCC_HR},
 {"title": "J. Milton Mackie, Life of Tai-ping-wang (1857), Internet Archive", "url": URL_MACKIE}
]

ch["vantage_key"] = "0 = the visionary and the voice that spoke for heaven; 1 = his kin, generals and teacher inside the movement; 2 = foreign visitors in Taiping country and the commanders who besieged it; 3 = the missionary in Hong Kong and the court in Beijing, writing from report; 4 = abroad, news only."

# reorder keys like smith chapter
order = ['id','title','short_title','subtitle','span','intro','calendar_note','eyes','entries','claims','convergences','ties','threads_out','images','further','vantage_key']
out = {k: ch[k] for k in order}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(out['eyes']), len(out['entries']), len(out['claims']), len(out['convergences']), len(out['ties']))
