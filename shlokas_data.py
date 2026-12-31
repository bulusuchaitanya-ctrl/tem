"""Shloka lists from shlokam.org, as provided by the temple (titles and links only).
Each line is 'Title' or 'Title|slug' when the slug differs from the title."""
import re

RAW = {
'shiva': ('Shiva', 'deity-shiva.html', 'Baba Vishwanath', '''Aksharamalika Shiva Stotram
Aksharamanamalai
Ananda Lahari
Anayasena Maranam
Ardha Narishvara Stotram
Arunachala Akshara Mani Mala Stotram
Arunachala Ashtakam
Arunachala Mahatmyam
Arunachala Navamanimalai
Arunachala Padikam
Arunachala Pancharatnam
Ayushya Suktam
Batuk Bhairava Kavacham
Bhoothanath Ashtakam
Bilvashtakam
Bilvashtakam 14 Verses
Chandrashekhara Ashtakam
Daridrya Dahana Shiva Stotram
Dwadasa Jyotirlinga Stotram
Kalabhairava Ashtakam
Karacharana Kritham
Karpura Gauram
Kashi Panchakam
Kasi Viswanathashtakam
Lingashtakam
Maha Mrityunjaya Stotram
Manyu Suktam
Margabandhu Stotram
Mruthyunjayaya Rudraya
Namaste Astu Bhagavan|namasthe-asthu-bhagavan
Nandi Gayatri Mantra
Nataraja Stotram
Om Jai Shiv Omkara Aarti
Om Namah Shivaya
Om Tryambakam Yajamahe|tryambakam-yajamahe
Parvati Vallabha Ashtakam
Pashupati Ashtakam
Pradosha Stotrashtakam
RudraAshtakam|rudraashtakam
Rudram Chamakam
Rudram Chamakam (Line by Line)|rudram-chamakam-line-by-line
Rudram Laghunyasam
Rudram Namakam
Rudram Namakam (Line by Line)|rudram-namakam-line-by-line
Sata Rudreeyam
Shambu Devam Sakalajagatam
Shambu Stuti
Sharabhesha Ashtakam
Shiva Aparadha Kshamapana Stotram
Shiva Ashtakam
Shiva Ashtottara Sata Nama Stotram
Shiva Ashtottara Sata Namavali
Shiva Bhujanga Prayata Stotram
Shiva Keshadi Padanta Varnana Stotram
Shiva Mahimna Stotram
Shiva Manasa Puja
Shiva Mangalashtakam
Shiva Padadi Keshanta Varnana Stotram
Shiva Panchakshara Stotram
Shiva Pratah Smaranam
Shiva Sahasranama Stotram
Shiva Sahasranamavali
Shiva Shadakshara Stotram
Shiva Shadakshari Stotram
Shiva Tandava Stotram
Shiva Upasana Mantra
Shivananda Lahari
Shivashtakam
Sri Arunachala Ashtakam
Sri Mallikarjuna Mangalasasanam
Sri Samba Sadashiva Aksharamala Stotram
Sri Shiva Aarati
Sri Srisaila Mallikarjuna Suprabhatam
Sri Swarna Akarshana Bhairava Ashtottara Sata Namavali
Sri Swarna Akarshana Bhairava Stotram
Tatpurushaya Vidmahe Rudra Gayatri Mantra
Uma Maheswara Stotram
Vagarthaviva Sampruktau
Vaidyanatha Ashtakam
Vande Shambu Umapatim
Vedasara Shiva Stava
Vyoma Vyapi Mantra''', ['Lingashtakam','Shiva Panchakshara Stotram','Kasi Viswanathashtakam','Kashi Panchakam','Bilvashtakam','Om Tryambakam Yajamahe','RudraAshtakam','Shiva Tandava Stotram','Dwadasa Jyotirlinga Stotram','Rudram Namakam','Shiva Manasa Puja','Kalabhairava Ashtakam']),
'ganesh': ('Ganesha', 'deity-ganesh.html', 'Shri Ganesh', '''Agajanana Padmakam
Daridrya Dahana Ganapati Stotram
Gajananam Bhuthaganadhi
Gananamtva Ganapatim
Ganapati Atharvashirsha|ganapathi-atharvashirsha
Ganapati Prarthana Ghanapatham
Ganapati Stotram
Ganesha Ashtakam
Ganesha Ashtottara Sata Namavali
Ganesha Bhujanga Stotram
Ganesha Gayatri Mantra
Ganesha Kavacham
Ganesha Mahimna Stotram
Ganesha Manasa Puja
Ganesha Mangalashtakam
Ganesha Pancharathnam
Ganesha Sahasranamavali
Ganesha Stavah
Gayatri Mantram Ghanapatham
Hari Sri Ganapataye Namah
Mahaganapatim Manasa Smarami
Mooshika Vahana
Runa Vimochana Ganapati Stotram
Sankata Nasana Ganesha Stotram|sankata-nashana-ganesha-stotram
Shuklambaradharam
Sri Ganesha Suktam
Sri Maha Ganapati Moola Mantra
Vakratunda Mahakaya|vakrathunda-mahakaya
Vatapi Ganapatim Bhajeham
Vinayaka Ashtottara Sata Namavali''', ['Vakratunda Mahakaya','Shuklambaradharam','Ganapati Atharvashirsha','Ganesha Pancharathnam','Sankata Nasana Ganesha Stotram','Gananamtva Ganapatim','Mooshika Vahana','Ganesha Ashtottara Sata Namavali']),
'balaji': ('Venkateswara', 'deity-balaji.html', 'Sri Venkateswara (Balaji)', '''Govinda Naamaavali
Kalyana Adbhuta Gatraya
Kausalya Supraja
Sri Srinivasa Gadyam
Sri Srinivasa Vidya Mantra
Sri Venkatesha Mangalasasanam
Sri Venkateswara Ashtottara Sata Nama Stotram
Sri Venkateswara Mangalashtakam
Sri Venkateswara Prapatti
Sri Venkateswara Stotram
Sri Venkateswara Vajra Kavacha Stotram
Sriyah Kanthaya Kalyana Nidhaye
Utthishto Utthishta Govinda
Venkatesa Suprabhatam
Venkateswara Ashtottara Sata Namavali''', ['Venkatesa Suprabhatam','Kausalya Supraja','Sri Venkateswara Stotram','Sri Venkateswara Prapatti','Sri Venkatesha Mangalasasanam','Govinda Naamaavali','Sriyah Kanthaya Kalyana Nidhaye','Sri Venkateswara Vajra Kavacha Stotram']),
'vishnu': ('Vishnu', 'deity-balaji.html', 'Sri Venkateswara (Balaji)', '''Akasat Patitam Toyam
Apavitra Pavitro
Bali Vibhishano Bhishma
Bhaja Govindam All Verses
Bhaja Govindam MS
Dashavatara Stotram
Dhanvantari Mantra|dhanvanthari-mantra
Govinda Naamaavali
Harim Haram Harishchandram
Kalyana Adbhuta Gatraya
Kausalya Supraja
Kayena Vacha
Lakshmi Narasimha Karavalambam
Mangalam Bhagavan Vishnu
Mantra Pushpam
Megha Syamam
Namah Kamala Netraya
Namami Narayana Pada
Narayana Kavacham
Narayana Suktam
Narayana Upanishad
Narayanam Hrishikesam
Narayaneti Vagvalvi
Panchayudha Stotram
Prahlada Narada
Punya Shloko Nalo raja|punya-shloko-nalo-raja
Ranganatha Ashtakam
Roga Nivarana (Achyutananta Govinda)|roga-nivarana-achyutananta
Sashanka Chakram Sakirita
Shanthakaram Bhujagashayanam
Sri Hari Stotram (Jagajjalapalam)|sri-hari-stotram-jagajjalapalam
Sri Narayana Hrudaya Stotram
Sri Srinivasa Gadyam
Sri Srinivasa Vidya Mantra
Sri Venkatesha Mangalasasanam
Sri Venkateswara Ashtottara Sata Nama Stotram
Sri Venkateswara Mangalashtakam
Sri Venkateswara Prapatti
Sri Venkateswara Stotram
Sri Venkateswara Vajra Kavacha Stotram
Sriyah Kanthaya Kalyana Nidhaye
Sudarshana Ashtakam
Swayam Vyakta Sthalam
Utthishto Utthishta Govinda
Venkatesa Suprabhatam
Venkateswara Ashtottara Sata Namavali
Vishnu Namashtakam
Vishnu Sahasranamam
Vishnu Shatanama Stotram
Vishnu Shatpadi Stotram
Vishnu Shodasha Nama Stotram
Vishnu Suktam''', ['Vishnu Sahasranamam','Shanthakaram Bhujagashayanam','Narayana Suktam','Vishnu Suktam','Dashavatara Stotram','Lakshmi Narasimha Karavalambam']),
'krishna': ('Krishna', 'deity-balaji.html', 'Sri Venkateswara (Balaji)', '''Achyutashtakam
Adau Devaki Devi
Bala Mukundashtakam
Bala Raksha Stotram
Damodara Ashtakam
Gita Aarti
Gita Dhyanam
Gita Mahatmyam
Govardhan Puja Mantra
Govinda Damodara Stotram
Govindashtakam
Govindeti Sada Snanam
Hare Murare Madhu Kaita
Hare Rama Hare Krishna
Jagannath Ashtakam
Kararavindena Padaravindam
Kasturi Tilakam Lalaata
Krishnashtakam
Krishnaya Vasudevaya Devaki
Krishnaya Vasudevaya Haraye Paramatmane|krishnaya-vasudevaya-haraye
Madhurashtakam
Mukam Karoti Vachalam
Mukunda Mala Stotram
Namo Brahmanya Devaya
Nandakumar Ashtakam
Om Namo Bhagavate Vasudevaya
Pandurang Ashtakam
Santana Gopala Mantra
Santana Gopala Stotram
Sri Krishna Ashtottara Sata Namavali
Sri Krishna Kavacham
Tiruppavai
Tvameva Matha Cha
Vasudevasutam Devam
Venu Gopala Ashtakam''', ['Madhurashtakam','Achyutashtakam','Tiruppavai','Gita Dhyanam']),
'hanuman': ('Hanuman', 'deity-hanuman.html', 'Shri Hanuman', '''Anjana Nandanam Viram
Anjaneya Bhujanga Prayata Stotram
Anjaneya Dandakam
Anjaneya Dvadasha Nama Stotram
Anjaneya Mati Patalananam
Anjani Garbha Sambhuta
Apaduddharaka Hanuman Stotram
Atulita Bala Dhamam
Buddhirbalam Yashodhairyam
Ekadasha Mukhi Hanuman Kavacham
Hanuman Ashtakam
Hanuman Ashtottara Sata Naama Stotram
Hanuman Ashtottara Sata Namavali
Hanuman Bajrang Baan
Hanuman Chalisa
Hanuman Kavacham
Hanuman Mala Mantram
Hanuman Mangalashtakam
Hanuman Pancharatnam
Hanuman Suprabhatam
Karya Siddhi Hanuman Mantra
Manojavam Maruthathulyavegam
Panchamukha Hanumath Kavacham
Pavamana Suktam
Ramaskandham Hanumantham
Ramayana Jaya Mantram
Sankata Mochana Hanuman Ashtakam
Sri Anjaneya Navaratna Mala Stotram
Udadhih Kramanahscaiva
Yatra Yatra Raghunatha''', ['Hanuman Chalisa','Sankata Mochana Hanuman Ashtakam','Manojavam Maruthathulyavegam','Buddhirbalam Yashodhairyam','Hanuman Bajrang Baan','Anjaneya Dandakam','Atulita Bala Dhamam','Panchamukha Hanumath Kavacham']),
'lalita': ('Lalitha', 'deity-lalita.html', 'Sri Lalita Devi', '''Lalitha Panchakam
Lalitha Sahasranamam
Sri Lalitha Ashtottara Sata Namavali
Sri Lalitha Hrudayam
Sri Lalitha Trishati Stotram''', ['Lalitha Sahasranamam','Sri Lalitha Trishati Stotram','Lalitha Panchakam','Sri Lalitha Ashtottara Sata Namavali','Sri Lalitha Hrudayam']),
'durga': ('Durga and Devi', 'deity-lalita.html', 'Sri Lalita Devi', '''Aadya Kalika Ashtottara Sata Namavali
Argala Stotram
Devi Aparadha Kshamapana Stotram
Devi Kavacham
Durga Chalisa
Durga Devi Kavacham
Durga Dwatrimsha Nama Mala
Durga Pancharatnam
Durga Suktam
Jai Ambe Gauri Aarti
Kalika Ashtakam
Katyayani Mantra
Keelaka Stotram
Maa Brahmacharini Mantra
Maa Chandraghanta Mantra
Maa Kalaratri Mantra
Maa Katyayani Mantra
Maa Kushmanda Mantra
Maa Mahagauri Mantra
Maa Shailaputri Mantra
Maa Siddhidatri Mantra
Maa Skandamata Mantra
Mahishasura Mardini Stotram (Ayigiri Nandini)|ayigiri-nandini
Navadurga Stotram
Navarna Mantra
Patni Prapti Mantra
Sarva Mangala Mangalye
Shakradaya Stuti
Shami Shamayate Papam|shami
Shastra Puja Mantra
Shulena Pahi No Devi
Siddha Kunjika Stotram
Sri Aadya Kali Stotram
Sri Bhadrakali Ashtottara Sata Namavali
Sri Bhadrakali Ashtottara Satanama Stotram
Sri Dakshina Kali Kadgamala Stotram
Sri Durga Ashtottara Sata Nama Stotram
Sri Durga Ashtottara Sata Namavali
Sri Durga Chandrakala Stuti
Sri Durga Sapta Shloki
Sri Kali Chalisa
Sri Maha Kali Stotram
Tantrokta Ratri Suktam''', ['Mahishasura Mardini Stotram (Ayigiri Nandini)','Sarva Mangala Mangalye','Sri Durga Sapta Shloki','Devi Aparadha Kshamapana Stotram']),
'kartikeya': ('Muruga', 'deity-kartikeya.html', 'Sri Kartikeya (Murugan)', '''Kanda Sashti Kavacham
Kartikeya Pragna Vivardhana Stotram
Kartikeya Pragya Vivardhana Stotram
Sri Kartikeya Karavalamba Stotram
Sri Kumara Kavacham
Sri Shanmukha Dandakam
Sri Shanmukha Pancharatna Stuti
Sri Shanmukha Shatkam
Sri Subrahmanya Hrudaya Stotram
Sri Subrahmanya Kavacha Stotram
Sri Subrahmanya Sahasra Nama Stotram
Sri Subrahmanya Sahasra Namavali
Sri Subrahmanya Trishati Stotram
Sri Swaminatha Panchakam
Subrahmanya Aparadha Kshamapana Stotram
Subrahmanya Ashtakam Karavalamba Stotram
Subrahmanya Ashtottara Sata Nama Stotram
Subrahmanya Ashtottara Sata Namavali
Subrahmanya Pancha Ratna Stotram
Subramanya Bhujangam''', ['Kanda Sashti Kavacham','Subramanya Bhujangam','Subrahmanya Ashtakam Karavalamba Stotram','Sri Shanmukha Shatkam','Sri Swaminatha Panchakam','Subrahmanya Ashtottara Sata Namavali']),
'navagraha': ('Navagraha', 'deity-navagraha.html', 'Navagraha', '''Angaraka Ashtottara Sata Nama Stotram
Brahma Murari Tripuranatakari
Bruhaspati Ashtottara Sata Nama Stotram
Budha Ashtottara Sata Nama Stotram
Budha Graha Pancharatna Stotram
Budha Kavacham
Chandra Ashtottara Sata Nama Stotram
Chandra Graha Pancharatna Stotram
Chandra Kavacham
Guru Graha Pancharatna Stotram
Ketu Ashtottara Sata Nama Stotram
Ketu Graha Pancharatna Stotram
Ketu Kavacham
Kuja Graha Pancharatna Stotram
Nava Graha Kavacham
Nava Graha Peedahara Stotram
Nava Graha Stotram
Navagraha Mangalashtakam
Navagraha Suktam
Pippalada Krutha Sri Shani Stotram
Rahu Ashtottara Sata Nama Stotram
Rahu Graha Pancharatna Stotram
Rahu Kavacham
Ravi Graha Pancharatna Stotram
Runa Vimochana Angaraka Stotram
Sani Ashtottara Sata Nama Stotram
Sani Graha Pancharatna Stotram
Saptarnava Sapta Kulachalasca
Shani Aarati
Shani Chalisa
Shani Stotram Dasaratha Krutam
Shani Vajrapanjara Kavacham
Shukra Kavacham
Sukra Ashtottara Sata Nama Stotram
Sukra Graha Pancharatna Stotram
Yama Ashtakam''', ['Nava Graha Stotram','Brahma Murari Tripuranatakari','Nava Graha Peedahara Stotram','Navagraha Suktam','Shani Stotram Dasaratha Krutam','Pippalada Krutha Sri Shani Stotram','Shani Chalisa','Navagraha Mangalashtakam']),
'dakshinamurti': ('Dakshinamurthy', 'deity-dakshinamurti.html', 'Sri Dakshinamurti', '''Dakshinamurthy Stotram
Ishvaro Guru Atmeti
Mauna Vyakhya
Nidhaye Sarvavidyanam
Om Namah Pranavarthaya
Sri Medha Dakshinamurthy Stotram|sri-medha-dakshina-murthy-stotram''', ['Dakshinamurthy Stotram','Ishvaro Guru Atmeti','Mauna Vyakhya','Nidhaye Sarvavidyanam','Om Namah Pranavarthaya','Sri Medha Dakshinamurthy Stotram']),
}

OCCASIONS = [('Daily Shlokas', 'daily-shlokas', 'From waking to sleep'), ('Health and Protection', 'health-and-protection', 'For healing and safety'),
             ('Work and Money', 'money-work-studies', 'For livelihood and prosperity'), ('Study and Success', 'study-success', 'For students and exams'),
             ('Home and Family', 'home-and-family', 'For a happy home'), ('For Children', 'children', 'Simple verses for little ones'),
             ('Mind and Heart', 'mind-and-heart', 'For peace and courage'), ('The Spiritual Path', 'spiritual-path', 'For seekers')]

TYPES = [('Ashtakam', 'Eight verses of devotion', 55), ('Ashtottara', '108 names of a deity', 38), ('Bhujangam', 'A hymn in a flowing, serpentine meter', 5),
         ('Dasakam', 'Ten verses of devotion', 2), ('Gayatri Mantra', 'A Vedic verse in the Gayatri meter', 8), ('Kavacham', "A protective hymn, the deity's shield", 24),
         ('Mantra', 'A sacred word or verse for worship and meditation', 57), ('Namavali', 'A string of names, each offered with namah', 23),
         ('Panchakam', 'Five verses of devotion', 6), ('Ramana', 'Compositions of Ramana Maharshi', 7), ('Sahasranamam', '1,000 names of a deity', 13),
         ('Shankara', 'Works of Adi Shankaracharya', 62), ('Shanti Mantra', 'Vedic verses for peace', 17), ('Shatakam', 'Six verses of devotion', 1),
         ('Stotram', 'A hymn of praise in verse', 143), ('Stuti', 'A hymn glorifying a deity', 6), ('Suktam', 'A Vedic hymn, "well said"', 28)]

BASE = 'https://shlokam.org/shloka/'


def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def groups():
    out = {}
    for key, (label, page, deity, raw, feat) in RAW.items():
        items = []
        for line in raw.strip().split('\n'):
            t, _, s = line.partition('|')
            items.append((t.strip(), BASE + (s.strip() or slugify(t)) + '.htm'))
        out[key] = dict(label=label, page=page, deity=deity, items=items, featured=feat)
    return out
