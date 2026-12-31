# Shloka texts hosted on the temple site.
# Original texts are traditional (public domain). Transliteration is generated
# from the Devanagari; meanings are the temple site's own summaries.
# Keyed by the same slug used in shlokas_data.py. Verses are separated by a blank line.
# lang: 'sa' Sanskrit, 'hi' Hindi/Awadhi.

T = {}
def add(slug, text, meaning, lang='sa'):
    T[slug] = dict(text=text.strip(), meaning=meaning.strip(), lang=lang)

# ---------------- Shiva ----------------
add('om-namah-shivaya', 'ॐ नमः शिवाय॥',
    'The Panchakshara, the five-syllable mantra of Shiva: "Salutations to Shiva, the auspicious one." It is the heart of Shiva worship and may be chanted by anyone, at any time.')
add('tryambakam-yajamahe', 'ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम्।\nउर्वारुकमिव बन्धनान् मृत्योर्मुक्षीय माऽमृतात्॥',
    'The Maha Mrityunjaya mantra from the Rig Veda. "We worship the three-eyed Lord, fragrant, who nourishes all. As the ripe cucumber is freed from its vine, may he free us from death, and not from immortality." It is chanted for health, healing and protection.')
add('karpura-gauram', 'कर्पूरगौरं करुणावतारं संसारसारं भुजगेन्द्रहारम्।\nसदा वसन्तं हृदयारविन्दे भवं भवानीसहितं नमामि॥',
    'Sung at the end of aarti. "I bow to Shiva, white as camphor, compassion embodied, the essence of the world, wearing the king of serpents as a garland, who always dwells in the lotus of the heart, together with Bhavani."')
add('tatpurushaya-vidmahe-rudra-gayatri-mantra', 'ॐ तत्पुरुषाय विद्महे महादेवाय धीमहि।\nतन्नो रुद्रः प्रचोदयात्॥',
    'The Rudra Gayatri. "May we know the Supreme Person; may we meditate on the Great God. May Rudra inspire and guide us."')
add('nandi-gayatri-mantra', 'ॐ तत्पुरुषाय विद्महे चक्रतुण्डाय धीमहि।\nतन्नो नन्दिः प्रचोदयात्॥',
    'The Gayatri of Nandi, Shiva\'s mount and gatekeeper, chanted before approaching the Shivling. "May we know the Supreme Person; may Nandi inspire and guide us."')
add('mruthyunjayaya-rudraya', 'मृत्युञ्जयाय रुद्राय नीलकण्ठाय शम्भवे।\nअमृतेशाय शर्वाय महादेवाय ते नमः॥',
    'A short prayer to Shiva as the conqueror of death. "Salutations to you, Mahadeva: Rudra, victor over death, the blue-throated, Shambhu, lord of the nectar of immortality, Sharva."')
add('namasthe-asthu-bhagavan', 'नमस्तेऽस्तु भगवन् विश्वेश्वराय महादेवाय त्र्यम्बकाय त्रिपुरान्तकाय त्रिकाग्निकालाय कालाग्निरुद्राय नीलकण्ठाय मृत्युञ्जयाय सर्वेश्वराय सदाशिवाय श्रीमन्महादेवाय नमः॥',
    'From the end of the Sri Rudram. It salutes Shiva by his great names: Lord of the universe, Great God, the three-eyed, destroyer of the three cities, the fire of time, the blue-throated, conqueror of death, Lord of all, ever auspicious.')
add('vande-shambu-umapatim', 'वन्दे शम्भुमुमापतिं सुरगुरुं वन्दे जगत्कारणं\nवन्दे पन्नगभूषणं मृगधरं वन्दे पशूनां पतिम्।\nवन्दे सूर्यशशाङ्कवह्निनयनं वन्दे मुकुन्दप्रियं\nवन्दे भक्तजनाश्रयं च वरदं वन्दे शिवं शङ्करम्॥',
    '"I bow to Shambhu, Uma\'s Lord, teacher of the gods and cause of the world; who wears the serpent and holds the deer; Lord of all beings; whose eyes are the sun, moon and fire; dear to Vishnu; refuge of devotees and giver of boons. I bow to Shiva, Shankara."')
add('vagarthaviva-sampruktau', 'वागर्थाविव सम्पृक्तौ वागर्थप्रतिपत्तये।\nजगतः पितरौ वन्दे पार्वतीपरमेश्वरौ॥',
    'The opening verse of Kalidasa\'s Raghuvamsha. "For true understanding of word and meaning, I bow to Parvati and Parameshvara, the parents of the world, united as a word and its meaning."')
add('karacharana-kritham', 'करचरणकृतं वाक्कायजं कर्मजं वा\nश्रवणनयनजं वा मानसं वापराधम्।\nविहितमविहितं वा सर्वमेतत्क्षमस्व\nजय जय करुणाब्धे श्रीमहादेव शम्भो॥',
    'A prayer for forgiveness, often chanted at the close of worship. "Whatever wrong I have done with hands or feet, speech or body, actions, ears, eyes or mind, whether prescribed or not, forgive it all. Victory to you, ocean of compassion, Mahadeva, Shambhu."')
add('dwadasa-jyotirlinga-stotram', '''सौराष्ट्रे सोमनाथं च श्रीशैले मल्लिकार्जुनम्।
उज्जयिन्यां महाकालमोङ्कारममलेश्वरम्॥

परल्यां वैद्यनाथं च डाकिन्यां भीमशङ्करम्।
सेतुबन्धे तु रामेशं नागेशं दारुकावने॥

वाराणस्यां तु विश्वेशं त्र्यम्बकं गौतमीतटे।
हिमालये तु केदारं घुश्मेशं च शिवालये॥

एतानि ज्योतिर्लिङ्गानि सायं प्रातः पठेन्नरः।
सप्तजन्मकृतं पापं स्मरणेन विनश्यति॥''',
    'The remembrance of the twelve Jyotirlingas: Somnath in Saurashtra, Mallikarjuna at Srisailam, Mahakal at Ujjain, Omkareshwar, Vaidyanath at Parli, Bhimashankar, Rameshwaram at the sea bridge, Nageshwar in Darukavana, Vishwanath at Varanasi, Tryambakeshwar on the Godavari, Kedarnath in the Himalaya and Grishneshwar. Whoever recites these names morning and evening is freed from the sins of seven births. (This is the short smarana form of the stotram.)')
add('lingashtakam', '''ब्रह्ममुरारिसुरार्चितलिङ्गं निर्मलभासितशोभितलिङ्गम्।
जन्मजदुःखविनाशकलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

देवमुनिप्रवरार्चितलिङ्गं कामदहं करुणाकरलिङ्गम्।
रावणदर्पविनाशनलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

सर्वसुगन्धिसुलेपितलिङ्गं बुद्धिविवर्धनकारणलिङ्गम्।
सिद्धसुरासुरवन्दितलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

कनकमहामणिभूषितलिङ्गं फणिपतिवेष्टितशोभितलिङ्गम्।
दक्षसुयज्ञविनाशनलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

कुङ्कुमचन्दनलेपितलिङ्गं पङ्कजहारसुशोभितलिङ्गम्।
सञ्चितपापविनाशनलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

देवगणार्चितसेवितलिङ्गं भावैर्भक्तिभिरेव च लिङ्गम्।
दिनकरकोटिप्रभाकरलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

अष्टदलोपरिवेष्टितलिङ्गं सर्वसमुद्भवकारणलिङ्गम्।
अष्टदरिद्रविनाशितलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

सुरगुरुसुरवरपूजितलिङ्गं सुरवनपुष्पसदार्चितलिङ्गम्।
परात्परं परमात्मकलिङ्गं तत्प्रणमामि सदाशिवलिङ्गम्॥

लिङ्गाष्टकमिदं पुण्यं यः पठेच्छिवसन्निधौ।
शिवलोकमवाप्नोति शिवेन सह मोदते॥''',
    'Eight verses in praise of the Shivling, each ending "I bow to that Linga of Sadashiva." The Linga is worshipped by Brahma, Vishnu and the gods; it is radiant and pure, destroys the sorrow of birth, humbled Ravana\'s pride, is anointed with sandal and kumkum, adorned with gold and serpents, shines like a million suns, and is the cause of all creation. Whoever recites this near Shiva attains Shiva\'s abode and rejoices with him.')
add('shiva-panchakshara-stotram', '''नागेन्द्रहाराय त्रिलोचनाय भस्माङ्गरागाय महेश्वराय।
नित्याय शुद्धाय दिगम्बराय तस्मै नकाराय नमः शिवाय॥

मन्दाकिनीसलिलचन्दनचर्चिताय नन्दीश्वरप्रमथनाथमहेश्वराय।
मन्दारपुष्पबहुपुष्पसुपूजिताय तस्मै मकाराय नमः शिवाय॥

शिवाय गौरीवदनाब्जवृन्दसूर्याय दक्षाध्वरनाशकाय।
श्रीनीलकण्ठाय वृषध्वजाय तस्मै शिकाराय नमः शिवाय॥

वसिष्ठकुम्भोद्भवगौतमार्यमुनीन्द्रदेवार्चितशेखराय।
चन्द्रार्कवैश्वानरलोचनाय तस्मै वकाराय नमः शिवाय॥

यक्षस्वरूपाय जटाधराय पिनाकहस्ताय सनातनाय।
दिव्याय देवाय दिगम्बराय तस्मै यकाराय नमः शिवाय॥

पञ्चाक्षरमिदं पुण्यं यः पठेच्छिवसन्निधौ।
शिवलोकमवाप्नोति शिवेन सह मोदते॥''',
    'Five verses, one for each syllable of Na-Ma-Shi-Va-Ya, attributed to Adi Shankaracharya. Shiva is praised as wearing the serpent king, three-eyed, smeared with ash, eternal and pure; bathed in the Ganga and worshipped with mandara flowers; the sun that opens Gauri\'s lotus face, the blue-throated with the bull on his banner; worshipped by the great sages, with the sun, moon and fire as his eyes; and the timeless one who holds the Pinaka bow.')
add('shiva-manasa-puja', '''रत्नैः कल्पितमासनं हिमजलैः स्नानं च दिव्याम्बरं
नानारत्नविभूषितं मृगमदामोदाङ्कितं चन्दनम्।
जातीचम्पकबिल्वपत्ररचितं पुष्पं च धूपं तथा
दीपं देव दयानिधे पशुपते हृत्कल्पितं गृह्यताम्॥

सौवर्णे नवरत्नखण्डरचिते पात्रे घृतं पायसं
भक्ष्यं पञ्चविधं पयोदधियुतं रम्भाफलं पानकम्।
शाकानामयुतं जलं रुचिकरं कर्पूरखण्डोज्ज्वलं
ताम्बूलं मनसा मया विरचितं भक्त्या प्रभो स्वीकुरु॥

छत्रं चामरयोर्युगं व्यजनकं चादर्शकं निर्मलं
वीणाभेरिमृदङ्गकाहलकला गीतं च नृत्यं तथा।
साष्टाङ्गं प्रणतिः स्तुतिर्बहुविधा ह्येतत्समस्तं मया
सङ्कल्पेन समर्पितं तव विभो पूजां गृहाण प्रभो॥

आत्मा त्वं गिरिजा मतिः सहचराः प्राणाः शरीरं गृहं
पूजा ते विषयोपभोगरचना निद्रा समाधिस्थितिः।
सञ्चारः पदयोः प्रदक्षिणविधिः स्तोत्राणि सर्वा गिरो
यद्यत्कर्म करोमि तत्तदखिलं शम्भो तवाराधनम्॥

करचरणकृतं वाक्कायजं कर्मजं वा
श्रवणनयनजं वा मानसं वापराधम्।
विहितमविहितं वा सर्वमेतत्क्षमस्व
जय जय करुणाब्धे श्रीमहादेव शम्भो॥''',
    'Worship of Shiva performed entirely in the mind, attributed to Adi Shankaracharya. The devotee offers a jewelled seat, a bath in Himalayan water, silk, sandal, flowers, incense and lamp; then a feast in a golden bowl; then music, dance and prostration. The fourth verse turns all of life into worship: "You are my Self, Parvati is my mind, my breath your companions, my body your temple; my walking is pradakshina, my words are your hymns; whatever I do is your worship." It ends with a prayer for forgiveness.')

# ---------------- Ganesha ----------------
add('vakrathunda-mahakaya', 'वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ।\nनिर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा॥',
    '"O Lord with the curved trunk and mighty body, radiant as a million suns, remove the obstacles from all my works, always." Chanted before beginning anything.')
add('shuklambaradharam', 'शुक्लाम्बरधरं विष्णुं शशिवर्णं चतुर्भुजम्।\nप्रसन्नवदनं ध्यायेत् सर्वविघ्नोपशान्तये॥',
    '"Meditate on the all-pervading Lord dressed in white, bright as the moon, four-armed, with a gracious face, for the removal of all obstacles." Traditionally chanted at the start of every puja.')
add('gajananam-bhuthaganadhi', 'गजाननं भूतगणादिसेवितं कपित्थजम्बूफलसारभक्षणम्।\nउमासुतं शोकविनाशकारकं नमामि विघ्नेश्वरपादपङ्कजम्॥',
    '"I bow at the lotus feet of the Lord of obstacles: elephant-faced, served by the ganas, who enjoys wood-apple and jamun fruit, the son of Uma, who destroys sorrow."')
add('ganesha-gayatri-mantra', 'ॐ एकदन्ताय विद्महे वक्रतुण्डाय धीमहि।\nतन्नो दन्तिः प्रचोदयात्॥',
    'The Ganesha Gayatri. "May we know the one-tusked Lord; may we meditate on the one with the curved trunk. May the elephant-faced one inspire and guide us."')
add('mooshika-vahana', 'मूषिकवाहन मोदकहस्त चामरकर्ण विलम्बितसूत्र।\nवामनरूप महेश्वरपुत्र विघ्नविनायक पाद नमस्ते॥',
    'A favourite first prayer for children. "O Lord who rides the mouse and holds the modak, with ears like fans and the sacred thread; small in form, son of Maheshvara, remover of obstacles, I bow to your feet."')
add('gananamtva-ganapatim', 'ॐ गणानां त्वा गणपतिं हवामहे कविं कवीनामुपमश्रवस्तमम्।\nज्येष्ठराजं ब्रह्मणां ब्रह्मणस्पत आ नः शृण्वन्नूतिभिः सीद सादनम्॥',
    'From the Rig Veda (2.23.1). "We invoke you, Lord of the hosts, wisest of the wise, most renowned, the eldest king of prayers. Hear us, and come with your protection to sit in our place of worship." (Vedic accent marks are not shown.)')
add('agajanana-padmakam', 'अगजानन पद्मार्कं गजाननमहर्निशम्।\nअनेकदं तं भक्तानामेकदन्तमुपास्महे॥',
    '"Day and night we worship the elephant-faced, one-tusked Lord, the sun that makes the lotus face of Parvati bloom, who gives many gifts to his devotees."')
add('hari-sri-ganapataye-namah', 'हरिः श्री गणपतये नमः॥',
    'The first words a child writes at Vidyarambham, the start of learning: "Salutations to Hari and to Sri Ganapati."')
add('ganesha-pancharathnam', '''मुदाकरात्तमोदकं सदा विमुक्तिसाधकं
कलाधरावतंसकं विलासिलोकरक्षकम्।
अनायकैकनायकं विनाशितेभदैत्यकं
नताशुभाशुनाशकं नमामि तं विनायकम्॥

नतेतरातिभीकरं नवोदितार्कभास्वरं
नमत्सुरारिनिर्जरं नताधिकापदुद्धरम्।
सुरेश्वरं निधीश्वरं गजेश्वरं गणेश्वरं
महेश्वरं तमाश्रये परात्परं निरन्तरम्॥

समस्तलोकशङ्करं निरस्तदैत्यकुञ्जरं
दरेतरोदरं वरं वरेभवक्त्रमक्षरम्।
कृपाकरं क्षमाकरं मुदाकरं यशस्करं
मनस्करं नमस्कृतां नमस्करोमि भास्वरम्॥

अकिञ्चनार्तिमार्जनं चिरन्तनोक्तिभाजनं
पुरारिपूर्वनन्दनं सुरारिगर्वचर्वणम्।
प्रपञ्चनाशभीषणं धनञ्जयादिभूषणं
कपोलदानवारणं भजे पुराणवारणम्॥

नितान्तकान्तदन्तकान्तिमन्तकान्तकात्मजं
अचिन्त्यरूपमन्तहीनमन्तरायकृन्तनम्।
हृदन्तरे निरन्तरं वसन्तमेव योगिनां
तमेकदन्तमेव तं विचिन्तयामि सन्ततम्॥

महागणेशपञ्चरत्नमादरेण योऽन्वहं
प्रजल्पति प्रभातके हृदि स्मरन् गणेश्वरम्।
अरोगतामदोषतां सुसाहितीं सुपुत्रतां
समाहितायुरष्टभूतिमभ्युपैति सोऽचिरात्॥''',
    'Five jewel-verses to Ganesha by Adi Shankaracharya. He joyfully holds the modak, grants liberation, wears the crescent moon, protects the world and destroys obstacles; he is radiant as the rising sun, Lord of the gods and of treasures; the eldest son of Shiva who removes the suffering of the poor; and the one-tusked Lord who dwells always in the hearts of yogis. Whoever recites these verses each morning gains health, purity, learning, good children, long life and prosperity.')

# ---------------- Venkateswara / Vishnu ----------------
add('kausalya-supraja', 'कौसल्या सुप्रजा राम पूर्वा सन्ध्या प्रवर्तते।\nउत्तिष्ठ नरशार्दूल कर्तव्यं दैवमाह्निकम्॥',
    'The first verse of the Venkatesa Suprabhatam, sung at dawn. "Rama, blessed son of Kausalya, the eastern dawn is breaking. Arise, tiger among men; the sacred duties of the day await."')
add('utthishto-utthishta-govinda', 'उत्तिष्ठोत्तिष्ठ गोविन्द उत्तिष्ठ गरुडध्वज।\nउत्तिष्ठ कमलाकान्त त्रैलोक्यं मङ्गलं कुरु॥',
    'The second verse of the Suprabhatam. "Arise, arise, Govinda; arise, Lord with Garuda on your banner; arise, beloved of Lakshmi, and bless the three worlds."')
add('sriyah-kanthaya-kalyana-nidhaye', 'श्रियः कान्ताय कल्याणनिधये निधयेऽर्थिनाम्।\nश्रीवेङ्कटनिवासाय श्रीनिवासाय मङ्गलम्॥',
    'The first verse of the Venkatesha Mangalasasanam. "May all be auspicious for Srinivasa, beloved of Lakshmi, treasure of all goodness and of those who seek him, who dwells on the Venkata hill."')
add('kalyana-adbhuta-gatraya', 'कल्याणाद्भुतगात्राय कामितार्थप्रदायिने।\nश्रीमद्वेङ्कटनाथाय श्रीनिवासाय ते नमः॥',
    '"Salutations to you, Srinivasa, Lord of Venkata, whose form is wondrous and auspicious, who grants every heartfelt wish."')
add('shanthakaram-bhujagashayanam', 'शान्ताकारं भुजगशयनं पद्मनाभं सुरेशं\nविश्वाधारं गगनसदृशं मेघवर्णं शुभाङ्गम्।\nलक्ष्मीकान्तं कमलनयनं योगिभिर्ध्यानगम्यं\nवन्दे विष्णुं भवभयहरं सर्वलोकैकनाथम्॥',
    '"I bow to Vishnu: peaceful in form, resting on the serpent, with the lotus at his navel, Lord of the gods, support of the universe, vast as the sky, dark as a rain cloud, beautiful; beloved of Lakshmi, lotus-eyed, reached by yogis in meditation; who removes the fear of worldly life, the one Lord of all the worlds."')
add('mangalam-bhagavan-vishnu', 'मङ्गलं भगवान् विष्णुः मङ्गलं गरुडध्वजः।\nमङ्गलं पुण्डरीकाक्षः मङ्गलायतनो हरिः॥',
    'A blessing for every auspicious occasion. "Lord Vishnu is auspiciousness; the Lord with Garuda on his banner is auspiciousness; the lotus-eyed one is auspiciousness; Hari is the home of all that is auspicious."')
add('kayena-vacha', 'कायेन वाचा मनसेन्द्रियैर्वा बुद्ध्यात्मना वा प्रकृतेः स्वभावात्।\nकरोमि यद्यत् सकलं परस्मै नारायणायेति समर्पयामि॥',
    'A verse of surrender from the Bhagavatam, said at the end of worship. "Whatever I do with body, speech, mind or senses, with intellect or heart, or by my own nature, I offer it all to the Supreme, to Narayana."')
add('apavitra-pavitro', 'अपवित्रः पवित्रो वा सर्वावस्थां गतोऽपि वा।\nयः स्मरेत् पुण्डरीकाक्षं स बाह्याभ्यन्तरः शुचिः॥',
    'Chanted while sprinkling water at the start of puja. "Pure or impure, in whatever state one may be, whoever remembers the lotus-eyed Lord becomes pure within and without."')
add('akasat-patitam-toyam', 'आकाशात् पतितं तोयं यथा गच्छति सागरम्।\nसर्वदेवनमस्कारः केशवं प्रति गच्छति॥',
    '"Just as all rain falling from the sky flows to the ocean, every salutation to any deity reaches Keshava, the one Lord."')
add('sashanka-chakram-sakirita', 'सशङ्खचक्रं सकिरीटकुण्डलं सपीतवस्त्रं सरसीरुहेक्षणम्।\nसहारवक्षःस्थलकौस्तुभश्रियं नमामि विष्णुं शिरसा चतुर्भुजम्॥',
    '"I bow my head to four-armed Vishnu, holding the conch and discus, wearing crown and earrings and yellow silk, lotus-eyed, with garlands and the Kaustubha jewel shining on his chest."')
add('megha-syamam', 'मेघश्यामं पीतकौशेयवासं श्रीवत्साङ्कं कौस्तुभोद्भासिताङ्गम्।\nपुण्योपेतं पुण्डरीकायताक्षं विष्णुं वन्दे सर्वलोकैकनाथम्॥',
    '"I bow to Vishnu, the one Lord of all the worlds, dark as a rain cloud, dressed in yellow silk, bearing the Srivatsa mark, his body glowing with the Kaustubha jewel, full of grace, with long lotus eyes."')
add('namah-kamala-netraya', 'नमः कमलनेत्राय नमः कमलमालिने।\nनमः कमलनाभाय कमलापतये नमः॥',
    '"Salutations to the lotus-eyed Lord, to the one garlanded with lotuses, to the one with a lotus at his navel, to the Lord of Kamala (Lakshmi)."')
add('prahlada-narada', 'प्रह्लादनारदपराशरपुण्डरीकव्यासाम्बरीषशुकशौनकभीष्मदाल्भ्यान्।\nरुक्माङ्गदार्जुनवसिष्ठविभीषणादीन् पुण्यानिमान् परमभागवतान् स्मरामि॥',
    '"I remember the great devotees of the Lord: Prahlada, Narada, Parashara, Pundarika, Vyasa, Ambarisha, Shuka, Shaunaka, Bhishma, Dalbhya, Rukmangada, Arjuna, Vasishtha, Vibhishana and others." Remembering them is itself a blessing.')
add('punya-shloko-nalo-raja', 'पुण्यश्लोको नलो राजा पुण्यश्लोको युधिष्ठिरः।\nपुण्यश्लोका च वैदेही पुण्यश्लोको जनार्दनः॥',
    'Recited in the morning. "King Nala, Yudhishthira, Sita and Janardana (Vishnu) are those whose very names make us pure."')
add('roga-nivarana-achyutananta', 'अच्युतानन्त गोविन्द नामोच्चारणभेषजात्।\nनश्यन्ति सकला रोगाः सत्यं सत्यं वदाम्यहम्॥',
    'A prayer for healing. "By the medicine of chanting the names Achyuta, Ananta and Govinda, all diseases are destroyed. This I say truly, truly."')
add('dhanvanthari-mantra', 'ॐ नमो भगवते वासुदेवाय धन्वन्तरये अमृतकलशहस्ताय\nसर्वामयविनाशनाय त्रैलोक्यनाथाय श्रीमहाविष्णवे नमः॥',
    'To Dhanvantari, Vishnu as the divine physician. "Salutations to Lord Vasudeva as Dhanvantari, who holds the pot of nectar, destroyer of all disease, Lord of the three worlds, Sri Mahavishnu."')

# ---------------- Krishna ----------------
add('vasudevasutam-devam', 'वसुदेवसुतं देवं कंसचाणूरमर्दनम्।\nदेवकीपरमानन्दं कृष्णं वन्दे जगद्गुरुम्॥',
    '"I bow to Krishna, the teacher of the world: son of Vasudeva, who overcame Kamsa and Chanura, the supreme joy of Devaki."')
add('krishnaya-vasudevaya-haraye', 'कृष्णाय वासुदेवाय हरये परमात्मने।\nप्रणतक्लेशनाशाय गोविन्दाय नमो नमः॥',
    '"Salutations again and again to Krishna, Vasudeva, Hari, the Supreme Self, Govinda, who ends the sorrows of those who bow to him."')
add('krishnaya-vasudevaya-devaki', 'कृष्णाय वासुदेवाय देवकीनन्दनाय च।\nनन्दगोपकुमाराय गोविन्दाय नमो नमः॥',
    'Kunti\'s prayer from the Bhagavatam. "Salutations to Krishna, son of Vasudeva and joy of Devaki, the young son of the cowherd Nanda, Govinda."')
add('kararavindena-padaravindam', 'करारविन्देन पदारविन्दं मुखारविन्दे विनिवेशयन्तम्।\nवटस्य पत्रस्य पुटे शयानं बालं मुकुन्दं मनसा स्मरामि॥',
    '"In my mind I remember the infant Mukunda, lying on a banyan leaf, putting his lotus foot into his lotus mouth with his lotus hand." A tender image of the Lord as a baby floating on the cosmic waters.')
add('hare-rama-hare-krishna', 'हरे राम हरे राम राम राम हरे हरे।\nहरे कृष्ण हरे कृष्ण कृष्ण कृष्ण हरे हरे॥',
    'The Maha Mantra from the Kali Santarana Upanishad, calling on Hari, Rama and Krishna. It is chanted aloud in kirtan or softly on a mala.')
add('om-namo-bhagavate-vasudevaya', 'ॐ नमो भगवते वासुदेवाय॥',
    'The twelve-syllable mantra of Vishnu and Krishna: "Om, salutations to the Lord Vasudeva, who dwells in all beings."')
add('tvameva-matha-cha', 'त्वमेव माता च पिता त्वमेव त्वमेव बन्धुश्च सखा त्वमेव।\nत्वमेव विद्या द्रविणं त्वमेव त्वमेव सर्वं मम देव देव॥',
    '"You alone are my mother and my father, my family and my friend; you are my knowledge and my wealth; you are my everything, O God of gods."')
add('mukam-karoti-vachalam', 'मूकं करोति वाचालं पङ्गुं लङ्घयते गिरिम्।\nयत्कृपा तमहं वन्दे परमानन्दमाधवम्॥',
    '"I bow to Madhava, supreme bliss, whose grace makes the mute speak and the lame cross mountains."')
add('govindeti-sada-snanam', 'गोविन्देति सदा स्नानं गोविन्देति सदा जपः।\nगोविन्देति सदा ध्यानं सदा गोविन्दकीर्तनम्॥',
    '"Let the name Govinda be my daily bath, my prayer, my meditation; let me always sing of Govinda."')
add('namo-brahmanya-devaya', 'नमो ब्रह्मण्यदेवाय गोब्राह्मणहिताय च।\nजगद्धिताय कृष्णाय गोविन्दाय नमो नमः॥',
    '"Salutations to Krishna, Govinda, the God of the wise, who cares for cows and the learned, and for the good of the whole world."')
add('madhurashtakam', '''अधरं मधुरं वदनं मधुरं नयनं मधुरं हसितं मधुरम्।
हृदयं मधुरं गमनं मधुरं मधुराधिपतेरखिलं मधुरम्॥

वचनं मधुरं चरितं मधुरं वसनं मधुरं वलितं मधुरम्।
चलितं मधुरं भ्रमितं मधुरं मधुराधिपतेरखिलं मधुरम्॥

वेणुर्मधुरो रेणुर्मधुरः पाणिर्मधुरः पादौ मधुरौ।
नृत्यं मधुरं सख्यं मधुरं मधुराधिपतेरखिलं मधुरम्॥

गीतं मधुरं पीतं मधुरं भुक्तं मधुरं सुप्तं मधुरम्।
रूपं मधुरं तिलकं मधुरं मधुराधिपतेरखिलं मधुरम्॥

करणं मधुरं तरणं मधुरं हरणं मधुरं रमणं मधुरम्।
वमितं मधुरं शमितं मधुरं मधुराधिपतेरखिलं मधुरम्॥

गुञ्जा मधुरा माला मधुरा यमुना मधुरा वीची मधुरा।
सलिलं मधुरं कमलं मधुरं मधुराधिपतेरखिलं मधुरम्॥

गोपी मधुरा लीला मधुरा युक्तं मधुरं मुक्तं मधुरम्।
दृष्टं मधुरं शिष्टं मधुरं मधुराधिपतेरखिलं मधुरम्॥

गोपा मधुरा गावो मधुरा यष्टिर्मधुरा सृष्टिर्मधुरा।
दलितं मधुरं फलितं मधुरं मधुराधिपतेरखिलं मधुरम्॥''',
    'Eight verses by Sri Vallabhacharya on the sweetness of Krishna, the Lord of Madhura. His lips, face, eyes and smile are sweet; his words, deeds, clothes and walk; his flute, the dust of his feet, his dance and friendship; his songs, his sleep, his form and tilak; the Yamuna, its waves and lotuses; the gopis, the cows and his staff. Every verse ends: "Everything about the Lord of sweetness is sweet."')

# ---------------- Hanuman ----------------
add('manojavam-maruthathulyavegam', 'मनोजवं मारुततुल्यवेगं जितेन्द्रियं बुद्धिमतां वरिष्ठम्।\nवातात्मजं वानरयूथमुख्यं श्रीरामदूतं शरणं प्रपद्ये॥',
    '"I take refuge in the messenger of Sri Rama: swift as the mind, fast as the wind, master of the senses, foremost among the wise, son of the Wind god, chief of the vanara army."')
add('buddhirbalam-yashodhairyam', 'बुद्धिर्बलं यशो धैर्यं निर्भयत्वमरोगता।\nअजाड्यं वाक्पटुत्वं च हनूमत्स्मरणाद्भवेत्॥',
    '"By remembering Hanuman one gains intelligence, strength, fame, courage, fearlessness, good health, alertness and eloquence."')
add('anjana-nandanam-viram', 'अञ्जनानन्दनं वीरं जानकीशोकनाशनम्।\nकपीशमक्षहन्तारं वन्दे लङ्काभयङ्करम्॥',
    '"I bow to the hero, son of Anjana, who ended Sita\'s grief, king of the monkeys, slayer of Aksha, who struck fear into Lanka."')
add('atulita-bala-dhamam', 'अतुलितबलधामं हेमशैलाभदेहं\nदनुजवनकृशानुं ज्ञानिनामग्रगण्यम्।\nसकलगुणनिधानं वानराणामधीशं\nरघुपतिप्रियभक्तं वातजातं नमामि॥',
    'From the opening of the Sundar Kand of Tulsidas\'s Ramcharitmanas. "I bow to the son of the Wind: home of matchless strength, his body like a golden mountain, a fire to the forest of demons, foremost of the wise, treasure of all virtues, lord of the vanaras, beloved devotee of Rama."')
add('yatra-yatra-raghunatha', 'यत्र यत्र रघुनाथकीर्तनं तत्र तत्र कृतमस्तकाञ्जलिम्।\nबाष्पवारिपरिपूर्णलोचनं मारुतिं नमत राक्षसान्तकम्॥',
    '"Bow to Maruti, destroyer of demons, who is present wherever the glory of Rama is sung, with folded hands raised to his head and eyes full of tears."')
add('karya-siddhi-hanuman-mantra', 'त्वमस्मिन् कार्यनिर्योगे प्रमाणं हरिसत्तम।\nहनुमन् यत्नमास्थाय दुःखक्षयकरो भव॥',
    'From the Valmiki Ramayana, chanted for success in a task. "O Hanuman, best of the vanaras, you are the one to accomplish this work. Make the effort, and bring an end to our sorrow."')
add('hanuman-chalisa', '''॥ दोहा ॥
श्रीगुरु चरन सरोज रज निज मनु मुकुरु सुधारि।
बरनउँ रघुबर बिमल जसु जो दायकु फल चारि॥
बुद्धिहीन तनु जानिके सुमिरौं पवन-कुमार।
बल बुद्धि बिद्या देहु मोहिं हरहु कलेस बिकार॥

॥ चौपाई ॥
जय हनुमान ज्ञान गुन सागर। जय कपीस तिहुँ लोक उजागर॥
राम दूत अतुलित बल धामा। अंजनि-पुत्र पवनसुत नामा॥
महाबीर बिक्रम बजरंगी। कुमति निवार सुमति के संगी॥
कंचन बरन बिराज सुबेसा। कानन कुंडल कुंचित केसा॥

हाथ बज्र औ ध्वजा बिराजै। काँधे मूँज जनेऊ साजै॥
संकर सुवन केसरीनंदन। तेज प्रताप महा जग बंदन॥
बिद्यावान गुनी अति चातुर। राम काज करिबे को आतुर॥
प्रभु चरित्र सुनिबे को रसिया। राम लखन सीता मन बसिया॥

सूक्ष्म रूप धरि सियहिं दिखावा। बिकट रूप धरि लंक जरावा॥
भीम रूप धरि असुर सँहारे। रामचंद्र के काज सँवारे॥
लाय सजीवन लखन जियाये। श्रीरघुबीर हरषि उर लाये॥
रघुपति कीन्ही बहुत बड़ाई। तुम मम प्रिय भरतहि सम भाई॥

सहस बदन तुम्हरो जस गावैं। अस कहि श्रीपति कंठ लगावैं॥
सनकादिक ब्रह्मादि मुनीसा। नारद सारद सहित अहीसा॥
जम कुबेर दिगपाल जहाँ ते। कबि कोबिद कहि सके कहाँ ते॥
तुम उपकार सुग्रीवहिं कीन्हा। राम मिलाय राज पद दीन्हा॥

तुम्हरो मंत्र बिभीषन माना। लंकेस्वर भए सब जग जाना॥
जुग सहस्र जोजन पर भानू। लील्यो ताहि मधुर फल जानू॥
प्रभु मुद्रिका मेलि मुख माहीं। जलधि लाँघि गये अचरज नाहीं॥
दुर्गम काज जगत के जेते। सुगम अनुग्रह तुम्हरे तेते॥

राम दुआरे तुम रखवारे। होत न आज्ञा बिनु पैसारे॥
सब सुख लहै तुम्हारी सरना। तुम रच्छक काहू को डर ना॥
आपन तेज सम्हारो आपै। तीनों लोक हाँक तें काँपै॥
भूत पिसाच निकट नहिं आवै। महाबीर जब नाम सुनावै॥

नासै रोग हरै सब पीरा। जपत निरंतर हनुमत बीरा॥
संकट तें हनुमान छुड़ावै। मन क्रम बचन ध्यान जो लावै॥
सब पर राम तपस्वी राजा। तिन के काज सकल तुम साजा॥
और मनोरथ जो कोई लावै। सोइ अमित जीवन फल पावै॥

चारों जुग परताप तुम्हारा। है परसिद्ध जगत उजियारा॥
साधु संत के तुम रखवारे। असुर निकंदन राम दुलारे॥
अष्ट सिद्धि नौ निधि के दाता। अस बर दीन जानकी माता॥
राम रसायन तुम्हरे पासा। सदा रहो रघुपति के दासा॥

तुम्हरे भजन राम को पावै। जनम जनम के दुख बिसरावै॥
अंत काल रघुबर पुर जाई। जहाँ जन्म हरि-भक्त कहाई॥
और देवता चित्त न धरई। हनुमत सेइ सर्ब सुख करई॥
संकट कटै मिटै सब पीरा। जो सुमिरै हनुमत बलबीरा॥

जै जै जै हनुमान गोसाईं। कृपा करहु गुरुदेव की नाईं॥
जो सत बार पाठ कर कोई। छूटहि बंदि महा सुख होई॥
जो यह पढ़ै हनुमान चालीसा। होय सिद्धि साखी गौरीसा॥
तुलसीदास सदा हरि चेरा। कीजै नाथ हृदय महँ डेरा॥

॥ दोहा ॥
पवनतनय संकट हरन मंगल मूरति रूप।
राम लखन सीता सहित हृदय बसहु सुर भूप॥''',
    'Forty verses in Awadhi by Goswami Tulsidas, chanted at our temple every Tuesday. After seeking the guru\'s blessing, the poet praises Hanuman as an ocean of wisdom and virtue, Rama\'s messenger and son of the Wind. The verses recall his deeds: showing himself to Sita in a tiny form, burning Lanka, bringing the sanjivani herb to revive Lakshmana, and swallowing the sun as a child. Rama embraces him as dear as Bharata. Hanuman guards Rama\'s door; whoever takes refuge in him is free from fear, illness and trouble. The closing doha asks him, the remover of difficulties, to dwell in our hearts with Rama, Lakshmana and Sita.', lang='hi')

# ---------------- Lalitha / Devi ----------------
add('lalitha-panchakam', '''प्रातः स्मरामि ललितावदनारविन्दं
बिम्बाधरं पृथुलमौक्तिकशोभिनासम्।
आकर्णदीर्घनयनं मणिकुण्डलाढ्यं
मन्दस्मितं मृगमदोज्ज्वलफालदेशम्॥

प्रातर्भजामि ललिताभुजकल्पवल्लीं
रक्ताङ्गुलीयलसदङ्गुलिपल्लवाढ्याम्।
माणिक्यहेमवलयाङ्गदशोभमानां
पुण्ड्रेक्षुचापकुसुमेषुसृणीर्दधानाम्॥

प्रातर्नमामि ललिताचरणारविन्दं
भक्तेष्टदाननिरतं भवसिन्धुपोतम्।
पद्मासनादिसुरनायकपूजनीयं
पद्माङ्कुशध्वजसुदर्शनलाञ्छनाढ्यम्॥

प्रातः स्तुवे परशिवां ललितां भवानीं
त्रय्यन्तवेद्यविभवां करुणानवद्याम्।
विश्वस्य सृष्टिविलयस्थितिहेतुभूतां
विद्येश्वरीं निगमवाङ्मनसातिदूराम्॥

प्रातर्वदामि ललिते तव पुण्यनाम
कामेश्वरीति कमलेति महेश्वरीति।
श्रीशाम्भवीति जगतां जननी परेति
वाग्देवतेति वचसा त्रिपुरेश्वरीति॥

यः श्लोकपञ्चकमिदं ललिताम्बिकायाः
सौभाग्यदं सुललितं पठति प्रभाते।
तस्मै ददाति ललिता झटिति प्रसन्ना
विद्यां श्रियं विमलसौख्यमनन्तकीर्तिम्॥''',
    'Five morning verses to Lalita Devi by Adi Shankaracharya. At dawn the devotee remembers her lotus face, her smile and earrings; worships her arms holding the sugarcane bow, flower arrows and goad; bows to her lotus feet, the boat across the ocean of worldly life; praises her as the cause of creation, preservation and dissolution; and speaks her holy names: Kameshwari, Kamala, Maheshwari, Shambhavi, Mother of the worlds, Tripureshwari. Lalita quickly grants learning, prosperity, happiness and lasting fame to whoever recites them each morning.')
add('sarva-mangala-mangalye', 'सर्वमङ्गलमाङ्गल्ये शिवे सर्वार्थसाधिके।\nशरण्ये त्र्यम्बके गौरि नारायणि नमोऽस्तु ते॥',
    'From the Devi Mahatmya. "O auspiciousness of all that is auspicious, Shiva\'s consort who fulfils every aim, refuge of all, three-eyed Gauri, Narayani, salutations to you."')
add('shulena-pahi-no-devi', 'शूलेन पाहि नो देवि पाहि खड्गेन चाम्बिके।\nघण्टास्वनेन नः पाहि चापज्यानिःस्वनेन च॥',
    'A prayer for protection from the Devi Mahatmya. "Protect us, Devi, with your trident; protect us, Mother, with your sword; protect us with the sound of your bell and the twang of your bowstring."')
add('navarna-mantra', 'ॐ ऐं ह्रीं क्लीं चामुण्डायै विच्चे॥',
    'The nine-syllable mantra of the Divine Mother as Chamunda, central to the Devi Mahatmya and Navratri worship. It invokes Mahasaraswati, Mahalakshmi and Mahakali together. Traditionally it is received from a guru before regular japa.')
add('shami', 'शमी शमयते पापं शमी शत्रुविनाशिनी।\nअर्जुनस्य धनुर्धारी रामस्य प्रियदर्शिनी॥',
    'Chanted at the Shami tree on Vijayadashami. "The Shami tree takes away sin and destroys enemies; it held Arjuna\'s bow and was dear to Rama."')
add('katyayani-mantra', 'कात्यायनि महामाये महायोगिन्यधीश्वरि।\nनन्दगोपसुतं देवि पतिं मे कुरु ते नमः॥',
    'The prayer of the gopis from the Bhagavatam, chanted for a good marriage. "O Katyayani, great Maya, supreme yogini and sovereign, make the son of Nanda my husband. Salutations to you."')

# ---------------- Navagraha ----------------
add('brahma-murari-tripuranatakari', 'ब्रह्मा मुरारिस्त्रिपुरान्तकारी भानुः शशी भूमिसुतो बुधश्च।\nगुरुश्च शुक्रः शनिराहुकेतवः सर्वे ग्रहाः शान्तिकरा भवन्तु॥',
    '"May Brahma, Vishnu and Shiva, and the Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu and Ketu, all the grahas, bring us peace."')
add('nava-graha-stotram', '''जपाकुसुमसङ्काशं काश्यपेयं महाद्युतिम्।
तमोऽरिं सर्वपापघ्नं प्रणतोऽस्मि दिवाकरम्॥

दधिशङ्खतुषाराभं क्षीरोदार्णवसम्भवम्।
नमामि शशिनं सोमं शम्भोर्मुकुटभूषणम्॥

धरणीगर्भसम्भूतं विद्युत्कान्तिसमप्रभम्।
कुमारं शक्तिहस्तं तं मङ्गलं प्रणमाम्यहम्॥

प्रियङ्गुकलिकाश्यामं रूपेणाप्रतिमं बुधम्।
सौम्यं सौम्यगुणोपेतं तं बुधं प्रणमाम्यहम्॥

देवानां च ऋषीणां च गुरुं काञ्चनसन्निभम्।
बुद्धिभूतं त्रिलोकेशं तं नमामि बृहस्पतिम्॥

हिमकुन्दमृणालाभं दैत्यानां परमं गुरुम्।
सर्वशास्त्रप्रवक्तारं भार्गवं प्रणमाम्यहम्॥

नीलाञ्जनसमाभासं रविपुत्रं यमाग्रजम्।
छायामार्तण्डसम्भूतं तं नमामि शनैश्चरम्॥

अर्धकायं महावीर्यं चन्द्रादित्यविमर्दनम्।
सिंहिकागर्भसम्भूतं तं राहुं प्रणमाम्यहम्॥

पलाशपुष्पसङ्काशं तारकाग्रहमस्तकम्।
रौद्रं रौद्रात्मकं घोरं तं केतुं प्रणमाम्यहम्॥

इति व्यासमुखोद्गीतं यः पठेत् सुसमाहितः।
दिवा वा यदि वा रात्रौ विघ्नशान्तिर्भविष्यति॥''',
    'The Navagraha Stotram attributed to Sage Vyasa, one verse for each graha: the Sun, red as the hibiscus, who dispels darkness; the Moon, white as curd and conch, ornament of Shiva\'s crown; Mars, born of the Earth, bright as lightning; Mercury, dark as a priyangu bud and gentle; Jupiter, golden teacher of the gods; Venus, white as snow, teacher of the asuras; Saturn, dark as collyrium, son of the Sun; Rahu, the half-bodied, who eclipses sun and moon; and Ketu, red as the palasha flower. Whoever recites it with a calm mind, by day or night, finds peace from obstacles.')

# ---------------- Dakshinamurthy ----------------
add('om-namah-pranavarthaya', 'ॐ नमः प्रणवार्थाय शुद्धज्ञानैकमूर्तये।\nनिर्मलाय प्रशान्ताय दक्षिणामूर्तये नमः॥',
    '"Salutations to Dakshinamurti, the meaning of Om, the embodiment of pure knowledge, spotless and utterly peaceful."')
add('nidhaye-sarvavidyanam', 'गुरवे सर्वलोकानां भिषजे भवरोगिणाम्।\nनिधये सर्वविद्यानां दक्षिणामूर्तये नमः॥',
    'Chanted by students. "Salutations to Dakshinamurti, teacher of all the worlds, healer of those sick with worldly life, treasure-house of all knowledge."')
add('ishvaro-guru-atmeti', 'ईश्वरो गुरुरात्मेति मूर्तिभेदविभागिने।\nव्योमवद् व्याप्तदेहाय दक्षिणामूर्तये नमः॥',
    '"Salutations to Dakshinamurti, who appears in three forms, as God, as the Guru and as the Self, yet pervades all like space."')
add('mauna-vyakhya', 'मौनव्याख्या प्रकटितपरब्रह्मतत्त्वं युवानं\nवर्षिष्ठान्ते वसदृषिगणैरावृतं ब्रह्मनिष्ठैः।\nआचार्येन्द्रं करकलितचिन्मुद्रमानन्दरूपं\nस्वात्मारामं मुदितवदनं दक्षिणामूर्तिमीडे॥',
    'The meditation verse on Dakshinamurti. "I praise Dakshinamurti, the youthful teacher who reveals the truth of Brahman through silence, surrounded by aged sages steadfast in Brahman; the greatest of teachers, showing the chin mudra of knowledge, whose form is bliss, who delights in the Self, with a joyful face."')

TITLES_LANG = {'sa': 'Sanskrit', 'hi': 'Hindi (Awadhi)'}
