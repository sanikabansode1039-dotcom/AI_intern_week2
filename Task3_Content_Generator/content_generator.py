
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from datetime import datetime
import random
import textwrap

BASE_DIR = Path(__file__).resolve().parent

TOPICS = {
    "Artificial Intelligence": [
        "Artificial Intelligence is transforming the way people learn, work, and solve problems.",
        "AI tools can help automate repetitive tasks, analyze information, and support better decisions.",
        "Responsible use of AI requires human judgment, privacy awareness, and continuous learning."
    ],
    "Technology": [
        "Technology continues to change how we communicate, learn, and collaborate.",
        "Digital tools can make everyday tasks more convenient and help people work more efficiently.",
        "Keeping up with technology means staying curious and developing new skills."
    ],
    "Education": [
        "Education helps people develop knowledge, confidence, and practical skills.",
        "Digital learning resources make it easier to explore new subjects at your own pace.",
        "Consistent practice and curiosity are important parts of lifelong learning."
    ],
    "Health and Wellness": [
        "Healthy routines can support everyday wellbeing and productivity.",
        "Small, consistent habits can make it easier to maintain a balanced lifestyle.",
        "Taking breaks and maintaining a regular routine can support focus and learning."
    ],
    "Business": [
        "Successful businesses focus on customer needs, clear communication, and continuous improvement.",
        "Digital tools can help teams organize work and understand customer feedback.",
        "Planning, creativity, and teamwork are valuable in a changing business environment."
    ],
    "Travel": [
        "Travel offers opportunities to discover new places, cultures, and experiences.",
        "Planning ahead can make a trip more organized and enjoyable.",
        "Exploring local food, traditions, and landscapes can create lasting memories."
    ],
    "Environment": [
        "Protecting the environment begins with understanding how everyday choices affect our planet.",
        "Reducing waste and using resources carefully can contribute to a more sustainable future.",
        "Community awareness and responsible habits are important for environmental protection."
    ],
    "Career Development": [
        "Career growth involves learning new skills, building experience, and setting clear goals.",
        "Projects help learners demonstrate practical knowledge and problem-solving abilities.",
        "Communication, adaptability, and continuous learning are valuable professional skills."
    ]
}

TONE_INTROS = {
    "Professional": [
        "In today's rapidly changing world, this topic deserves careful attention.",
        "Understanding this subject can create valuable opportunities for growth."
    ],
    "Friendly": [
        "Let's explore something interesting that can make a real difference!",
        "Have you ever wondered how this topic affects our everyday lives?"
    ],
    "Funny": [
        "Let's talk about this topic without making it feel like a boring lecture!",
        "Ready for a fresh take on a topic that deserves more attention?"
    ],
    "Inspirational": [
        "Every great change begins with curiosity and a willingness to learn.",
        "Small steps and fresh ideas can lead to meaningful progress."
    ]
}

TONE_ENDINGS = {
    "Professional": "The key is to stay informed, evaluate opportunities carefully, and take practical action.",
    "Friendly": "Keep exploring, keep learning, and share what you discover with others!",
    "Funny": "Now you have one more interesting thing to talk about. Go impress someone!",
    "Inspirational": "Start small, stay consistent, and let your progress inspire your next step."
}


def generate_content(topic, tone, content_type, length):
    """Generate a blog post or social-media caption."""

    ideas = TOPICS[topic]
    intro = random.choice(TONE_INTROS[tone])
    ending = TONE_ENDINGS[tone]

    if content_type == "Social Media Caption":
        captions = {
            "Professional": (
                f"{topic}: {ideas[0]} "
                f"Explore new possibilities and keep moving forward. "
                f"#{topic.replace(' ', '')} #Growth #Innovation"
            ),
            "Friendly": (
                f"Let's talk about {topic.lower()}! {ideas[1]} "
                f"What do you think? Share your thoughts below! "
                f"#{topic.replace(' ', '')} #Learning #DailyInspiration"
            ),
            "Funny": (
                f"POV: You start learning about {topic.lower()} "
                f"and suddenly you're the expert in the group! 😄 "
                f"{ideas[0]} #JustForFun #"
                f"{topic.replace(' ', '')}"
            ),
            "Inspirational": (
                f"Your next big idea could start today. {ideas[0]} "
                f"Stay curious, take action, and keep growing! "
                f"#{topic.replace(' ', '')} #Motivation #KeepLearning"
            )
        }

        return captions[tone]

    paragraphs = [
        intro,
        ideas[0],
        ideas[1],
        ideas[2],
        ending
    ]

    if length == "Long":
        paragraphs.extend([
            f"One practical way to explore {topic.lower()} is to begin "
            "with a small, achievable goal. Learn the basics, try an "
            "example, and review what works well.",
            "It is also useful to exchange ideas with others, ask "
            "questions, and keep improving through experience."
        ])

    elif length == "Short":
        paragraphs = [
            intro,
            ideas[0],
            ending
        ]

    title = f"{topic}: Ideas, Opportunities, and Practical Insights"

    return title + "\n\n" + "\n\n".join(paragraphs)


class ContentGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Content Generator")
        self.root.geometry("1000x750")
        self.root.minsize(750, 600)
        self.root.configure(bg="#f1f5f9")

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        self.build_header()
        self.build_interface()

    def build_header(self):
        header = tk.Frame(self.root, bg="#172554", padx=25, pady=22)
        header.grid(row=0, column=0, sticky="ew")

        tk.Label(
            header,
            text="AI Content Generator",
            font=("Segoe UI", 23, "bold"),
            bg="#172554",
            fg="white"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Create blog posts and social-media captions in seconds",
            font=("Segoe UI", 11),
            bg="#172554",
            fg="#dbeafe"
        ).pack(anchor="w", pady=(5, 0))

    def build_interface(self):
        main = tk.Frame(self.root, bg="#f1f5f9", padx=24, pady=20)
        main.grid(row=1, column=0, sticky="nsew")
        main.columnconfigure(0, weight=1)
        main.rowconfigure(1, weight=1)

        controls = tk.LabelFrame(
            main,
            text="Content Settings",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#172554",
            padx=15,
            pady=12
        )
        controls.grid(row=0, column=0, sticky="ew", pady=(0, 15))
        controls.columnconfigure(1, weight=1)
        controls.columnconfigure(3, weight=1)

        tk.Label(
            controls, text="Topic:", bg="white"
        ).grid(row=0, column=0, sticky="w", padx=5, pady=8)

        self.topic_var = tk.StringVar(value="Artificial Intelligence")

        ttk.Combobox(
            controls,
            textvariable=self.topic_var,
            values=list(TOPICS.keys()),
            state="readonly",
            width=25
        ).grid(row=0, column=1, sticky="ew", padx=5, pady=8)

        tk.Label(
            controls, text="Tone:", bg="white"
        ).grid(row=0, column=2, sticky="w", padx=5, pady=8)

        self.tone_var = tk.StringVar(value="Professional")

        ttk.Combobox(
            controls,
            textvariable=self.tone_var,
            values=list(TONE_INTROS.keys()),
            state="readonly",
            width=20
        ).grid(row=0, column=3, sticky="ew", padx=5, pady=8)

        tk.Label(
            controls, text="Content Type:", bg="white"
        ).grid(row=1, column=0, sticky="w", padx=5, pady=8)

        self.type_var = tk.StringVar(value="Blog Post")

        ttk.Combobox(
            controls,
            textvariable=self.type_var,
            values=["Blog Post", "Social Media Caption"],
            state="readonly",
            width=25
        ).grid(row=1, column=1, sticky="ew", padx=5, pady=8)

        tk.Label(
            controls, text="Blog Length:", bg="white"
        ).grid(row=1, column=2, sticky="w", padx=5, pady=8)

        self.length_var = tk.StringVar(value="Medium")

        ttk.Combobox(
            controls,
            textvariable=self.length_var,
            values=["Short", "Medium", "Long"],
            state="readonly",
            width=20
        ).grid(row=1, column=3, sticky="ew", padx=5, pady=8)

        button_frame = tk.Frame(controls, bg="white")
        button_frame.grid(
            row=2, column=0, columnspan=4, sticky="w", pady=(12, 2)
        )

        tk.Button(
            button_frame,
            text="Generate Content",
            command=self.generate,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2"
        ).pack(side="left", padx=(5, 8))

        tk.Button(
            button_frame,
            text="Save As...",
            command=self.save_as,
            bg="#0f766e",
            fg="white",
            activebackground="#115e59",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2"
        ).pack(side="left", padx=8)

        tk.Button(
            button_frame,
            text="Clear",
            command=self.clear,
            bg="#e2e8f0",
            fg="#172033",
            font=("Segoe UI", 10),
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2"
        ).pack(side="left", padx=8)

        output_card = tk.Frame(
            main,
            bg="white",
            padx=15,
            pady=12,
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        output_card.grid(row=1, column=0, sticky="nsew")
        output_card.columnconfigure(0, weight=1)
        output_card.rowconfigure(1, weight=1)

        tk.Label(
            output_card,
            text="Generated Content",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#172554"
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        text_frame = tk.Frame(output_card, bg="white")
        text_frame.grid(row=1, column=0, sticky="nsew")
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)

        self.output = tk.Text(
            text_frame,
            wrap="word",
            font=("Segoe UI", 11),
            bg="#fbfdff",
            fg="#172033",
            padx=15,
            pady=15,
            relief="flat",
            undo=True
        )
        self.output.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(
            text_frame, command=self.output.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.output.configure(yscrollcommand=scrollbar.set)

        self.stats_var = tk.StringVar(
            value="Words: 0     Characters: 0"
        )

        tk.Label(
            output_card,
            textvariable=self.stats_var,
            bg="white",
            fg="#64748b",
            font=("Segoe UI", 9)
        ).grid(row=2, column=0, sticky="e", pady=(10, 0))

        self.output.bind("<KeyRelease>", self.update_stats)

    def generate(self):
        topic = self.topic_var.get()
        tone = self.tone_var.get()
        content_type = self.type_var.get()
        length = self.length_var.get()

        content = generate_content(
            topic, tone, content_type, length
        )

        self.output.delete("1.0", tk.END)
        self.output.insert("1.0", content)
        self.update_stats()

    def update_stats(self, event=None):
        content = self.output.get("1.0", "end-1c")
        words = len(content.split())
        characters = len(content)

        self.stats_var.set(
            f"Words: {words}     Characters: {characters}"
        )

    def save_as(self):
        content = self.output.get("1.0", "end-1c").strip()

        if not content:
            messagebox.showwarning(
                "No Content",
                "Generate some content before saving."
            )
            return

        filename = filedialog.asksaveasfilename(
            title="Save Generated Content",
            initialdir=str(BASE_DIR),
            initialfile="generated_content.txt",
            defaultextension=".txt",
            filetypes=[
                ("Text files", "*.txt"),
                ("Markdown files", "*.md"),
                ("All files", "*.*")
            ]
        )

        if not filename:
            return

        try:
            Path(filename).write_text(
                content, encoding="utf-8"
            )
            messagebox.showinfo(
                "Saved",
                f"Content saved successfully:\n{filename}"
            )
        except OSError as error:
            messagebox.showerror(
                "Save Error", str(error)
            )

    def clear(self):
        self.output.delete("1.0", tk.END)
        self.update_stats()


if __name__ == "__main__":
    root = tk.Tk()
    app = ContentGeneratorApp(root)
    root.mainloop()
