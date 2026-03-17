from flask import Flask, request, redirect, url_for, session, render_template
import re

app = Flask(__name__)
app.secret_key = "edu_secret_key_2026"


# ============================================================
#                     QUIZ QUESTIONS
# ============================================================

# Session 1: 10 VERY EASY questions
easy_questions = [
    ("is / my / name / John", "my name is john"),
    ("she / is / happy", "she is happy"),
    ("I / like / apples", "i like apples"),
    ("the / cat / is / big", "the cat is big"),
    ("we / are / friends", "we are friends"),
    ("he / runs / fast", "he runs fast"),
    ("this / is / a / ball", "this is a ball"),
    ("I / am / good", "i am good"),
    ("the / sun / is / hot", "the sun is hot"),
    ("birds / can / fly", "birds can fly"),
]

# Session 2: 20 VERY HARD questions
hard_questions = [
    ("despite / challenges / she / succeeded / the", "despite the challenges she succeeded"),
    ("curriculum / the / revised / been / has / recently", "the curriculum has been revised recently"),
    ("knowledge / without / boundaries / knows / no", "knowledge knows no boundaries without"),
    ("perseverance / key / success / the / to / is", "perseverance is the key to success"),
    ("children / encouraged / should / to / read / be / daily", "children should be encouraged to read daily"),
    ("beautiful / garden / flowers / the / has / many", "the beautiful garden has many flowers"),
    ("teacher / explained / the / concept / clearly / the", "the teacher explained the concept clearly"),
    ("always / should / we / respect / our / elders", "we should always respect our elders"),
    ("discipline / helps / achieve / us / our / goals", "discipline helps us achieve our goals"),
    ("mountains / covered / the / with / are / snow", "the mountains are covered with snow"),
    ("regularly / exercise / keeps / healthy / us", "exercise regularly keeps us healthy"),
    ("important / very / education / is / for / everyone", "education is very important for everyone"),
    ("scientist / the / discovered / a / new / element", "the scientist discovered a new element"),
    ("students / hard / the / worked / very / exam / for", "the students worked very hard for exam"),
    ("ocean / deep / the / is / very / and / wide", "the ocean is very deep and wide"),
    ("library / books / the / has / thousands / of", "the library has thousands of books"),
    ("practice / consistent / leads / to / improvement", "consistent practice leads to improvement"),
    ("technology / rapidly / is / advancing / very", "technology is advancing very rapidly"),
    ("courage / takes / it / to / speak / the / truth", "it takes courage to speak the truth"),
    ("friendship / built / is / trust / on / and / love", "friendship is built on trust and love"),
]

# Session 3: 30 HARD questions
medium_hard_questions = [
    ("morning / the / fresh / air / is / in", "the air is fresh in morning"),
    ("river / the / flows / the / through / city", "the river flows through the city"),
    ("wrote / she / beautiful / a / poem / yesterday", "she wrote a beautiful poem yesterday"),
    ("helping / others / brings / joy / great", "helping others brings great joy"),
    ("stars / the / shine / bright / at / night", "the stars shine bright at night"),
    ("hard / work / always / off / pays", "hard work always pays off"),
    ("mother / cooked / my / meal / delicious / a", "my mother cooked a delicious meal"),
    ("opened / the / door / slowly / he", "he opened the door slowly"),
    ("rain / the / stopped / finally / has", "the rain has finally stopped"),
    ("quickly / the / rabbit / ran / away", "the rabbit ran away quickly"),
    ("football / the / boys / played / evening / in", "the boys played football in evening"),
    ("garden / flowers / beautiful / the / grew / in", "beautiful flowers grew in the garden"),
    ("sang / she / song / a / sweetly / very", "she sang a song very sweetly"),
    ("train / the / arrived / late / station / at", "the train arrived late at station"),
    ("together / family / the / dinner / had", "the family had dinner together"),
    ("painted / artist / the / sunset / a / beautiful", "the artist painted a beautiful sunset"),
    ("climbed / children / the / tree / tall / the", "the children climbed the tall tree"),
    ("market / went / she / to / the / early", "she went to the market early"),
    ("played / piano / he / the / beautifully", "he played the piano beautifully"),
    ("swimming / enjoys / in / she / the / pool", "she enjoys swimming in the pool"),
    ("baked / grandmother / cookies / my / delicious", "my grandmother baked delicious cookies"),
    ("homework / finished / his / he / quickly", "he finished his homework quickly"),
    ("sleeping / the / cat / is / on / sofa", "the cat is sleeping on sofa"),
    ("built / they / sandcastle / a / big / very", "they built a very big sandcastle"),
    ("reading / loves / stories / she / adventure", "she loves reading adventure stories"),
    ("washed / father / car / the / my / morning", "my father washed the car morning"),
    ("kite / flying / the / is / high / sky / in", "the kite is flying high in sky"),
    ("rainbow / appeared / beautiful / a / after / rain", "a beautiful rainbow appeared after rain"),
    ("planted / we / trees / many / in / park / the", "we planted many trees in the park"),
    ("laughed / everyone / at / the / funny / joke", "everyone laughed at the funny joke"),
]


# ============================================================
#                  GRAMMAR CORRECTION RULES
# ============================================================

def fix_grammar(text):
    """Apply rule-based grammar corrections."""
    original = text
    corrected = text.strip()

    if not corrected:
        return corrected, False

    # --- Subject-Verb Agreement Rules ---
    replacements = [
        # "I" rules
        (r'\bI\s+is\b', 'I am'),
        (r'\bI\s+are\b', 'I am'),
        (r'\bI\s+has\b', 'I have'),
        (r'\bI\s+goes\b', 'I go'),
        (r'\bI\s+does\b', 'I do'),
        (r'\bI\s+runs\b', 'I run'),
        (r'\bI\s+plays\b', 'I play'),
        (r'\bI\s+likes\b', 'I like'),
        (r'\bI\s+wants\b', 'I want'),
        (r'\bI\s+eats\b', 'I eat'),
        (r'\bI\s+drinks\b', 'I drink'),
        (r'\bI\s+reads\b', 'I read'),
        (r'\bI\s+writes\b', 'I write'),
        (r'\bI\s+walks\b', 'I walk'),
        (r'\bI\s+talks\b', 'I talk'),
        (r'\bI\s+makes\b', 'I make'),
        (r'\bI\s+takes\b', 'I take'),
        (r'\bI\s+comes\b', 'I come'),

        # "He/She/It" rules (singular third person)
        (r'\b(he|she|it)\s+are\b', r'\1 is'),
        (r'\b(he|she|it)\s+have\b', r'\1 has'),
        (r'\b(he|she|it)\s+go\b', r'\1 goes'),
        (r'\b(he|she|it)\s+do\b', r'\1 does'),
        (r'\b(he|she|it)\s+run\b', r'\1 runs'),
        (r'\b(he|she|it)\s+play\b', r'\1 plays'),
        (r'\b(he|she|it)\s+like\b', r'\1 likes'),
        (r'\b(he|she|it)\s+want\b', r'\1 wants'),
        (r'\b(he|she|it)\s+eat\b', r'\1 eats'),
        (r'\b(he|she|it)\s+drink\b', r'\1 drinks'),
        (r'\b(he|she|it)\s+read\b', r'\1 reads'),
        (r'\b(he|she|it)\s+write\b', r'\1 writes'),
        (r'\b(he|she|it)\s+walk\b', r'\1 walks'),
        (r'\b(he|she|it)\s+talk\b', r'\1 talks'),
        (r'\b(he|she|it)\s+make\b', r'\1 makes'),
        (r'\b(he|she|it)\s+take\b', r'\1 takes'),
        (r'\b(he|she|it)\s+come\b', r'\1 comes'),
        (r'\b(he|she|it)\s+am\b', r'\1 is'),

        # "They/We/You" rules (plural)
        (r'\b(they|we|you)\s+is\b', r'\1 are'),
        (r'\b(they|we|you)\s+has\b', r'\1 have'),
        (r'\b(they|we|you)\s+goes\b', r'\1 go'),
        (r'\b(they|we|you)\s+does\b', r'\1 do'),
        (r'\b(they|we|you)\s+runs\b', r'\1 run'),
        (r'\b(they|we|you)\s+plays\b', r'\1 play'),
        (r'\b(they|we|you)\s+am\b', r'\1 are'),

        # Common tense errors
        (r'\bdid\s+went\b', 'went'),
        (r'\bdid\s+came\b', 'came'),
        (r'\bdid\s+saw\b', 'saw'),
        (r'\bdoes\s+not\s+has\b', 'does not have'),
        (r'\bdo\s+not\s+has\b', 'do not have'),
        (r'\bcan\s+goes\b', 'can go'),
        (r'\bcan\s+runs\b', 'can run'),
        (r'\bcan\s+plays\b', 'can play'),
        (r'\bwill\s+goes\b', 'will go'),
        (r'\bwill\s+runs\b', 'will run'),
        (r'\bshould\s+goes\b', 'should go'),
        (r'\bmust\s+goes\b', 'must go'),

        # Double negatives
        (r"\bdon't\s+never\b", "never"),
        (r"\bdon't\s+nothing\b", "don't do anything"),

        # Common mistakes
        (r'\btheir\s+is\b', 'there is'),
        (r'\byour\s+welcome\b', "you're welcome"),
        (r'\bits\s+a\s+beautiful\b', "it's a beautiful"),
        (r'\bme\s+and\s+him\b', 'he and I'),
        (r'\bgoed\b', 'went'),
        (r'\brunned\b', 'ran'),
        (r'\bbringed\b', 'brought'),
        (r'\bteached\b', 'taught'),
        (r'\bcatched\b', 'caught'),
        (r'\bbuyed\b', 'bought'),
        (r'\bthinked\b', 'thought'),
    ]

    for pattern, replacement in replacements:
        corrected = re.sub(pattern, replacement, corrected, flags=re.IGNORECASE)

    # --- Smart Article Correction (a/an) ---
    # Words starting with vowel letters but consonant sounds
    an_exceptions = {'unique', 'university', 'uniform', 'union', 'unit', 'united',
                     'universal', 'useful', 'used', 'usual', 'usually', 'user',
                     'one', 'once', 'european', 'unicorn', 'utensil'}
    # Words starting with consonant letters but vowel sounds
    a_exceptions = {'hour', 'honest', 'honour', 'honor', 'heir', 'herb',
                    'homage', 'honestly', 'hourly', 'honorary'}

    def fix_article(match):
        article = match.group(1).lower()
        word = match.group(2).lower()
        original_word = match.group(2)
        if article == 'a' and word[0] in 'aeiou' and word not in an_exceptions:
            return f'an {original_word}'
        elif article == 'an' and (word[0] not in 'aeiou' or word in an_exceptions):
            if word in a_exceptions:
                return f'an {original_word}'
            if word[0] not in 'aeiou':
                return f'a {original_word}'
        return match.group(0)

    corrected = re.sub(r'\b(a|an)\s+(\w+)', fix_article, corrected, flags=re.IGNORECASE)

    # Preserve "I" as uppercase (only standalone "i")
    corrected = re.sub(r'(?<![a-zA-Z])i(?![a-zA-Z])', 'I', corrected)

    # Capitalize first letter
    if corrected and corrected[0].islower():
        corrected = corrected[0].upper() + corrected[1:]

    # Add period if sentence doesn't end with punctuation
    if corrected and corrected[-1] not in '.!?':
        corrected = corrected + '.'

    changed = corrected.lower().replace('.', '').strip() != original.lower().replace('.', '').strip()
    return corrected, changed


# ============================================================
#                     AI CHAT KNOWLEDGE BASE
# ============================================================

chat_responses = {
    "grammar": "Grammar is the set of rules that govern how words are used in a language. The main parts include: **Nouns** (naming words), **Verbs** (action words), **Adjectives** (describing words), **Adverbs** (describe verbs), **Pronouns** (replace nouns), **Prepositions** (show relationships), **Conjunctions** (join words/sentences), and **Interjections** (express emotions).",
    "tense": "There are **3 main tenses** in English:\n\n1️⃣ **Past Tense** - talks about things that already happened (e.g., 'I played')\n2️⃣ **Present Tense** - talks about things happening now (e.g., 'I play')\n3️⃣ **Future Tense** - talks about things that will happen (e.g., 'I will play')\n\nEach has 4 forms: Simple, Continuous, Perfect, and Perfect Continuous.",
    "noun": "A **Noun** is a word that names a person, place, thing, or idea.\n\n📌 Examples:\n- Person: teacher, girl, Ram\n- Place: school, park, India\n- Thing: book, table, pen\n- Idea: happiness, courage, freedom\n\nTypes: Common, Proper, Collective, Abstract, Material nouns.",
    "verb": "A **Verb** is an action word or a state of being.\n\n📌 Examples:\n- Action: run, jump, eat, write\n- State: is, am, are, was, were\n- Helping: can, could, shall, should, will, would, may, might, must\n\n💡 Every sentence must have at least one verb!",
    "adjective": "An **Adjective** is a word that describes a noun.\n\n📌 Examples:\n- The **tall** building\n- A **beautiful** flower\n- The **red** car\n\nTypes: Descriptive (big, small), Quantitative (some, many), Demonstrative (this, that), Possessive (my, your).",
    "adverb": "An **Adverb** describes a verb, adjective, or another adverb.\n\n📌 Examples:\n- She runs **quickly** (how?)\n- He arrived **yesterday** (when?)\n- They live **here** (where?)\n- She is **very** smart (how much?)\n\n💡 Many adverbs end in '-ly'!",
    "pronoun": "A **Pronoun** is a word used in place of a noun.\n\n📌 Examples:\n- I, you, he, she, it, we, they\n- me, him, her, us, them\n- my, your, his, her, its, our, their\n\n💡 'Ram is a good boy. **He** studies well.' Here 'He' is a pronoun replacing 'Ram'.",
    "preposition": "A **Preposition** shows the relationship between a noun and other words.\n\n📌 Examples:\n- The book is **on** the table\n- She sat **under** the tree\n- He went **to** school\n- The cat jumped **over** the wall\n\nCommon prepositions: in, on, at, to, for, with, by, from, about, between.",
    "sentence": "A **Sentence** is a group of words that makes complete sense.\n\n📌 Parts of a sentence:\n1. **Subject** - who/what the sentence is about\n2. **Predicate** - what the subject does\n\nExample: 'The cat (subject) sat on the mat (predicate).'\n\nTypes: Declarative, Interrogative, Imperative, Exclamatory.",
    "punctuation": "**Punctuation** marks help make writing clear.\n\n📌 Common marks:\n- **Period (.)** - ends a statement\n- **Question mark (?)** - ends a question\n- **Exclamation mark (!)** - shows strong feeling\n- **Comma (,)** - separates items or pauses\n- **Apostrophe (')** - shows possession or contraction\n- **Quotation marks (\"\")** - show speech",
    "vowel": "**Vowels** are the letters A, E, I, O, U. All other letters are **consonants**.\n\n💡 Every word needs at least one vowel sound!\n📌 'a' is used before consonant sounds: a cat, a dog\n📌 'an' is used before vowel sounds: an apple, an egg",
    "article": "**Articles** are small words used before nouns.\n\n📌 Types:\n- **Definite** (the) - refers to a specific thing: 'the book on the table'\n- **Indefinite** (a, an) - refers to any one thing: 'a book', 'an apple'\n\n💡 Use **'a'** before consonant sounds, **'an'** before vowel sounds.",
    "conjunction": "A **Conjunction** joins words, phrases, or sentences.\n\n📌 Common conjunctions:\n- **and** - adds information: 'I like tea **and** coffee'\n- **but** - shows contrast: 'She is small **but** brave'\n- **or** - gives a choice: 'Tea **or** coffee?'\n- **because** - gives reason: 'I stayed home **because** it rained'\n- **so** - shows result: 'It rained, **so** I took an umbrella'",
    "vocabulary": "Here are some tips to improve your **vocabulary**:\n\n1️⃣ Read books, newspapers, and stories every day\n2️⃣ Learn 5 new words daily and use them in sentences\n3️⃣ Play word games like Scrabble or crossword puzzles\n4️⃣ Keep a vocabulary notebook\n5️⃣ Watch English movies with subtitles\n\n💡 The more you read, the more words you learn!",
    "spelling": "Tips to improve **spelling**:\n\n1️⃣ Break words into syllables: beau-ti-ful\n2️⃣ Use mnemonics: 'Big Elephants Can Always Understand Small Elephants' = BECAUSE\n3️⃣ Practice writing words multiple times\n4️⃣ Read regularly - your brain remembers word patterns\n5️⃣ Use the 'look, cover, write, check' method",
    "subject": "The **Subject** is who or what a sentence is about.\n\n📌 Examples:\n- **The dog** barks loudly.\n- **She** is reading a book.\n- **My friends and I** went to the park.\n\n💡 To find the subject, ask 'Who?' or 'What?' before the verb.\n'Who barks loudly?' → 'The dog' (subject)",
    "predicate": "The **Predicate** tells what the subject does or is.\n\n📌 Examples:\n- The dog **barks loudly**.\n- She **is reading a book**.\n- We **went to the park yesterday**.\n\n💡 The predicate always contains the verb and tells something about the subject.",
    "hello": "Hello! 👋 Welcome to the AI Learning Assistant! I'm here to help you with English grammar, vocabulary, and language questions. Just ask me anything about grammar, tenses, nouns, verbs, or any other topic!",
    "hi": "Hi there! 😊 I'm your friendly English learning assistant. Feel free to ask me about grammar rules, parts of speech, tenses, vocabulary tips, or anything else about English!",
    "help": "I can help you with many English topics! Try asking about:\n\n📚 **Grammar** - rules of English language\n📝 **Tense** - past, present, future\n🔤 **Parts of Speech** - noun, verb, adjective, adverb, pronoun, preposition, conjunction\n✏️ **Sentence** - structure and types\n📖 **Vocabulary** - tips to learn new words\n🔡 **Spelling** - tips to spell correctly\n❓ **Punctuation** - how to use marks correctly",
    "thank": "You're welcome! 😊 Keep learning and never stop asking questions. Remember, every great learner was once a beginner! 🌟",
    "what is english": "**English** is a global language spoken by over 1.5 billion people worldwide. It's the language of science, technology, aviation, and international communication.\n\n💡 Learning English well gives you:\n- Better career opportunities\n- Access to global knowledge\n- Ability to communicate worldwide\n- Confidence in expression",
}

def get_chat_response(question):
    """Match user question to knowledge base and return response."""
    q = question.lower().strip()

    for keyword, response in chat_responses.items():
        if keyword in q:
            return response

    return "That's a great question! 🤔 I'm focused on English grammar and language topics right now. Try asking me about:\n\n• Grammar rules\n• Tenses (past, present, future)\n• Parts of speech (noun, verb, adjective...)\n• Sentence structure\n• Vocabulary tips\n• Spelling tips\n• Punctuation\n\nI'd love to help you learn! 📚"


# ============================================================
#                        ROUTES
# ============================================================

# ---- LOGIN PAGE ----
@app.route("/", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not email:
            error = "⚠️ Please provide both your name and email to continue!"
        else:
            session["name"] = name
            session["email"] = email
            return redirect("/dashboard")

    return render_template("login.html", error=error)


# ---- DASHBOARD ----
@app.route("/dashboard")
def dashboard():
    name = session.get("name", "Learner")
    return render_template("dashboard.html", name=name)


# ---- GRAMMAR CHECKER ----
@app.route("/grammar", methods=["GET", "POST"])
def grammar():
    result = ""
    original = ""
    status = ""

    if request.method == "POST":
        original = request.form.get("text", "").strip()
        if original:
            corrected, changed = fix_grammar(original)
            if changed:
                status = "corrected"
                result = corrected
            else:
                status = "correct"
                result = corrected
        else:
            status = "empty"

    return render_template("grammar.html", result=result, original=original, status=status)


# ---- AI CHAT ----
@app.route("/chat", methods=["GET", "POST"])
def chat():
    answer = ""
    question = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            answer = get_chat_response(question)

    return render_template("chat.html", answer=answer, question=question)


# ---- START QUIZ ----
@app.route("/quiz")
def quiz():
    session["level"] = 1
    session["qno"] = 0
    session["s1"] = 0
    session["s2"] = 0
    session["s3"] = 0
    return redirect("/question")


# ---- QUESTION PAGE ----
@app.route("/question", methods=["GET", "POST"])
def question():
    level = session.get("level", 1)
    qno = session.get("qno", 0)

    if level == 1:
        questions = easy_questions
        total = 10
    elif level == 2:
        questions = hard_questions
        total = 20
    else:
        questions = medium_hard_questions
        total = 30

    if request.method == "POST":
        ans = request.form.get("answer", "").lower().strip()
        correct_ans = questions[qno][1]

        if ans == correct_ans:
            if level == 1:
                session["s1"] = session.get("s1", 0) + 1
            elif level == 2:
                session["s2"] = session.get("s2", 0) + 1
            else:
                session["s3"] = session.get("s3", 0) + 1

        session["qno"] = qno + 1
        qno = session["qno"]

    if qno >= total:
        if level == 1:
            session["level"] = 2
            session["qno"] = 0
            return redirect("/result1")
        elif level == 2:
            session["level"] = 3
            session["qno"] = 0
            return redirect("/result2")
        else:
            return redirect("/final")

    jumbled = questions[qno][0]
    progress = int((qno / total) * 100)

    return render_template("quiz.html", level=level, qno=qno, total=total,
                           jumbled=jumbled, progress=progress)


# ---- SESSION 1 RESULT ----
@app.route("/result1")
def result1():
    score = session.get("s1", 0)
    total = 10
    pct = (score / total) * 100

    if pct == 100:
        grade, emoji = "O", "🏆"
        message = "🌟 Amazing! You're a GRAMMAR SUPERSTAR! Perfect score! Keep shining bright! 🌟✨🎉"
    elif pct >= 80:
        grade, emoji = "A+", "🌟"
        message = "💪 Excellent work! You're almost perfect! Just a little more practice! 🌈📚"
    elif pct >= 60:
        grade, emoji = "A", "⭐"
        message = "👏 Great effort! You're learning fast and doing well! Keep it up! 📖"
    elif pct >= 40:
        grade, emoji = "B", "📘"
        message = "👍 Good try! Practice makes perfect — keep working on your grammar! 💪"
    else:
        grade, emoji = "C", "🌱"
        message = "🚀 Don't worry! Every expert was once a beginner. Keep trying and you'll improve! 💖🌱"

    return render_template("result.html", session_num=1, score=score, total=total,
                           grade=grade, message=message, emoji=emoji, next_url="/question")


# ---- SESSION 2 RESULT ----
@app.route("/result2")
def result2():
    score = session.get("s2", 0)
    total = 20
    pct = (score / total) * 100

    if pct == 100:
        grade, emoji = "O", "🏆"
        message = "🌟 OUTSTANDING! You conquered the hardest questions! True champion! 🏅🎊✨"
    elif pct >= 80:
        grade, emoji = "A+", "🌟"
        message = "💪 Excellent! You handled those tough questions brilliantly! 🌟📖"
    elif pct >= 60:
        grade, emoji = "A", "⭐"
        message = "👏 Fantastic work! You're doing great with the hard questions! Keep going! 📖"
    elif pct >= 40:
        grade, emoji = "B", "📘"
        message = "👍 Good effort on the tough section! More practice will get you there! 💪"
    else:
        grade, emoji = "C", "🌱"
        message = "🚀 Those were really tough! Keep practicing and you'll crack them next time! 💖🔥"

    return render_template("result.html", session_num=2, score=score, total=total,
                           grade=grade, message=message, emoji=emoji, next_url="/question")


# ---- FINAL RESULT ----
@app.route("/final")
def final():
    s1 = session.get("s1", 0)
    s2 = session.get("s2", 0)
    s3 = session.get("s3", 0)
    total = s1 + s2 + s3
    max_total = 10 + 20 + 30

    # Grade for session 3
    pct3 = (s3 / 30) * 100
    if pct3 == 100:
        g3 = "O"
        m3 = "🌟 Perfect score in Session 3! Absolutely brilliant!"
    elif pct3 >= 80:
        g3 = "A+"
        m3 = "💪 Excellent in Session 3! Nearly perfect!"
    elif pct3 >= 60:
        g3 = "A"
        m3 = "👏 Great job in Session 3! Handled the hard questions well!"
    elif pct3 >= 40:
        g3 = "B"
        m3 = "👍 Good effort in Session 3! Keep practicing!"
    else:
        g3 = "C"
        m3 = "🚀 Session 3 was tough but you tried your best! Keep going!"

    # Overall grade and message
    overall_pct = (total / max_total) * 100
    if overall_pct >= 90:
        overall = "🎉🏆 You are an ENGLISH CHAMPION! Outstanding performance! 🏆🎉"
    elif overall_pct >= 70:
        overall = "🌟 Wonderful performance! You're making amazing progress! 🌟"
    elif overall_pct >= 50:
        overall = "👏 Good work! You're on the right track. Keep practicing! 💪"
    else:
        overall = "💖 Great courage completing all sessions! Learning is a journey — keep practicing! 💖"

    return render_template("final.html", s1=s1, s2=s2, s3=s3, total=total,
                           max_total=max_total, g3=g3, m3=m3, overall=overall)


# ---- LOGOUT ----
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# ============================================================
if __name__ == "__main__":
    app.run(debug=True)