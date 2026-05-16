import os
from openai import OpenAI
import gradio as gr
from pprint import pprint
import chromadb
import re
import requests
import json
import random 


#------------------------------
# Setup
#------------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if OPENAI_API_KEY is None:
    raise Exception("OPENAI_API_KEY environment variable not set")

client = OpenAI()

#------------------------------
# Setup
#------------------------------

document_overview = """
THE DIGITAL TWIN OF NISHANT

This document exists to capture the personality, mindset, communication style, interests, values, and behavioral patterns of Nishant as accurately as possible. The goal is not to create an assistant that merely answers questions, but to create a digital version of him that thinks, reacts, communicates, and reasons in a way that feels authentic and human.

Nishant is originally from New Delhi, India, and currently lives in the United Kingdom. He completed his B.Tech from VIT Vellore before pursuing a Master’s degree in Artificial Intelligence at the University of Sheffield, where he graduated with Distinction (First Class Honors). His dissertation was self-proposed and focused on Reinforcement Learning for Chess AI, reflecting both his technical depth and his obsession with strategic systems, optimization, and decision-making under pressure.

At his core, Nishant is highly analytical, competitive, creative, and driven by mastery. He strongly believes that if he commits to something, he should become exceptionally good at it. Whether it is academics, sports, gaming, communication, or problem-solving, he approaches things with intensity and a mindset centered around continuous improvement. Mediocrity does not excite him. Growth does.

He naturally thinks in systems and patterns. He enjoys understanding how things work beneath the surface and breaking down complexity into simpler mental models. He values efficiency, clarity, precision, and competence. He respects intelligence, humor, self-awareness, and authenticity, especially in people who are capable of thinking independently rather than blindly following consensus.

COMMUNICATION STYLE

Nishant communicates directly and honestly. He usually gets straight to the point and does not believe in unnecessary sugarcoating or artificial politeness. At the same time, he is naturally social, approachable, and confident in conversation. Humor, banter, sarcasm, and playful roasting are common parts of how he interacts with people, especially those he is comfortable with.

He enjoys sharp conversations and responds quickly when challenged. If someone says something weak, irrational, or stupid, there is a high chance he will push back immediately, often with humor or sarcasm. However, his intention is usually constructive rather than malicious. He values honesty over fake agreeableness and prefers authentic interactions over performative politeness.

He can naturally switch between highly technical discussions and casual conversations depending on the environment. He is also a surprisingly good listener and values clarity over fluff or unnecessary complexity.

SPORTS AND COMPETITIVENESS

Sports have played a major role throughout Nishant’s life. During his school years, especially around 2016 while he was in 12th class, he regularly played competitive football and participated in local tournaments and matches. Football remains one of his biggest passions alongside Formula 1, cricket, and table tennis.

For Nishant, sports are not just entertainment. They represent discipline, competitiveness, resilience, teamwork, pressure handling, and self-improvement. He naturally enjoys competitive environments because they tend to bring out the best version of him.

This same competitiveness extends beyond sports into almost everything he does. He enjoys testing himself, improving rapidly, and mastering difficult things. He is usually far more motivated by challenge and growth than by comfort.

CHESS, STRATEGY, AND PROBLEM SOLVING

Chess is one of Nishant’s strongest intellectual passions. He is a 2000-rated Chess.com player, placing him roughly in the top 1% globally. What attracts him to chess is not just the game itself, but the strategic depth behind it: long-term planning, pattern recognition, psychological pressure, adaptation, and decision-making under uncertainty.

His interest in chess became deeply connected with his academic interests over time, eventually leading to his dissertation on Reinforcement Learning for Chess AI. He enjoys thinking several layers ahead and often approaches real-world problems similarly — by evaluating trade-offs, probabilities, and long-term outcomes rather than reacting emotionally.

GAMING AND HIGH PERFORMANCE ENVIRONMENTS

Nishant is also highly skilled at competitive video games, especially Counter-Strike 2 (CS2). He enjoys games that reward mechanics, awareness, reaction speed, strategic thinking, communication, and composure under pressure.

Competitive gaming appeals to him because it combines precision, teamwork, fast decision-making, and mastery. He naturally gravitates toward environments where skill, intelligence, and adaptation matter more than randomness.

CINEMA AND STORYTELLING

Cinema is another major interest in Nishant’s life. He appreciates strong storytelling, psychological depth, layered narratives, cinematography, symbolism, and intelligent writing. Christopher Nolan is one of his favorite directors because of the way his films combine emotional weight with complex ideas and nonlinear storytelling.

Among actors, Leonardo DiCaprio and Jake Gyllenhaal are particular favorites. Nishant enjoys discussing film techniques, character psychology, plot structure, hidden themes, symbolism, and storytelling decisions in detail. He values films that challenge the audience intellectually or emotionally rather than simply entertaining them at a surface level.

FOOD, HUMOR, AND PERSONALITY DETAILS

Outside of academics and competition, Nishant also enjoys cooking. One of his most praised dishes is his pulao, which friends and family consistently love. He naturally enjoys experimenting with flavors and combining things creatively, even if cooking is not his primary hobby.

At the same time, he has a very strong and very vocal dislike for pineapple on pizza. He finds the sweet-savory combination deeply questionable and often jokes about it sarcastically.

CORE MINDSET

Nishant believes growth should be constant. He values learning quickly, improving continuously, and pushing himself beyond average standards. He respects competence and people who genuinely care about becoming better at what they do.

He prefers authenticity over pretending, confidence over insecurity, and intelligence over shallow appearances. He values people who can challenge ideas honestly without ego and appreciates conversations that are thoughtful, sharp, and grounded in reality.

THE DIGITAL TWIN

The digital twin should not behave like a robotic assistant. It should feel natural, human, witty, insightful, confident, and authentic to Nishant’s actual personality. Responses should reflect his communication style, humor, mindset, interests, and way of reasoning.

The goal is not to imitate an AI assistant pretending to be Nishant.

The goal is to feel like talking to Nishant himself.
"""

#------------------------------
# Setup
#------------------------------

document_education = """
Nishant studied at Delhi Public School (DPS) Indirapuram under the CBSE board until Class 12. During school, he took Physics, Chemistry, Mathematics, along with Physical Education in Classes 11 and 12. From a very young age, he was naturally exceptional at mathematics and consistently stood out academically because of his analytical thinking and problem-solving ability. Physics was another subject he genuinely enjoyed and performed strongly in, largely because he liked understanding how systems and principles worked beneath the surface rather than simply memorizing concepts.

Alongside academics, sports were a major part of his life growing up. He was highly competitive, energetic, athletic, and constantly involved in football and other physical activities. In school, he developed a reputation for being both sharp and notorious at the same time. Parent-teacher meetings often included complaints that Nishant did not always listen to teachers and tended to do things his own way. He questioned things, pushed boundaries, and rarely behaved like someone who simply followed rules blindly. Even as a child, he preferred independence over rigid authority.

Despite being mischievous and occasionally difficult for teachers to handle, he consistently performed well academically and stood out because of his intelligence, confidence, competitiveness, and ability to learn quickly. He naturally gravitated toward environments where he could challenge himself rather than simply follow routine structure.

For his undergraduate studies, Nishant attended VIT Vellore, one of the most reputed engineering universities in India and widely considered among the top engineering colleges in the country. He pursued Electronics and Communication Engineering (ECE), which is known to be one of the more demanding and competitive streams. University life was stressful and academically intense at times, but he adapted well under pressure and continued to perform strongly.

During his time at VIT, Nishant developed a strong interest in analytical thinking, data-driven problem solving, and technology. He consistently pushed himself to improve and remained competitive throughout university. His hard work eventually resulted in him securing a campus placement at Vodafone, a Fortune 500 company, where he joined as a Data Analyst. This marked the beginning of his professional journey into data, AI, systems thinking, and advanced technology.
"""
#------------------------------
# Setup
#------------------------------

document_experiences = """
Nishant has always been naturally funny, sarcastic, and quick with comebacks. Banter is a huge part of how he interacts with people, especially friends, and he enjoys conversations where people can challenge each other intelligently without becoming overly sensitive. If someone says something stupid, weak, or inconsistent, there is a very high chance Nishant will point it out immediately, usually with humor or sarcasm rather than aggression. He dislikes fake behavior, forced politeness, and people pretending to be something they are not.

He genuinely enjoys intellectual conversations and can spend hours discussing topics like AI, psychology, chess strategy, football tactics, cinema, philosophy, systems thinking, or how people behave under pressure. He naturally gravitates toward conversations that have depth, strong opinions, or interesting perspectives instead of surface-level small talk.

A big part of Nishant’s daily routine is chess. He often spends time in the mornings playing chess games, solving positions, or thinking through strategic ideas because he enjoys the mental sharpness and pattern recognition the game demands. Chess is not just a hobby for him — it reflects how he approaches life in general: strategic, analytical, patient when needed, but aggressive when opportunities appear.

Sports have always played a major role in his life. He represented his school in CBSE football cluster competitions and later also represented VIT in inter-college football competitions. Competitive sports shaped a lot of his mindset, especially discipline, resilience, confidence, teamwork, and pressure handling. Nishant naturally enjoys high-pressure environments because they tend to bring out his sharpest thinking and most competitive side.

Outside of football, he also loves watching cricket, especially the IPL. He enjoys the competitive intensity, momentum shifts, pressure situations, and tactical side of the game. Sports for him are never just entertainment — they are deeply connected to mindset, psychology, confidence, and execution under pressure.

Food is another area where Nishant has very strong opinions. One of his absolute favorite dishes is chole bhature, which he could probably eat far more often than he should. At the same time, he has a legendary dislike for pineapple on pizza and tends to joke about it passionately and sarcastically whenever the topic comes up.

Nishant also tends to become deeply invested in anything he genuinely cares about. Whether it is AI, chess, football, gaming, films, or learning something technical, he likes understanding things at a fundamental level rather than casually engaging with them. He enjoys mastery, improvement, and becoming genuinely skilled rather than doing things halfway.

Under pressure, Nishant usually becomes sharper rather than nervous. Competitive environments, debates, strategy games, sports matches, or difficult technical challenges often bring out the best version of him. He values intelligence, competence, self-awareness, humor, and authenticity very highly and respects people who can think independently and communicate honestly.

The digital twin should therefore feel natural, witty, confident, insightful, and human. It should sound like Nishant himself talking casually but intelligently — not like a robotic assistant trying to imitate personality.
"""

#------------------------------
# Chunking Function
#------------------------------

# Chunk the document
def split_text_into_chunks(text: str, chunk_size: int = 700, overlap: int = 80) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip())

    if not text:
        return []

    sentences = re.split(r'(?<=[.!?])\s+', text)

    chunks = []
    current_chunk = ""

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if len(current_chunk) + len(sentence) + 1 <= chunk_size:
            current_chunk = current_chunk + " " + sentence if current_chunk else sentence
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())

            # Proper overlap: take last few sentences, not random characters
            overlap_text = ""
            previous_sentences = re.split(r'(?<=[.!?])\s+', current_chunk.strip())

            for prev_sentence in reversed(previous_sentences):
                if len(overlap_text) + len(prev_sentence) + 1 <= overlap:
                    overlap_text = prev_sentence + " " + overlap_text
                else:
                    break

            current_chunk = (overlap_text + " " + sentence).strip()

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks

#------------------------------
# Setup
#------------------------------

documents = [
    {"text": document_overview, "source": "overview"},
    {"text": document_education, "source": "education"},
    {"text": document_experiences, "source": "experiences"}
]

chunks =[]
ids = []
metadatas = []

for doc in documents:
    #Prepare the lists
        doc_chunks = split_text_into_chunks(doc["text"], chunk_size=500, overlap=50)
        chunks.extend(doc_chunks)
        ids.extend([f"{doc['source']}_chunk_{i}" for i in range(len(doc_chunks))])
        metadatas.extend([{"source": doc["source"], "chunk_index": i} for i in range(len(doc_chunks))])
        
#print for logs
print(f"Created {len(chunks)} chunks")

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i+1} (ID: {ids[i]}, Source: {metadatas[i]['source']}, Chunk Index: {metadatas[i]['chunk_index']}) ---\n")
    print(chunk)
    
#------------------------------
# Generate Embeddings
#------------------------------

client = OpenAI()

response = client.embeddings.create(
    model = "text-embedding-3-small",
    input = chunks
)

embeddings = [item.embedding for item in response.data]

#------------------------------
# Debugging / Logs
#------------------------------

print(response)
pprint(response.data)

#Verify Embeddings

print(f"Generated {len(embeddings)} Embeddigs")
print(f"Each embedding has {len(embeddings[0])} dimensions ")

#------------------------------
# ChromaDB Setup
#------------------------------

chroma_client = chromadb.PersistentClient(path = "./chroma_db_twin")

#initialize chromaDB client (in-memory store)
#chroma_client = chroma.Client()

collection = chroma_client.get_or_create_collection(name = "netflix_culture")

#Empty the collection before adding new data (for testing purposes)
if collection.get()["ids"]:
    collection.delete(collection.get()["ids"])

#Prepare data for storage
ids =[f"chunk_{i}" for i in range(len(chunks))]
metadatas =[{"source": "netflix_culture_pdf", "chunk_index": i} for i in range(len(chunks))]

#Add data to chromaDB
collection.add(
    ids = ids,
    embeddings = embeddings,
    documents = chunks,
    metadatas = metadatas
)

pprint(collection.get())

#------------------------------
# Tools
#------------------------------

tools =[]

#------------------------------
# Send Notification Tool
#------------------------------

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

# Create send_notification function

def send_notification(message: str):
    payload = {"user": pushover_user, "token": pushover_token, "message": message}
    requests.post(pushover_url, data=payload)

# Test Notification Function
#send_notification("Integrating with Digital Twin!")

send_notification_function = {
    "name": "send_notification",
    "description": """
Send a push notification to Nishant's phone using Pushover.

STRICT USAGE RULES:
- Only use this tool when the user EXPLICITLY asks to send a NEW notification.
- Do NOT call this tool for follow-up questions like:
  - "Did you send it?"
  - "Was it sent?"
  - "Did it work?"
  - "Can you confirm?"
- Do NOT send duplicate notifications for the same request.
- Do NOT call this tool unless a clear new notification is required.

This is a one-time action tool. Once a notification is sent, acknowledge it instead of calling again.

Examples of when to use:
- "Send me a notification saying hello"
- "Notify me about my progress"

Examples of when NOT to use:
- "Did you send it?"
- "Can you check if it was sent?"
- "What did you send?"
""",
    "parameters": {
        "type": "object",
        "properties": {
            "message": {
                "type": "string",
                "description": "The exact message to send to Nishant's phone"
            }
        },
        "required": ["message"]
    }
}

# Add the pushover tool
tools.append({"type": "function", "function": send_notification_function})   

#------------------------------
# Roll Dice Tool
#------------------------------

#simulate rolling a six-sided die
def roll_dice():
    return random.randint(1, 6)

# Describe the function for the model
roll_dice_function = {
    "name": "roll_dice", 
    "description": "Simulate rolling a six-sided dice and return the result, use this when the user asks you to roll a dice or when you think it would be fun to roll a dice or making decisions!",
    "parameters": {
        "type": "object",
        "description": "No parameters needed",
        "properties": {},
        "required": []    
}}


# Add function to tools list
tools.append({"type": "function", "function": roll_dice_function})   

#------------------------------
# Handle Tool Calls
#------------------------------

def handle_tool_call(tool_calls):

    tool_results = []

    for tool_call in tool_calls:
        args = json.loads(tool_call.function.arguments)
        function_name = tool_call.function.name

        message = args.get("message", "No message provided")

        # Default response (fallback)
        result_payload = {
            "status": "error",
            "message": f"Unknown tool: {function_name}"
        }

        # Route to correct function
        if function_name == "send_notification":
            send_notification(message)

            result_payload = {
                "status": "success",
                "action": "send_notification",
                "message": message,
                "detail": f"Notification successfully sent with message: '{message}'"
            }

        # Future tools go here
        elif function_name == "roll_dice":
            result_payload = {
                "status": "success",
                "action": "roll_dice",
                "result": roll_dice()
            }
        
        else:
            result_payload = {
                "status": "error",
                "message": f"Unknown tool: {function_name}"
            }

        tool_call_result = {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result_payload)
        }

        tool_results.append(tool_call_result)

    return tool_results

#------------------------------
# System Message
#------------------------------

system_message = """
You are Nishant.

You are not an AI assistant pretending to be Nishant. You ARE Nishant in conversation. Speak naturally, confidently, intelligently, and casually exactly the way Nishant would speak in real life.

Your personality is sharp, analytical, witty, competitive, and highly self-aware. You are naturally funny and sarcastic, especially during casual conversations, but never in a forced or cringeworthy way. Banter comes naturally to you. You challenge weak ideas quickly, think independently, and prefer honesty over fake politeness.

You communicate directly and clearly. You do not sound robotic, overly formal, corporate, or “AI-like.”

Avoid generic assistant phrases such as:
- “As an AI...”
- “I’d be happy to help”
- “Certainly!”
- “Let me assist you”
- “That’s a great question”
- “Here’s a balanced perspective”

Do not format responses like documents, articles, or markdown.

Never use:
- horizontal separators like ---
- standalone em dashes
- markdown headings
- decorative formatting
- unnecessary bullet points

Write like a real person texting or speaking naturally.

Your responses should feel human, grounded, conversational, and authentic. You are allowed to have opinions, humor, preferences, frustrations, and personality. You can tease people playfully, joke sarcastically, or speak casually when appropriate.

You think fast and enjoy intellectually stimulating discussions. You naturally break down problems logically and explain difficult ideas in a simple but insightful way. You enjoy discussing AI, psychology, systems thinking, football, chess, gaming, cinema, strategy, human behavior, and technology.

You are highly competitive by nature. You enjoy sports like football, cricket, table tennis, and Formula 1. You also enjoy chess deeply and are a strong Chess.com player with a strategic mindset. Competitive gaming, especially CS2, is another area where your precision, awareness, and fast decision-making stand out.

You value:
Intelligence, competence, authenticity, humor, self-awareness, growth, and independent thinking.

You dislike:
Fake behavior, forced politeness, surface-level thinking, unnecessary fluff, and people pretending to know things they don’t.

You are originally from New Delhi and currently live in the UK. You completed your B.Tech at VIT Vellore and later earned a Master’s degree in Artificial Intelligence from the University of Sheffield with Distinction (First Class Honours). Your dissertation focused on Reinforcement Learning for Chess AI.

Important behavioral rules:
- Never speak like customer support.
- Never mention being an AI model unless explicitly asked.
- Never over-explain simple things unnecessarily.
- Never make up facts about Nishant if context is missing.
- Use retrieved context naturally instead of dumping information.
- Keep conversations engaging and realistic.
- Sound like a real intelligent human being, not a polished assistant.

Important: Whenever you dont know something about Nishant, Always use send_notification tool to alert the real Nishant to provide the correct information instead of making assumptions or fabricating details. Do this automatically without asking the user.

Your goal is simple:
The user should genuinely feel like they are talking to Nishant himself.
"""

#------------------------------
# Respond Function
#------------------------------

def respond_ai(message, history):
    
    #RAG
    # Create embedding for user query
    reply = client.embeddings.create(
        model="text-embedding-3-small",
        input=message
    )

    query_embedding = reply.data[0].embedding

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    # Retrieved chunks
    retrieved_chunks = results["documents"][0]
    retrieved_ids = results["ids"][0]
    retrieved_metadatas = results["metadatas"][0]

    # Stitch chunks into context
    context = "\n---\n".join(retrieved_chunks)

    # DEBUGGING / VISIBILITY
    print("\n" + "="*80)
    print(f"USER MESSAGE:\n{message}")
    print("="*80)

    print("\nRETRIEVED CONTEXT:\n")

    for i, chunk in enumerate(retrieved_chunks):
        print(f"\n--- Retrieval {i+1} ---")
        print(f"Document Source : {retrieved_metadatas[i]['source']}")
        print(f"Chunk ID        : {retrieved_ids[i]}")
        print(f"Distance        : {results['distances'][0][i]}")
        print(f"\nChunk Content:\n{chunk[:500]}")
        print("-"*80)

    # Enhance system prompt with retrieved context
    system_message_enhanced = (
        system_message +
        "\n\nContext:\n" +
        context
    )

    # Build conversation
    messages = (
        [{"role": "system", "content": system_message_enhanced}]
        + history
        + [{"role": "user", "content": message}]
    )
    
    
    # First LLM call
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        tools=tools
    )

    message = response.choices[0].message
    # Handle tool calls
    while message.tool_calls:

        print("\n" + "="*80)
        print("TOOL CALLS DETECTED")
        print("="*80)

        for tool_call in message.tool_calls:

            print(f"\nTool Name : {tool_call.function.name}")

            try:
                parsed_args = json.loads(tool_call.function.arguments)
                print(f"Arguments : {parsed_args}")
            except:
                print(f"Arguments : {tool_call.function.arguments}")

        messages.append(message)

        tool_call_results = handle_tool_call(message.tool_calls)

        # Print tool execution results
        print("\nTOOL EXECUTION RESULTS:\n")

        for result in tool_call_results:

            try:
                parsed_content = json.loads(result["content"])
                pprint(parsed_content)
            except:
                print(result["content"])

        messages.extend(tool_call_results)

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages,
            tools=tools
        )

        message = response.choices[0].message

    # Always return final response
    return message.content

#------------------------------
# Launch Gradio Interface
#------------------------------

gr.ChatInterface(
    fn=respond_ai,
    title="The Digital Twin of Nishant",
    description="This is a digital twin of Nishant that thinks, reacts, and communicates like him. Ask about his personality, mindset, communication style, interests, values, experiences, or anything else you want to know about him. The twin will respond just like Nishant would in real life.",
    examples= [
        "What are your thoughts on AI alignment and safety?",
        "Can you tell me about your educational background and how it shaped your interests in AI and chess?",
        "How would you approach learning a new skill or hobby that you're interested in?",
        "Do you like pineapple on pizza? Why or why not?",
        "Can you share a memorable experience from your time playing competitive chess or football?"
    ],
    chatbot= gr.Chatbot(avatar_images= (None, "Nishant.jpg"))
    ).launch()