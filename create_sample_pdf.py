from fpdf import FPDF

def make_pdf(title, sections, output_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(5)
    for heading, body in sections:
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 10, heading, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=11)
        pdf.multi_cell(0, 8, body)
        pdf.ln(3)
    pdf.output(output_path)
    print(f"PDF created: {output_path}")

# ── PDF 1: AI Guide ───────────────────────────────────────────────────────────
make_pdf(
    "Artificial Intelligence - Quick Reference Guide",
    [
        ("1. What is Artificial Intelligence?",
         "Artificial Intelligence (AI) refers to the simulation of human intelligence in machines. "
         "These machines are programmed to think and learn like humans. AI is used in many fields "
         "including healthcare, finance, transportation, and entertainment."),
        ("2. Machine Learning",
         "Machine Learning (ML) is a subset of AI that enables systems to learn from data without "
         "being explicitly programmed. The three main types are: supervised learning (learns from "
         "labeled data), unsupervised learning (finds patterns in unlabeled data), and reinforcement "
         "learning (learns by trial and error with rewards)."),
        ("3. Large Language Models (LLMs)",
         "Large Language Models are deep learning models trained on massive text datasets. They can "
         "generate human-like text, answer questions, summarize documents, and write code. Examples "
         "include GPT-4, Claude, and Gemini. They use a transformer architecture with self-attention "
         "mechanisms to understand context."),
        ("4. Retrieval-Augmented Generation (RAG)",
         "RAG is a technique that combines document retrieval with text generation. Instead of relying "
         "solely on the model's training data, RAG fetches relevant passages from a knowledge base and "
         "provides them as context to the LLM. This reduces hallucinations and keeps answers grounded "
         "in real documents. RAG pipelines typically use vector databases like ChromaDB or Pinecone."),
        ("5. Key AI Milestones",
         "1950 - Alan Turing proposes the Turing Test.\n"
         "1997 - IBM Deep Blue defeats chess world champion Garry Kasparov.\n"
         "2012 - AlexNet wins ImageNet, sparking the deep learning revolution.\n"
         "2017 - Google publishes the Transformer paper ('Attention Is All You Need').\n"
         "2022 - ChatGPT reaches 100 million users in 2 months, a record at the time.\n"
         "2024 - Multimodal models (text + image + audio) become mainstream."),
    ],
    "/Users/amitzalman/Desktop/sample-local-pdf.pdf"
)

# ── PDF 2: Space Exploration ──────────────────────────────────────────────────
make_pdf(
    "Space Exploration - Quick Reference Guide",
    [
        ("1. The Space Race",
         "The Space Race was a 20th-century competition between the USA and USSR. The Soviet Union "
         "launched Sputnik, the first satellite, in 1957. In 1961, Yuri Gagarin became the first human "
         "in space. The US responded by landing Apollo 11 on the Moon on July 20, 1969. Neil Armstrong "
         "and Buzz Aldrin were the first humans to walk on the lunar surface."),
        ("2. The International Space Station (ISS)",
         "The ISS is a habitable space station in low Earth orbit, roughly 400 km above the surface. "
         "Construction began in 1998 and it has been continuously occupied since November 2000. It is a "
         "joint project between NASA, Roscosmos, ESA, JAXA, and CSA. Astronauts conduct experiments in "
         "biology, physics, and astronomy in microgravity conditions."),
        ("3. Mars Exploration",
         "Mars is the primary target for future human spaceflight. NASA's Perseverance rover landed in "
         "Jezero Crater in February 2021 and is searching for signs of ancient microbial life. The Ingenuity "
         "helicopter, deployed by Perseverance, became the first powered aircraft to fly on another planet. "
         "SpaceX is developing the Starship rocket to eventually transport humans to Mars."),
        ("4. Private Space Companies",
         "The commercial space industry has grown rapidly. SpaceX, founded by Elon Musk in 2002, developed "
         "the Falcon 9 reusable rocket and the Dragon capsule. Blue Origin, founded by Jeff Bezos, focuses "
         "on suborbital tourism and lunar landers. Virgin Galactic offers suborbital spaceflights for tourists. "
         "These companies have reduced launch costs significantly."),
        ("5. Key Space Milestones",
         "1957 - Sputnik 1, first artificial satellite, launched by the USSR.\n"
         "1961 - Yuri Gagarin becomes the first human in space.\n"
         "1969 - Apollo 11 lands on the Moon; Armstrong takes the first steps.\n"
         "1990 - Hubble Space Telescope launched, revolutionizing astronomy.\n"
         "2021 - James Webb Space Telescope launched, seeing the earliest galaxies.\n"
         "2024 - Commercial crew missions to ISS become routine."),
    ],
    "/Users/amitzalman/Desktop/space-exploration.pdf"
)
