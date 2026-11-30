import sys
p=sys.argv[1]; s=open(p).read()
R=[
(" He said decades later that a people's dream died there.",""),
(" They searched for survivors among the dead; Eastman later wrote of this as the severest ordeal of his life.",""),
("Both wrote about the winter of 1890–91 for the rest of their lives.","Both later wrote about the winter of 1890–91."),
("Eastman married Elaine Goodale, the teacher and government school supervisor who had worked","Eastman married the teacher Elaine Goodale, who had worked"),
("Writing in the 1890s, Mooney weighed several eclipses and concluded","Writing in the 1890s, Mooney concluded"),
(" and travelled by way of the Shoshoni and other agencies, where he heard more news of a holy man in the west. He began the journey without knowing what he would find."," to find the holy man of whom news was spreading."),
("Porcupine said that at the Walker Lake agency he was told Christ would come in two days, and found lodges of Shoshoni (Snakes) and Bannocks gathered there. When","Porcupine said that at the Walker Lake agency he was told Christ would come in two days. When"),
("It describes the gathering of tribes, the dance, and the holy man's message of peace and coming renewal, about six months after the journey.","It describes his journey, the gathering at Walker Lake and the holy man's teaching, about six months after the events."),
("Royer replaced the previous agent in October 1890, as the dance was spreading. He came to the post with no experience of the Lakota, a point McGillycuddy, the agent of the 1880s, made in a letter of January 1891.","Royer took charge of Pine Ridge in October 1890, as the dance was spreading. McGillycuddy, agent there in the 1880s, noted in a letter of January 1891 that a new agent had taken over 'in October last'."),
("US Indian agent at Pine Ridge from October 1890, a political appointee newly arrived","US Indian agent at Pine Ridge from October 1890, newly arrived"),
(" Mooney notes that their coming set off a flight of many dancers toward the Badlands.",""),
("The message, alongside others from the agencies, led to the order sending troops onto the Lakota reservations.","The first troops reached Pine Ridge four days later."),
("Mooney began his Ghost Dance fieldwork among the Arapaho and Cheyenne in the winter of 1890–91, collecting songs and talking with dancers while the crisis in the north was at its height.","Mooney began his Ghost Dance fieldwork among the Arapaho and Cheyenne in the winter of 1890–91, collecting songs and information while the crisis in the north was at its height."),
(" American Horse spoke of women and children killed as they fled, even near the flag of truce, and of hunger and broken promises as the background to the trouble."," American Horse spoke of women and children killed as they fled, one woman with an infant as she almost reached the flag of truce."),
("Women and children were killed while fleeing; hunger and broken promises lay behind the trouble","Women and children were killed while fleeing, even near the flag of truce"),
(" and he spoke of hunger and broken promises as the background",""),
("Oglala Lakota chief at Pine Ridge, who had not joined the dance; delegate to Washington in February 1891","Oglala Lakota chief at Pine Ridge; delegate to Washington in February 1891"),
("American Horse was one of the Oglala leaders who stayed near the agency during the crisis.","American Horse was a leading Oglala chief at Pine Ridge."),
("His October 1890 speech survives only as reported in army papers and Mooney (1896, p. 849). A narrative attributed to him (said to have been taken down by George Crager in 1891) exists but is not used here because its text could not be checked. Biographical","His October 1890 speech survives only as reported in army papers and Mooney (1896, p. 849). Biographical"),
('"life":"c. 1847–1910",','"life":"c. 1847 – 1910 (approx.)",'),
("Among the Lakota, hungry, recently stripped of half their reservation and watched","Among the Lakota, hungry, recently stripped of much of their land and watched"),
("had crossed the West by rail and on foot to hear him","had crossed the West to hear him"),
("lay ill with fever. He later said","had been gravely ill with fever. He later said"),
]
for a,b in R:
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
# drop the mclaughlin-miles tie
i=s.index(' {"a":"mclaughlin","b":"miles"'); j=s.index('\n',i); s=s[:i]+s[j+1:]
open(p,'w').write(s)
