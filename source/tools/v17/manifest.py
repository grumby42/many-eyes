import json
G='https://github.com/GITenberg/'
def u(repo,path): return G+repo+'/blob/master/'+path
P1929="Published before 1929; public domain in the US."
OLD="Published before 1929; long out of copyright (public domain in the US, and the creators died more than 70 years ago)."
def USGOV(agency): return "Work of the United States government ("+agency+"); not subject to copyright in the US."
OUT='/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol17/images/raw/'

XEN='The-First-Four-Books-of-Xenophon-s-Anabasis_22003'
BUR='On-Horseback-Through-Asia-Minor-Volume-1-of-2_58768'
BSH='The-Story-of-the-Submarine_50582'
COL='The-Boys-Book-of-Submarines_49873'
HOV='Hovey-s-Handbook-of-The-Mammoth-Cave-of-Kentucky-A-Practical-Guide-to-the-Regulation-Routes_49130'
FS='Fort-Sumter-National-Monument-South-Carolina_47217'
ING='The-Book-of-the-Ocean_56311'
OSB='Men-of-the-Old-Stone-AgeTheir-Environment-Life-and-Art_43820'
AEC='Worlds-Within-Worlds-The-Story-of-Nuclear-Energy-Volume-3-of-3-Nuclear-Fission-Nuclear-Fusion__49821'
NASM='Rockets-Missiles-and-Spacecraft-of-the-National-Air-and-Space-Museum-Smithsonian-Institution_57421'

HOVEY_HOLDER="Horace C. Hovey, Hovey's Hand-Book of the Mammoth Cave of Kentucky (Louisville: John P. Morton, 1909)"
OSB_HOLDER="Henry Fairfield Osborn, Men of the Old Stone Age: Their Environment, Life and Art (New York: Charles Scribner's Sons, 1915)"
NASM_HOLDER="Lynne C. Murphy et al., Rockets, Missiles, and Spacecraft of the National Air and Space Museum (Washington: Smithsonian Institution Press, 1976), which credits all its photographs to NASA"
NASA_PD=USGOV("NASA photograph, reproduced in a 1976 Smithsonian Institution booklet")

M=[
# ---------------- derinkuyu-1963
dict(file="xenophon-underground-houses-watson-page-128.jpg",chapter="derinkuyu-1963",title="Xenophon on the underground houses of Armenia",
 creator="Xenophon (text); J. S. Watson (translation and notes)",date="Events 401–400 BC; translation first published 1854; this reprint c. 1890s",why_public_domain=OLD,
 source_url=u(XEN,"22003-page-images/p128.png"),original_holder="The First Four Books of Xenophon's Anabasis, literally translated by J. S. Watson (New York: Arthur Hinds & Co., n.d., c. 1890s), p. 128",
 caption="A page scan of Anabasis Book IV, chapter 5, in Watson's translation: the Ten Thousand, struggling through the snow of the Armenian uplands, find villages whose 'houses were under ground, the entrance like the mouth of a well, but spacious below', with people descending by ladders and livestock kept inside. Watson's footnote quotes Ainsworth's Travels (1842) saying such houses could still be found there. These villages lay far east of Cappadocia; the passage is the oldest written account of the kind of dwelling, not a description of Derinkuyu."),
dict(file="cappadocia-malagob-burnaby-map-1877.jpg",chapter="derinkuyu-1963",title="Cappadocia on Burnaby's map of 1877, with 'Malagob'",
 creator="Edward Stanford's Geographical Establishment for Fred Burnaby",date="Published 1877",why_public_domain=OLD,
 source_url=u(BUR,"58768-h/images/i_maplg.jpg"),original_holder="Fred Burnaby, On Horseback through Asia Minor, vol. 1 (London: Sampson Low, Marston, Searle & Rivington, 1877), folding map 'A Map of Capt. Burnaby's Route' (detail)",
 caption="A detail of the folding map in Burnaby's travel book, cropped to central Anatolia. Between Nevshehr and Nigdeh it marks 'Malagob', the Greek-speaking town of Malakopi that is now Derinkuyu, with Urgub (Ürgüp), Injesu, Kaisariyeh (Kayseri) and Mount Argaeus nearby. Burnaby's own route ran further north, through Yozgat and Sivas; the map shows that Malakopi was a known place on Victorian maps, nothing about what lay beneath it."),
# ---------------- turtle-1776
dict(file="bushnell-turtle-barber-1875.jpg",chapter="turtle-1776",title="Bushnell's Turtle, as drawn by Lt. F. M. Barber, 1875",
 creator="Lt. Francis M. Barber, US Navy",date="Drawn 1875; reproduced 1916",why_public_domain=OLD,
 source_url=u(BSH,"50582-h/images/i_016.jpg"),original_holder="Farnham Bishop, The Story of the Submarine (New York: Century Co., 1916), p. 16, after Barber's 1875 lecture on submarine boats at the US Naval Torpedo Station, Newport",
 caption="Exterior, end-on section and cutaway of the Turtle, a reconstruction drawn ninety-nine years after the attack from Bushnell's 1787 letter to Jefferson and other written descriptions; no contemporary drawing survives. It became the standard picture of the vessel. Bishop, who reprinted it, pointed out that it puts a bearded man in nineteenth-century clothes at the cranks, and that Ezra Lee described the forward screw as two windmill-like oars rather than the gimlet-shaped screws shown here."),
dict(file="bushnell-turtle-cutaway-bishop-1916.jpg",chapter="turtle-1776",title="'The Submarine of 1776 (as described by its operator)'",
 creator="Unknown illustrator for Farnham Bishop",date="Published 1916",why_public_domain=P1929,
 source_url=u(BSH,"50582-h/images/i_013.jpg"),original_holder="Farnham Bishop, The Story of the Submarine (New York: Century Co., 1916), facing p. 14",
 caption="A 1916 imagining of the Turtle half-submerged near a British man-of-war, with the operator seated between the hand cranks, the powder magazine on the stern and the ballast at the keel. Bishop's caption says it follows the operator's own description, that is Ezra Lee's later account. It is an illustration made 140 years after the event, not a record of what Lee saw or of the vessel's true proportions."),
dict(file="bushnell-turtle-diagram-collins-1917.jpg",chapter="turtle-1776",title="Bushnell's submarine, labelled diagram (1917)",
 creator="Unknown illustrator for Francis A. Collins",date="Published 1917",why_public_domain=P1929,
 source_url=u(COL,"49873-h/images/i_009.jpg"),original_holder="Francis A. Collins, The Boys' Book of Submarines (New York: Frederick A. Stokes, 1917), fig. 4",
 caption="A boys'-book diagram naming the parts in plain words: the hatch, the air valve, the screw for going up and down, the screw for going forward, the rudder, the lead ballast and the 'bomb' with its attaching screw. Collins called it the first torpedo fired by a submarine. Like every image of the Turtle, it is a later reconstruction from written descriptions."),
# ---------------- mammoth-cave-1838
dict(file="mammoth-cave-entrance-hovey-1909.jpg",chapter="mammoth-cave-1838",title="The entrance to Mammoth Cave",
 creator="H. C. Ganter (photographer)",date="Photographed c. 1908; published 1909",why_public_domain=P1929,
 source_url=u(HOV,"49130-h/images/img006.jpg"),original_holder=HOVEY_HOLDER+", p. 20",
 caption="The mouth of the cave seen from inside, with the stairway down which visitors came and figures on the steps for scale. This is the entrance every party of the 1840s used, though the steps and railing are those of Hovey's day, some seventy years after Stephen Bishop began guiding here."),
dict(file="bottomless-pit-hovey-1909.jpg",chapter="mammoth-cave-1838",title="'Bottomless Pit'",
 creator="H. C. Ganter (photographer)",date="Photographed c. 1908; published 1909",why_public_domain=P1929,
 source_url=u(HOV,"49130-h/images/img008.jpg"),original_holder=HOVEY_HOLDER+", p. 26",
 caption="The shaft that for years marked the end of the known cave, photographed with the railed bridge that later spanned it. Hovey writes that Stephen Bishop crossed it in 1840 on a cedar sapling laid over the gulf; other accounts put the crossing in 1838, and the chapter notes the dates are disputed. The photograph shows the place as tourists saw it in the 1900s, not the crossing itself."),
dict(file="echo-river-hovey-1909.jpg",chapter="mammoth-cave-1838",title="On Echo River",
 creator="H. C. Ganter (photographer)",date="Photographed c. 1908; published 1909",why_public_domain=P1929,
 source_url=u(HOV,"49130-h/images/img010.jpg"),original_holder=HOVEY_HOLDER+", p. 32",
 caption="Visitors in flat-bottomed boats on Echo River, the largest of the underground streams, which Bishop was among the first to cross around 1840–41 and which opened the lower levels of the cave to tourists. The boats and visitors are of the early 1900s, and the guides of that time are not named in the picture."),
# ---------------- hunley-1864
dict(file="hunley-skerrett-1902-bishop-1916.jpg",chapter="hunley-1864",title="'C. S. S. Hundley', R. G. Skerrett's drawing of 1902",
 creator="R. G. Skerrett (signed and dated 1902), after Conrad Wise Chapman",date="Drawn 1902; this reproduction 1916",why_public_domain=OLD,
 source_url=u(BSH,"50582-h/images/i_038.jpg"),original_holder="Farnham Bishop, The Story of the Submarine (New York: Century Co., 1916), p. 38 (original drawing: US Naval History and Heritage Command, NH 999)",
 caption="The boat on a wharf at Charleston with a man standing beside her stern, redrawn for the Navy from Chapman's painting of December 1863; the spar for the charge is in the foreground. Bishop's 1916 caption uses the wartime misspelling 'Hundley' and his text wrongly says she towed her torpedo; she attacked Housatonic with a charge on a spar. The boat found in 1995 and raised in 2000 differs in details from these drawings."),
dict(file="charleston-harbor-defenses-1863-65-nps.jpg",chapter="hunley-1864",title="Confederate defenses of Charleston Harbor, 1863–1865",
 creator="National Park Service cartographer",date="Map dated October 1950; published 1952 (revised edition 1962)",why_public_domain=USGOV("National Park Service"),
 source_url=u(FS,"47217-h/images/p47.jpg"),original_holder="Frank Barnes, Fort Sumter National Monument, South Carolina, National Park Service Historical Handbook Series No. 12 (Washington: GPO, 1952, rev. 1962), p. 31 (printed sideways; turned upright here)",
 caption="A modern map of the harbor during the siege: Fort Sumter at the mouth, Fort Moultrie and Battery Beauregard on Sullivan's Island to the north, Morris Island with Battery Wagner and Cummings Point to the south, and the main ship channel between. Breach Inlet, from which the Hunley set out on 17 February 1864, is at the north-east tip of Sullivan's Island, at the top right edge and not labelled; Housatonic lay on blockade some miles offshore, beyond the map."),
dict(file="flag-of-sumter-chapman-1863.jpg",chapter="hunley-1864",title="'The Flag of Sumter, October 20, 1863'",
 creator="Conrad Wise Chapman",date="Painted 1863–64 (scene dated 20 October 1863); reproduced 1962",why_public_domain="Painted in 1863–64 by an artist who died in 1910; out of copyright everywhere. Reproduced in a US-government (National Park Service) handbook.",
 source_url=u(FS,"47217-h/images/p49.jpg"),original_holder="Museum of the Confederacy (now American Civil War Museum), Richmond; reproduced in Frank Barnes, Fort Sumter National Monument (NPS Historical Handbook No. 12, rev. 1962), p. 32",
 caption="The Confederate flag over the battered walls of Fort Sumter, with a sentry and the harbor behind, from the series of Charleston views Chapman painted from his sketches that autumn and winter. He made his sketches of the Hunley on 2 and 6 December 1863 in the same weeks. The small, low-contrast print here is from the 1962 handbook, not from the painting itself."),
# ---------------- challenger-1872
dict(file="beam-trawl-landing-ingersoll-1898.jpg",chapter="challenger-1872",title="Landing the beam-trawl on deck",
 creator="Unknown illustrator for Ernest Ingersoll",date="Published 1898",why_public_domain=P1929,
 source_url=u(ING,"56311-h/images/i_261.jpg"),original_holder="Ernest Ingersoll, The Book of the Ocean (New York: Century Co., 1898), p. 261",
 caption="Seamen hauling a beam-trawl over the rail, its net swollen with the catch, in an illustration indexed as 'deep-sea dredging apparatus'. Ingersoll's text names the Challenger and the US Fish Commission's Albatross as the ships that dredged the deep floor this way. It is not a picture of HMS Challenger or her crew; it shows the kind of gear and the kind of work that filled her decks at each station."),
# ---------------- lascaux-1940
dict(file="breuil-at-la-pasiega-osborn-1915.jpg",chapter="lascaux-1940",title="The Abbé Henri Breuil at the entrance to La Pasiega",
 creator="N. C. Nelson (photographer)",date="Photographed before 1915 (probably 1912–13); published 1915",why_public_domain=P1929,
 source_url=u(OSB,"43820-h/images/fig204.jpg"),original_holder=OSB_HOLDER+", fig. 204",
 caption="Breuil, seated with a staff, at the mouth of La Pasiega cave in Cantabria, Spain, a quarter of a century before he came to Lascaux on 21 September 1940. Osborn called him 'the present leader in the study of Upper Palæolithic art'. Two companions sit behind him; the book does not name them."),
dict(file="altamira-bison-after-breuil-osborn-1915.jpg",chapter="lascaux-1940",title="A bison on the ceiling of Altamira, after Breuil",
 creator="Henri Breuil (copy of a Palaeolithic painting)",date="Painting Upper Palaeolithic; Breuil's copy c. 1902–06; published 1915",why_public_domain=P1929,
 source_url=u(OSB,"43820-h/images/plate8.jpg"),original_holder=OSB_HOLDER+", plate VIII",
 caption="One of the polychrome bison from the Altamira ceiling in northern Spain, as copied by Breuil and printed in colour by Osborn. Altamira was the yardstick Breuil had in mind when, in 1940, he called it the capital of cave art and Lascaux its Versailles. This is a hand copy, not a photograph, and it smooths and reconstructs the original."),
dict(file="font-de-gaume-horse-after-breuil-osborn-1915.jpg",chapter="lascaux-1940",title="Galloping horse, Font-de-Gaume, after Breuil",
 creator="Henri Breuil (copy of a Palaeolithic painting)",date="Painting Upper Palaeolithic; copy c. 1901–10; published 1915",why_public_domain=P1929,
 source_url=u(OSB,"43820-h/images/fig211.jpg"),original_holder=OSB_HOLDER+", fig. 211",
 caption="A horse in black and white from Font-de-Gaume near Les Eyzies, some 25 km from Montignac, from one of Breuil's tracings of the Vézère caves known before 1940. It shows the method of tracing and copying that he began on Lascaux's walls in September 1940. It is not a Lascaux image."),
# ---------------- nautilus-1958
dict(file="uss-nautilus-new-york-harbor-aec.jpg",chapter="nautilus-1958",title="USS Nautilus in New York harbor",
 creator="US government photographer (unattributed)",date="Photograph undated (1955–1960s); published 1972",why_public_domain=USGOV("Atomic Energy Commission publication"),
 source_url=u(AEC,"49821-h/images/pmg022.jpg"),original_holder="Isaac Asimov, Worlds Within Worlds: The Story of Nuclear Energy, vol. 3 (Washington: US Atomic Energy Commission, 1972), p. 141",
 caption="The first nuclear-powered submarine running on the surface past the towers of lower Manhattan, with men on her sail. The Atomic Energy Commission booklet gives no date or photographer. Nautilus came to New York in August 1958 after the polar voyage, but nothing in the source ties this print to that visit."),
# ---------------- vostok-1961
dict(file="freedom-7-recovery-1961-nasa.jpg",chapter="vostok-1961",title="Freedom 7 and Alan Shepard lifted from the Atlantic",
 creator="NASA photographer",date="5 May 1961; published 1976",why_public_domain=NASA_PD,
 source_url=u(NASM,"57421-h/images/p31a.jpg"),original_holder=NASM_HOLDER+", fig. 82",
 caption="A Marine helicopter hovers over the Mercury capsule after the first American spaceflight, three weeks after Gagarin's; Shepard hangs in the horse-collar harness on his way up to the helicopter. His 15-minute flight was suborbital, a single arc, where Vostok had made a full orbit of the Earth."),
# ---------------- apollo13-1970
dict(file="lunar-module-ascent-stage-panel-nasa.jpg",chapter="apollo13-1970",title="Inside a lunar module ascent stage",
 creator="NASA photographer",date="Photograph undated (c. 1968–75); published 1976",why_public_domain=NASA_PD,
 source_url=u(NASM,"57421-h/images/p18a.jpg"),original_holder=NASM_HOLDER+", fig. 41",
 caption="The centre instrument panel of an Apollo lunar module's crew cabin, between the two small triangular windows: the cabin of the kind of craft, Aquarius, in which Lovell, Haise and Swigert lived for almost four days. The booklet does not say which lunar module was photographed; it is not Aquarius, which burned up on re-entry."),
dict(file="apollo-11-command-module-lunar-orbit-1969-nasa.jpg",chapter="apollo13-1970",title="An Apollo command and service module in lunar orbit",
 creator="NASA (photographed from the Apollo 11 lunar module)",date="July 1969; published 1976",why_public_domain=NASA_PD,
 source_url=u(NASM,"57421-h/images/p07e.jpg"),original_holder=NASM_HOLDER+", fig. 14",
 caption="Apollo 11's Columbia, with Michael Collins aboard, over the far side of the Moon, nine months before Apollo 13. The cylindrical service module behind the cone is the section whose oxygen tank failed on Odyssey; Apollo 13's crew photographed theirs only after casting it off, damaged, before re-entry."),
dict(file="apollo-lunar-module-on-moon-1971-nasa.jpg",chapter="apollo13-1970",title="An Apollo lunar module on the Moon",
 creator="NASA (Apollo 15 crew)",date="July–August 1971; published 1976",why_public_domain=NASA_PD,
 source_url=u(NASM,"57421-h/images/p18.jpg"),original_holder=NASM_HOLDER+", fig. 40",
 caption="Apollo 15's lunar module Falcon at Hadley, with James Irwin saluting the flag and the lunar rover at right: the craft as designed to be used, for two men for a few days on the surface. Apollo 13's Aquarius never landed; it served instead as a lifeboat for three men."),
]
for x in M: assert set(x)=={'file','chapter','title','creator','date','why_public_domain','source_url','original_holder','caption'}
import os
files=set(os.listdir(OUT))-{'manifest.json','reject.json'}
assert files=={x['file'] for x in M}, (files^{x['file'] for x in M})
json.dump(M,open(OUT+'manifest.json','w'),ensure_ascii=False,indent=1)
json.dump([],open(OUT+'reject.json','w'))
print(len(M),'entries')
