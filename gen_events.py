import re, json
src = open('events.html').read()
HEAD = src[:src.index('</header>') + len('</header>')]
HEAD = HEAD.replace('<script src="https://cdn.jsdelivr.net/npm/astronomy-engine@2.1.19/astronomy.browser.min.js" defer></script>\n<script src="panchang-core.js" defer></script>\n', '')
FOOT = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
TAIL0 = src[src.index('<script>\n{'):]
TAIL = TAIL0[:TAIL0.index('</script>') + 9]  # theme/menu/clock script only

TBA = 'Timings to be announced'
# start, end, time, title, category, deity, description, programme, sponsor
EV = [
 ["2026-12-19","2026-12-19","6:30 PM","Vaikuntha Ekadashi Special Abhishekam","Festival","Balaji","The gates of Vaikuntha open. Special Abhishekam and alankaram of Sri Venkateswara, Vaikunta Dwara Darshanam and Maha Prasadam.",["6:30 PM Special Abhishekam and Alankaram","Vaikunta Dwara Darshanam","Archana, bhajans and Vishnu Sahasranama","Maha Prasadam"],251],
 ["2027-01-01","2027-01-01","All day · 9:00 AM to 9:00 PM","Navodaya celebration","Festival","All deities","Begin 2027 in divine presence. With the blessings of Lord Ganapati, Lord Shiva and Lord Vishnu, we warmly invite you and your family to start the new year in their grace. On Friday, January 1, 2027, archanas will be performed all day for all the gods and goddesses of the temple. Everyone is welcome to come for archana and receive blessings for health, peace and prosperity in the new year. To book, WhatsApp your name and gotram to +1 (321) 310-5664.",["Archanas all day for all the gods and goddesses of the temple","Come any time with your family","Special Navodaya Archana: $51 per family, with sankalpam in your family's name and gotram"],51],
 ["2027-01-07","2027-01-07",TBA,"Tamil Hanuman Jayanti","Utsav","Hanuman","Hanuman's birth as observed in Tamil Nadu, on Moolam nakshatra in the month of Margazhi.",["Hanuman abhishekam","Vada mala and Hanuman Chalisa"],0],
 ["2027-01-13","2027-01-14","10:35 AM","Bhogi, Makar Sankranti and Pongal","Festival","Shiva","The sun enters Makara at 10:35 AM Atlanta time, beginning Uttarayan. Bhogi and Lohri are kept the evening before; Pongal is cooked in the auspicious window.",["Jan 13 Bhogi and Lohri","Jan 14 Sankranti punyakala 10:35 AM to 5:50 PM","Pongal pot muhurta 10:35 to 11:05 AM","Til-gud prasad and daan"],0],
 ["2027-01-22","2027-01-22",TBA,"Thai Poosam","Utsav","Kartikeya","The day Parvati gave Murugan his vel. Devotees carry kavadi and offer milk abhishekam.",["Murugan abhishekam","Kavadi offerings"],0],
 ["2027-02-06","2027-02-06",TBA,"Mauni Amavasya","Vrat","Shiva","The silent new moon of Magha, a day for holy dips, silence, tarpan for ancestors and daan.",["Amavasya tarpanam"],0],
 ["2027-02-11","2027-02-11",TBA,"Vasant Panchami","Festival","Dakshinamurti","Saraswati puja and the start of spring. Students bring books and pens for blessing, and children begin their first letters.",["Saraswati puja","Vidya puja before Sri Dakshinamurti"],0],
 ["2027-02-13","2027-02-13",TBA,"Ratha Saptami","Festival","Balaji","The birthday of Surya, when his chariot turns north. Devotees bathe with arka leaves and offer Surya puja.",["Surya namaskar and puja"],0],
 ["2027-03-06","2027-03-07","Night vigil","Maha Shivaratri","Festival","Shiva","The great night of Baba Vishwanath. Night-long vigil with four prahar puja, Rudrabhishek and devotee jal abhishek, as in Kashi. Pradosham falls on March 5.",["Four prahar puja through the night","Rudrabhishek; sponsors perform abhishek with sankalpam","Devotee jal abhishek"],251],
 ["2027-03-18","2027-03-18",TBA,"Rangbhari (Amalaki) Ekadashi","Festival","Shiva","Kashi's own festival: Baba Vishwanath brings Mata Gauri home, and Holi begins in the temple with gulal. Also Amalaki Ekadashi, when the amla tree is worshipped.",["Shringar of Baba and Gauri","Gulal utsav"],0],
 ["2027-03-21","2027-03-22",TBA,"Holika Dahan and Holi","Festival","Shiva","Holika Dahan on Phalguna Purnima, then colours on Monday. Rang Panchami follows on March 26.",["Mar 21 Holika Dahan","Mar 22 Holi, Vasantotsav"],0],
 ["2027-04-07","2027-04-15",TBA,"Ugadi, Gudi Padwa and Vasant Navratri","Festival","Lalita Devi","The Hindu new year for Telugu, Kannada and Marathi families, and nine nights of worship of the Divine Mother.",["Apr 7 Ugadi pachadi and panchanga shravanam","Daily Devi puja and kumkum archana","Apr 13 Chaitra Durgashtami"],0],
 ["2027-04-14","2027-04-14",TBA,"Sri Ram Navami","Festival","Hanuman","The birth of Shri Ram. Also Tamil New Year and Mesha Sankranti; Vishu follows on April 15.",["Ram janmotsav puja at noon","Sita Rama kalyanam"],0],
 ["2027-04-20","2027-04-20",TBA,"Hanuman Jayanti (Chaitra Purnima)","Utsav","Hanuman","Birth of Shri Hanuman as observed in North India, with Satyanarayana Vratam on the full moon.",["Hanuman abhishekam","Sundarkand path","Hanuman Chalisa"],251],
 ["2027-05-08","2027-05-08",TBA,"Akshaya Tritiya","Festival","Balaji","One of the most auspicious days of the year for daan and new beginnings, dear to Lakshmi. Also Parashuram and Basava Jayanti.",["Lakshmi Narayana puja","Daan and annadanam"],0],
 ["2027-05-18","2027-05-18",TBA,"Narasimha Jayanti","Utsav","Balaji","The appearance of Lord Narasimha to protect his devotee Prahlad.",["Narasimha abhishekam and archana"],0],
 ["2027-05-19","2027-05-19",TBA,"Buddha Purnima and Vaikasi Visakam","Utsav","Kartikeya","Vaishakha Purnima: Kurma and Annamacharya Jayanti, and Vaikasi Visakam, the birth star of Murugan.",["Satyanarayana Vratam","Murugan abhishekam"],0],
 ["2027-05-30","2027-05-30",TBA,"Hanumat Jayanti (Telugu)","Utsav","Hanuman","Hanuman Jayanti as observed in Andhra and Telangana, on Vaishakha Krishna Dashami.",["Hanuman abhishekam","Tamalapaku puja"],0],
 ["2027-06-14","2027-06-14",TBA,"Nirjala Ekadashi","Vrat","Balaji","The most austere Ekadashi, kept without water; it is said to give the merit of all 24 Ekadashis. Ganga Dussehra falls the day before.",["Vishnu Sahasranama parayanam"],0],
 ["2027-07-05","2027-07-05",TBA,"Rathayatra","Festival","Balaji","Lord Jagannath's chariot festival.",["Jagannath puja and bhajans"],0],
 ["2027-07-13","2027-07-13",TBA,"Devshayani Ekadashi","Vrat","Balaji","Vishnu begins his four-month sleep and Chaturmasa begins, a season for vows and spiritual discipline.",["Vishnu puja","Chaturmasa sankalpam"],0],
 ["2027-07-18","2027-07-18",TBA,"Guru Purnima","Utsav","Sai Baba","A day for honouring the guru: Sai Baba abhishekam and Dakshinamurti archana.",["Sai Baba abhishekam and aartis","Dakshinamurti archana","Guru vandana"],0],
 ["2027-07-19","2027-08-16",TBA,"Shravan Somvar","Vrat","Shiva","The Mondays of the holy month of Shravan: Jul 19, Jul 26, Aug 2, Aug 9 and Aug 16 (North Indian calendar), continuing on Aug 23 and Aug 30 for the amanta calendar. Devotees offer jal and bel patra to Baba.",["Shiva Abhishekam every Monday","Devotee jal abhishek"],51],
 ["2027-08-03","2027-08-31",TBA,"Mangala Gowri Vratam","Vrat","Lalita Devi","Tuesdays of Shravan (Aug 3, 10, 17, 24 and 31), when newly married women worship Gowri for a happy married life.",["Gowri puja and vrata katha"],0],
 ["2027-08-06","2027-08-06",TBA,"Naag Panchami","Utsav","Nagendra","Worship of Sri Nagendra and the naga devatas with milk and turmeric. Hariyali Teej is on August 4.",["Naga puja","Sarpa dosha nivarana puja"],0],
 ["2027-08-13","2027-08-13",TBA,"Varalakshmi Vratam","Festival","Lalita Devi","Vratam for prosperity and the well-being of the family, performed by women devotees on the Friday before Shravan Purnima.",["Varalakshmi puja","Thoram and tambulam"],0],
 ["2027-08-16","2027-08-17","Rakhi 5:02 to 5:42 PM","Raksha Bandhan, Upakarma and Gayatri Japam","Festival","Shiva","Shravan Purnima: raksha sutra, Hayagriva Jayanti and the Rig and Yajur Upakarma, followed by Gayatri Japam on August 17.",["Aug 16 Rakhi muhurta 5:02 to 5:42 PM","Aug 16 Satyanarayana Vratam","Aug 17 Gayatri Japam"],0],
 ["2027-08-24","2027-08-26",TBA,"Sri Krishna Janmashtami","Festival","Balaji","Midnight celebration of Shri Krishna's birth: Smarta on August 24, Vaishnava on August 25 and 26.",["Midnight janmotsav aarti","Jhula and bhajans"],0],
 ["2027-09-03","2027-09-14",TBA,"Ganesh Chaturthi utsav","Utsav","Ganesh","Ganapati sthapana on Bhadrapada Shukla Chaturthi, with worship each day until visarjan on Anant Chaturdashi. Rushi Panchami is on September 4.",["Sep 3 Ganapati sthapana","Daily aarti and modak naivedya","Sep 14 Anant Chaturdashi visarjan"],251],
 ["2027-09-15","2027-09-29",TBA,"Pitru Paksha (Mahalaya)","Vrat","Shiva","The fortnight for honouring ancestors with shraddha and tarpan, ending on Mahalaya Amavasya, September 29.",["Shraddha on the tithi of each ancestor","Sep 29 Mahalaya Amavasya tarpanam"],0],
 ["2027-09-29","2027-10-07",TBA,"Bathukamma","Regional","Lalita Devi","Telangana's floral festival of the goddess, from Engili Pula Bathukamma to Saddula Bathukamma.",["Sep 29 Engili Pula Bathukamma","Oct 7 Saddula Bathukamma"],0],
 ["2027-09-30","2027-10-08","Ghatasthapana 7:32 AM","Sharad Navratri","Festival","Lalita Devi","Nine nights of the Divine Mother, with Sri Lalita Devi in a different alankaram each evening, with Saraswati puja and Durga Ashtami.",["Sep 30 Ghatasthapana 7:32 to 11:29 AM","Oct 5 Saraswati avahan","Oct 7 Durga Ashtami, Sandhi puja 8:33 to 9:21 PM","Oct 8 Durga Navami"],251],
 ["2027-10-09","2027-10-09","Vijaya muhurta 3:20 PM","Vijayadashami (Dussehra)","Festival","Sai Baba","Victory of good over evil, and the Samadhi day of Shri Sai Baba.",["Vijaya muhurta 3:20 to 4:06 PM","Shami puja","Sai Baba special aarti"],0],
 ["2027-10-14","2027-10-14",TBA,"Sharad Purnima","Festival","Lalita Devi","Kojagiri Purnima, the brightest full moon of the year, sacred to Lakshmi.",["Satyanarayana Vratam","Kheer offered under the moonlight"],0],
 ["2027-10-26","2027-10-30",TBA,"Diwali","Festival","Ganesh","Five days of light: Dhanteras on Oct 26, Naraka Chaturdashi and Lakshmi Ganesh puja on Oct 28, Govardhan puja and Annakoot on Oct 29, Bhai Dooj on Oct 30.",["Oct 26 Dhanteras and Yama deepa daan","Oct 28 Abhyanga snana 6:53 to 7:54 AM","Oct 28 Deepawali Lakshmi puja","Oct 29 Annakoot","Oct 30 Bhai Dooj"],251],
 ["2027-11-01","2027-11-01",TBA,"Nagula Chavithi","Regional","Nagendra","Telugu festival of the naga devatas; milk is offered at the anthill. Also the first Karthika Somavaram.",["Naga puja","Karthika Somavaram abhishekam"],0],
 ["2027-11-03","2027-11-03",TBA,"Skanda Shashti","Utsav","Kartikeya","Victory of Sri Kartikeya over Surapadman.",["Murugan abhishekam","Skanda Sashti Kavacham"],0],
 ["2027-11-09","2027-11-10",TBA,"Dev Uthana Ekadashi and Tulsi Kalyanam","Festival","Balaji","Vishnu wakes from his four-month sleep and Chaturmasa ends; Tulsi Kalyanam follows the next day.",["Nov 9 Ekadashi puja","Nov 10 Tulsi Kalyanam"],0],
 ["2027-11-13","2027-11-13",TBA,"Karthika Deepotsavam and Dev Deepawali","Festival","Shiva","Kartik Purnima, when Kashi's ghats glow with lakhs of lamps. Light a diya for Baba.",["Deepdaan","Satyanarayana Vratam"],0],
 ["2027-11-01","2027-11-29",TBA,"Karthika Somavaram","Vrat","Shiva","The Mondays of Karthika (Nov 1, 8, 15, 22 and 29), especially sacred for Shiva abhishekam and lighting lamps.",["Shiva Abhishekam every Monday"],51],
 ["2027-11-20","2027-11-20",TBA,"Kalabhairav Jayanti","Utsav","Shiva","The appearance of Kaal Bhairav, the guardian kotwal of Kashi.",["Bhairav puja"],0],
 ["2027-12-03","2027-12-03",TBA,"Subramanya Shashti","Utsav","Kartikeya","Margashirsha Shukla Shashti, sacred to Subramanya and the naga devatas.",["Subramanya abhishekam"],0],
 ["2027-12-09","2027-12-09",TBA,"Vaikuntha (Mokshada) Ekadashi and Gita Jayanti","Festival","Balaji","Vaikunta Dwara Darshanam of Sri Venkateswara, and the day the Bhagavad Gita was spoken.",["Special Abhishekam and Alankaram","Vishnu Sahasranama and Gita parayanam"],251],
 ["2027-12-11","2027-12-12",TBA,"Karthigai Deepam and Dattatreya Jayanti","Utsav","Kartikeya","Annamalai Deepam, the lighting of lamps for Shiva as the column of light, and the birth of Sri Dattatreya on Margashirsha Purnima.",["Dec 11 Karthigai Deepam","Dec 12 Dattatreya Jayanti, Satyanarayana Vratam"],0],
 ["2027-12-16","2027-12-16",TBA,"Dhanurmasa begins","Festival","Balaji","The sacred month of Margazhi begins, with Tiruppavai recitation each morning until Bhogi.",["Tiruppavai"],0],
 ["2027-02-20","2027-02-20",TBA,"Lalita Jayanti","Utsav","Lalita Devi","The appearance day of Sri Lalita Tripura Sundari, kept on Magha Purnima.",["Lalita Sahasranama parayanam","Kumkum archana","Satyanarayana Vratam"],0],
 ["2027-07-03","2027-07-03",TBA,"Shanaishchari Amavasya","Vrat","Navagraha","A new moon on a Saturday, especially powerful for worship of Shani Deva.",["Shani Abhishekam with sesame oil","Navagraha puja","Amavasya tarpanam"],0],
 ["2027-10-03","2027-10-03",TBA,"Lalita Panchami","Utsav","Lalita Devi","The fifth day of Sharad Navratri, sacred to Sri Lalita Devi. Also Atla Bathukamma.",["Lalita Sahasranama parayanam","Sri Chakra kumkum archana"],0],
 ["2027-11-27","2027-11-27",TBA,"Shanaishchari Amavasya","Vrat","Navagraha","The second Saturday new moon of 2027, for Shani Abhishekam and Navagraha worship.",["Shani Abhishekam with sesame oil","Navagraha puja","Amavasya tarpanam"],0],
]

# full month-by-month observances from the temple's printed 2027 calendar
CAL = {
 1:[(1,"New Year's Day"),(2,"Saphala Ekadashi"),(5,"Masa Shivaratri"),(6,"Amavasya tarpanam"),(7,"Tamil Hanuman Jayanti"),(11,"Koodaravalli"),(13,"Bhogi, Lohri; Dhanurmasa ends"),(14,"Makar Sankranti, Pongal, Makaravilakku"),(15,"Shakambhari Navratri begins"),(17,"Putrada Ekadashi"),(21,"Shakambhari Purnima, Satyanarayana Vratam"),(22,"Thai Poosam"),(25,"Sankatahara Chaturthi"),(26,"Thyagaraja Aradhana"),(29,"Masa Kalashtami")],
 2:[(1,"Shattila Ekadashi"),(3,"Pradosham"),(4,"Masa Shivaratri"),(6,"Mauni Amavasya"),(7,"Magha Gupt Navratri"),(8,"Vasavi Devi Atmaarpana Day"),(10,"Varada Ganesh Chaturthi"),(11,"Vasant Panchami"),(13,"Ratha Saptami"),(14,"Bhishma Ashtami"),(15,"Madhava Navami"),(16,"Bhishma (Jaya) Ekadashi"),(19,"Nataraja Abhishekam"),(20,"Masi Magham, Satyanarayana Vratam"),(23,"Sankatahara Chaturthi"),(27,"Masa Kalashtami")],
 3:[(3,"Vijaya Ekadashi"),(5,"Pradosham"),(6,"Maha Shivaratri"),(14,"Raghavendra Vardhanti"),(15,"Holashtak begins"),(18,"Amalaki (Rangbhari) Ekadashi"),(19,"Pradosham"),(21,"Holika Dahan, Satyanarayana Vratam"),(22,"Holi, Lakshmi Jayanti"),(25,"Sankatahara Chaturthi"),(26,"Rang Panchami"),(29,"Sheetala Ashtami (Basoda)")],
 4:[(2,"Papamochani Ekadashi"),(4,"Masa Shivaratri"),(6,"Amavasya tarpanam"),(7,"Ugadi, Gudi Padwa, Vasant Navratri begins, Cheti Chand"),(9,"Gauri Tritiya, Gangaur puja"),(13,"Chaitra Durgashtami, Ashoka Ashtami"),(14,"Sri Ram Navami, Tamil New Year"),(15,"Vishu"),(16,"Kamada Ekadashi, Dolotsav"),(18,"Pradosham, Meenakshi Thirukalyanam"),(20,"Hanuman Jayanti, Satyanarayana Vratam"),(23,"Sankatahara Chaturthi"),(27,"Chittirai Onam")],
 5:[(2,"Varuthini Ekadashi, Vallabhacharya Jayanti"),(3,"Soma Pradosham"),(4,"Masa Shivaratri"),(5,"Amavasya tarpanam"),(8,"Akshaya Tritiya, Parashuram and Basava Jayanti"),(10,"Shankara Jayanti, Ramanujacharya"),(12,"Ganga Saptami"),(13,"Janaki Jayanti"),(15,"Vasavi Jayanti"),(16,"Mohini Ekadashi"),(17,"Soma Pradosham"),(18,"Narasimha Jayanti"),(19,"Buddha Purnima, Kurma Jayanti, Annamacharya Jayanti, Vaikasi Visakam"),(21,"Narada Jayanti"),(23,"Sankatahara Chaturthi"),(30,"Hanumat Jayanti (Telugu)"),(31,"Apara Ekadashi")],
 6:[(2,"Pradosham, Masa Shivaratri"),(4,"Amavasya tarpanam, Vat Savitri"),(13,"Ganga Dussehra"),(14,"Nirjala Ekadashi"),(18,"Vat Purnima, Satyanarayana Vratam"),(21,"International Yoga Day"),(22,"Sankatahara Chaturthi"),(30,"Yogini Ekadashi")],
 7:[(1,"Pradosham"),(2,"Masa Shivaratri"),(3,"Shanaischari Amavasya"),(4,"Ashadha Gupt Navratri"),(5,"Rathayatra"),(9,"Aani Thirumanjanam, Nataraja Abhishekam"),(11,"Sudarshana Jayanti"),(13,"Devshayani Ekadashi, Chaturmasa begins"),(15,"Pradosham, Jaya Parvati Vrat begins"),(17,"Satyanarayana Vratam"),(18,"Guru Purnima"),(19,"Shravan Somvar"),(21,"Sankatahara Chaturthi"),(26,"Shravan Somvar"),(28,"Aadi Krittikai"),(29,"Kamika Ekadashi"),(30,"Pradosham"),(31,"Masa Shivaratri")],
 8:[(1,"Hariyali Amavasya"),(2,"Shravan Somvar"),(3,"Mangala Gowri Vratam"),(4,"Hariyali Teej"),(6,"Naag Panchami"),(8,"Tulsidas Jayanti"),(9,"Shravan Somvar"),(10,"Mangala Gowri Vratam"),(12,"Pavitra Ekadashi"),(13,"Varalakshmi Vratam"),(14,"Shani Pradosham"),(16,"Raksha Bandhan, Upakarma, Hayagriva Jayanti, Shravan Somvar, Satyanarayana Vratam"),(17,"Gayatri Japam, Mangala Gowri Vratam"),(18,"Raghavendra Swami Aradhana"),(20,"Sankatahara Chaturthi, Kajari Teej"),(24,"Sri Krishna Janmashtami, Mangala Gowri Vratam"),(25,"Vaishnava Janmashtami"),(27,"Aja Ekadashi"),(29,"Pradosham, Masa Shivaratri"),(30,"Pithori Amavasya"),(31,"Mangala Gowri Vratam")],
 9:[(2,"Varaha Jayanti, Swarna Gowri Vratam"),(3,"Ganesh Chaturthi"),(4,"Rushi Panchami"),(5,"Balarama Jayanti"),(7,"Radha Ashtami, Mahalakshmi Vratam begins"),(11,"Parivartini Ekadashi, Vamana Jayanti"),(12,"Pradosham, Onam"),(14,"Anant Chaturdashi"),(15,"Purnima shraddha, Satyanarayana Vratam"),(16,"Pitru Paksha begins"),(19,"Sankatahara Chaturthi"),(22,"Mahalakshmi Vratam ends"),(25,"Indira Ekadashi"),(27,"Pradosham"),(28,"Masa Shivaratri"),(29,"Mahalaya Amavasya, Engili Pula Bathukamma"),(30,"Sharad Navratri begins, Ghatasthapana")],
 10:[(3,"Lalitha Panchami, Atla Bathukamma"),(5,"Saraswati avahan"),(7,"Durga Ashtami, Saraswati puja, Saddula Bathukamma"),(8,"Durga Navami"),(9,"Vijayadashami, Dussehra"),(10,"Papankusha Ekadashi"),(12,"Bhauma Pradosham"),(14,"Sharad Purnima, Satyanarayana Vratam"),(15,"Valmiki Jayanti"),(18,"Karwa Chauth, Sankatahara Chaturthi"),(22,"Ahoi Ashtami"),(25,"Rama Ekadashi"),(26,"Dhanteras, Pradosham"),(27,"Masa Shivaratri, Kali Chaudas, Hanuman Jayanti (Hindi belt)"),(28,"Naraka Chaturdashi, Deepawali Lakshmi puja"),(29,"Govardhan puja, Annakoot"),(30,"Bhai Dooj, Gujarati New Year")],
 11:[(1,"Nagula Chavithi, Karthika Somavaram"),(3,"Skanda Shashti, Labh Panchami"),(4,"Chhath"),(7,"Akshay Navami"),(8,"Karthika Somavaram"),(9,"Dev Uthana Ekadashi, Chaturmasa ends"),(10,"Tulsi Kalyanam"),(11,"Pradosham"),(13,"Karthika Deepotsavam, Dev Diwali, Satyanarayana Vratam"),(15,"Karthika Somavaram"),(16,"Sankatahara Chaturthi, Ayyappa Mandala Puja begins"),(20,"Kalabhairav Jayanti"),(22,"Karthika Somavaram"),(23,"Utpanna Ekadashi"),(25,"Pradosham, Masa Shivaratri"),(27,"Shanaishchari Amavasya"),(29,"Karthika Somavaram")],
 12:[(3,"Subramanya Shashti"),(9,"Mokshada (Vaikuntha) Ekadashi, Gita Jayanti"),(10,"Pradosham"),(11,"Annamalai Deepam"),(12,"Dattatreya Jayanti, Satyanarayana Vratam"),(13,"Karthigai Deepam (Vaishnava)"),(16,"Sankatahara Chaturthi, Dhanurmasa begins"),(23,"Saphala Ekadashi"),(25,"Masa Shivaratri"),(26,"Amavasya, Ayyappa Mandala Puja ends"),(27,"Somavati Amavasya, Tamil Hanuman Jayanti")],
}
VRAT = [
 ("Ekadashi", "Fast for Lord Vishnu", ["Jan 2","Jan 17","Feb 1","Feb 16","Mar 3","Mar 18","Apr 2","Apr 16","May 2","May 16","May 31","Jun 14","Jun 30","Jul 13","Jul 29","Aug 12","Aug 27","Sep 11","Sep 25","Oct 10","Oct 25","Nov 9","Nov 23","Dec 9","Dec 23"]),
 ("Pradosham", "Shiva puja at dusk", ["Jan 4","Jan 19","Feb 3","Feb 18","Mar 5","Mar 19","Apr 3","Apr 18","May 3","May 17","Jun 2","Jun 14","Jul 1","Jul 15","Jul 30","Aug 14","Aug 29","Sep 12","Sep 27","Oct 12","Oct 26","Nov 11","Nov 25","Dec 10","Dec 24"]),
 ("Masa Shivaratri", "Monthly night of Shiva", ["Jan 5","Feb 4","Mar 6 (Maha)","Apr 4","May 4","Jun 2","Jul 2","Jul 31","Aug 29","Sep 28","Oct 27","Nov 25","Dec 25"]),
 ("Sankatahara Chaturthi", "Ganesh fast until moonrise", ["Jan 25","Feb 23","Mar 25","Apr 23","May 23","Jun 22","Jul 21","Aug 20","Sep 19","Oct 18","Nov 16","Dec 16"]),
 ("Purnima: Satyanarayana Vratam", "Full moon katha and puja", ["Jan 21","Feb 20","Mar 21","Apr 20","May 19","Jun 18","Jul 17","Aug 16","Sep 15","Oct 14","Nov 13","Dec 12"]),
 ("Amavasya tarpanam", "New moon offerings to ancestors", ["Jan 6","Feb 5","Mar 7","Apr 6","May 5","Jun 4","Jul 3","Aug 1","Aug 30","Sep 29","Oct 28","Nov 27","Dec 26"]),
]
WEEK = [("Monday","7:00 PM · arrive 6:30","Somvar Shiva Abhishekam, then Pradosha Pradakshinam","Baba Vishwanath · <a href=\"index.html#somvar\">see poster</a>"),("Tuesday","7:00 PM","Hanuman Abhishekam and Hanuman Chalisa Parayanam","Hanuman"),("Wednesday","7:00 PM","Gakara Sahasranama Archana","Shri Ganesh"),("Thursday","7:00 PM","Shirdi Sai Abhishekam","Sai Baba"),("Friday","7:00 PM","Lalita Sahasranama Parayanam","Sri Lalita Devi"),("Saturday","10:30 AM","Ganapathi Abhishekam and Sri Balaji Abhishekam","Ganesh and Balaji"),("Saturday","7:00 PM","Navagraha Abhishekam","All nine grahas"),("Saturday","Call for time","Shani Abhishekam","Shani Deva")]

MN = ['January','February','March','April','May','June','July','August','September','October','November','December']
cal_html = ''
for m in range(1, 13):
    rows = ''.join(f'<li><time>{MN[m-1][:3]} {d}</time><span>{t}</span></li>' for d, t in CAL[m])
    cal_html += f'<details class="mon" id="m{m}"><summary><b>{MN[m-1]} 2027</b><span>{len(CAL[m])} observances</span></summary><ul class="ml">{rows}</ul></details>'
vrat_html = ''.join(f'<div class="vr"><h3>{n}</h3><p class="note" style="margin:0 0 8px">{s}</p><div class="dates">{"".join(f"<span>{x}</span>" for x in ds)}</div></div>' for n, s, ds in VRAT)
week_html = ''.join(f'<div><small>{d} · {t}</small><b>{p}</b><span>{g}</span></div>' for d, t, p, g in WEEK)

css = '''
<style>
.ph{padding:clamp(36px,5vw,72px) max(5vw,16px) clamp(20px,3vw,32px)}
.ph h1{font-size:clamp(34px,4.4vw,52px)}
.ctl{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:22px}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chips button{min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--soft);font:600 15px Mukta;cursor:pointer}
.chips button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
#q,#deity{min-height:42px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:16px Mukta;padding:0 16px}
#q{max-width:240px}
.jumpm{display:flex;gap:6px;flex-wrap:wrap;margin-top:16px}
.jumpm a{text-decoration:none;font-size:14px;font-weight:600;color:var(--soft);padding:6px 12px;border:1px solid var(--line);border-radius:999px}
.weekly{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:12px;overflow:hidden;margin-top:18px}
.weekly div{background:var(--card);padding:16px}
.weekly small{display:block;color:var(--gold);font-weight:700;font-size:14px}
.weekly b{display:block;font-weight:600;font-size:16px;line-height:1.35;margin:4px 0}
.weekly span{font-size:14px;color:var(--soft)}
.lay{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(28px,4vw,56px);align-items:start}
.ev{padding:26px 0;border-bottom:1px solid var(--line)}
.ev .dt{color:var(--soft);font-size:15px}
.ev h3{font-size:26px;margin:4px 0 8px}
.tags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px}
.tags span{font-size:13px;font-weight:600;padding:2px 10px;border-radius:999px;background:var(--goldbg);color:var(--gold)}
.ev ul{margin:10px 0 0;padding-inline-start:20px;color:var(--soft)}
.ev .acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.ev .acts a{min-height:42px}
.side{position:sticky;top:100px;display:grid;gap:18px}
.box{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px}
.box h3{font-size:19px}
.mini{list-style:none;margin:0;padding:0}
.mini li{display:flex;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);font-size:15px}
.mini li:last-child{border:0}
.mini time{flex:none;width:58px;color:var(--gold);font-weight:700}
.empty{padding:28px 0;color:var(--soft)}
.mon{border-bottom:1px solid var(--line)}
.mon summary{display:flex;justify-content:space-between;gap:12px;align-items:center;padding:16px 4px;cursor:pointer;min-height:44px}
.mon summary b{font:400 22px Marcellus,serif}.mon summary span{color:var(--soft);font-size:15px}
.ml{list-style:none;margin:0 0 16px;padding:0;columns:2;column-gap:36px}
.ml li{break-inside:avoid;display:flex;gap:12px;padding:7px 0;border-bottom:1px dashed var(--line);font-size:16px}
.ml time{flex:none;width:58px;color:var(--gold);font-weight:700}
.vgrid2{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:18px;margin-top:20px}
.vr{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px}
.vr h3{font-size:20px;margin-bottom:2px}
.dates{display:flex;flex-wrap:wrap;gap:6px}
.dates span{font-size:14px;padding:3px 9px;border-radius:6px;background:var(--alt);border:1px solid var(--line)}
@media(max-width:900px){.lay{grid-template-columns:1fr}.side{position:static}}
@media(max-width:600px){.ml{columns:1}}
</style>
<section class="ph" id="top">
 <div class="wrap">
  <span class="k">उत्सव एवं धार्मिक कार्यक्रम · Events</span>
  <h1>Events and religious calendar 2027</h1>
  <p class="lead">Festivals, deity utsavs and vrats at the temple, taken from the temple's 2027 calendar, with what each one means and how it is celebrated. All times are Atlanta time.</p>
  <div class="jumpm"><a href="#weekly">Weekly poojas</a><a href="#festivals">Festivals</a><a href="#calendar">Month by month</a><a href="#vrats">Monthly vrats</a></div>
 </div>
</section>
<section class="band alt" id="weekly">
 <div class="wrap">
  <h2>Weekly poojas</h2>
  <div class="weekly">''' + week_html + '''</div>
  <p class="note" style="margin-top:12px">Times may change on festival days. Call the temple for same-day updates: (470) 297-8118 or (321) 310-5664.</p>
 </div>
</section>
<section class="band" id="festivals">
 <div class="wrap">
  <h2>Festivals and utsavs</h2>
  <div class="ctl">
   <div class="chips" id="cats" role="group" aria-label="Category">
    <button data-c="All" aria-pressed="true">All</button><button data-c="Festival" aria-pressed="false">Festivals</button><button data-c="Utsav" aria-pressed="false">Deity utsavs</button><button data-c="Vrat" aria-pressed="false">Vrats</button><button data-c="Regional" aria-pressed="false">Regional</button>
   </div>
   <div class="chips" id="when" role="group" aria-label="Upcoming or past"><button data-w="up" aria-pressed="true">Upcoming</button><button data-w="past" aria-pressed="false">Past</button></div>
   <select id="deity" aria-label="Deity"><option value="">All deities</option><option>Shiva</option><option>Balaji</option><option>Ganesh</option><option>Hanuman</option><option>Lalita Devi</option><option>Kartikeya</option><option>Sai Baba</option><option>Nagendra</option><option>Dakshinamurti</option><option>Navagraha</option></select>
   <input id="q" type="search" placeholder="Search festivals" aria-label="Search festivals">
  </div>
 </div>
 <div class="wrap lay" style="margin-top:10px">
  <div><div id="elist" aria-live="polite"></div></div>
  <aside class="side">
   <div class="box"><h3>Coming up</h3><ul class="mini" id="soon"></ul></div>
   <div class="box"><h3>Sponsor a seva</h3><p class="note" style="font-size:15px">Weekly abhishekam $51 (bring your own flowers and fruits); festival Maha Abhishekam $251.</p><a class="btn g" href="index.html#give">Sponsor</a></div>
   <div class="box"><h3>Daily panchang</h3><p class="note" style="font-size:15px">Tithi, nakshatra and Rahu kaal for today.</p><a class="btn o" href="devotional.html">Open panchang</a></div>
  </aside>
 </div>
</section>
<section class="band alt" id="calendar">
 <div class="wrap">
  <h2>2027 month by month</h2>
  <p class="lead">Every observance on the temple's 2027 calendar. Open a month to see its dates.</p>
  <div style="margin-top:16px">''' + cal_html + '''</div>
 </div>
</section>
<section class="band" id="vrats">
 <div class="wrap">
  <h2>Monthly vrats in 2027</h2>
  <div class="vgrid2">''' + vrat_html + '''</div>
  <p class="note" style="margin-top:16px">Dates from the temple's 2027 calendar for Atlanta. Where the Smarta and Vaishnava dates differ, the first date is shown.</p>
 </div>
</section>
'''
js = '''
<script>
{
const $=s=>document.querySelector(s);
const esc=t=>String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const EV=''' + json.dumps(EV) + ''';
const TZ='America/New_York';
const tp=new Intl.DateTimeFormat('en-US',{timeZone:TZ,year:'numeric',month:'numeric',day:'numeric'}).formatToParts(new Date());const g=t=>+tp.find(x=>x.type===t).value;
const today=new Date(g('year'),g('month')-1,g('day'));
const P=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)};
const long=d=>d.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric',year:'numeric'});
const ymd=d=>`${d.getFullYear()}${String(d.getMonth()+1).padStart(2,'0')}${String(d.getDate()).padStart(2,'0')}`;
const gcal=e=>{const a=P(e[0]),b=P(e[1]);b.setDate(b.getDate()+1);return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(e[3]+' · Shri Kashi Vishwanath Ganesh Temple')+'&dates='+ymd(a)+'/'+ymd(b)+'&details='+encodeURIComponent(e[6])+'&location='+encodeURIComponent('5725 State Bridge Rd, Suite 101, Johns Creek, GA 30022')};
const DP={'Shiva':'deity-shiva.html','Balaji':'deity-balaji.html','Ganesh':'deity-ganesh.html','Hanuman':'deity-hanuman.html','Lalita Devi':'deity-lalita.html','Kartikeya':'deity-kartikeya.html','Sai Baba':'deity-sai.html','Nagendra':'deity-nagendra.html','Navagraha':'deity-navagraha.html','All deities':'deities.html','Dakshinamurti':'deity-dakshinamurti.html'};
let cat='All',when='up';
const draw=()=>{const q=$('#q').value.trim().toLowerCase(),dv=$('#deity').value;
 let L=EV.filter(e=>(cat==='All'||e[4]===cat)&&(!dv||e[5]===dv)&&(when==='up'?P(e[1])>=today:P(e[1])<today)&&(!q||(e[3]+' '+e[5]+' '+e[6]+' '+e[7].join(' ')).toLowerCase().includes(q)));
 L.sort((a,b)=>P(a[0])-P(b[0]));if(when==='past')L.reverse();
 $('#elist').innerHTML=L.length?L.map(e=>{const a=P(e[0]),b=P(e[1]);return `<article class="ev"><div class="dt">${long(a)}${e[0]!==e[1]?' to '+long(b):''} · ${esc(e[2])}</div><h3>${esc(e[3])}</h3><div class="tags"><span>${esc(e[4])}</span><a href="${DP[e[5]]}" style="text-decoration:none"><span>${esc(e[5])}</span></a></div><p style="margin:0">${esc(e[6])}</p><ul>${e[7].map(x=>`<li>${esc(x)}</li>`).join('')}</ul><div class="acts">${e[8]?`<a class="btn g" href="index.html#give">${e[3]==='Navodaya Celebration'?'Navodaya Archana':'Sponsor'} $${e[8]}</a>`:''}<a class="btn o" href="${gcal(e)}">Add to calendar</a></div></article>`}).join(''):`<p class="empty">No events match. Try another filter or clear the search.</p>`};
$('#cats').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;cat=b.dataset.c;[...$('#cats').children].forEach(x=>x.setAttribute('aria-pressed',x===b));draw()});
$('#when').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;when=b.dataset.w;[...$('#when').children].forEach(x=>x.setAttribute('aria-pressed',x===b));draw()});
$('#q').addEventListener('input',draw);$('#deity').addEventListener('change',draw);
draw();
const M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
$('#soon').innerHTML=EV.filter(e=>P(e[1])>=today).sort((a,b)=>P(a[0])-P(b[0])).slice(0,7).map(e=>`<li><time>${M[P(e[0]).getMonth()]} ${P(e[0]).getDate()}</time><span>${esc(e[3])}</span></li>`).join('');
const cm=document.getElementById('m'+(today.getFullYear()===2027?today.getMonth()+1:1));if(cm)cm.open=true;
addEventListener('claude:export',ev=>ev.detail.setRows('#elist',EV.map(e=>({Event:e[3],Starts:e[0],Ends:e[1],Time:e[2],Category:e[4],Deity:e[5],Details:e[6],Programme:e[7].join('; ')}))));
}
</script>
'''
head = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="The 2027 events and religious calendar of a Banaras-style Hindu temple in Atlanta: weekly poojas, festivals and deity utsavs with meanings and programmes, a month-by-month list of every observance, and monthly vrat dates. Filter by category or deity and add events to a calendar, like a mandir panchang calendar.">', HEAD)
out = head + css + FOOT + TAIL + js + '\n</body>\n</html>'
open('events.html', 'w').write(out)
print(len(EV), 'events', sum(len(v) for v in CAL.values()), 'observances')
