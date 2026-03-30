import json

class Resource:
    """Represents a learning material (Doc, Video, or Link)."""
    def __init__(self, title, r_type, url):
        self.title = title
        self.r_type = r_type  # e.g., 'Video', 'PDF', 'Link'
        self.url = url

    def to_dict(self):
        return {"title": self.title, "type": self.r_type, "url": self.url}

class Topic:
    """A specific subject within a module."""
    def __init__(self, name):
        self.name = name
        self.resources = []

    def add_resource(self, title, r_type, url):
        self.resources.append(Resource(title, r_type, url))

class Module:
    """A collection of topics representing a major milestone."""
    def __init__(self, title):
        self.title = title
        self.topics = []

    def add_topic(self, topic_name):
        new_topic = Topic(topic_name)
        self.topics.append(new_topic)
        return new_topic

class LearningPath:
    """The main dashboard controller."""
    def __init__(self, path_name):
        self.path_name = path_name
        self.modules = []

    def add_module(self, title):
        new_module = Module(title)
        self.modules.append(new_module)
        return new_module

    def display_path(self):
        print(f"\n--- Learning Path: {self.path_name} ---")
        if not self.modules:
            print("No modules created yet.")
        for i, mod in enumerate(self.modules, 1):
            print(f"Module {i}: {mod.title}")
            for top in mod.topics:
                print(f"  └ Topic: {top.name}")
                for res in top.resources:
                    print(f"      - [{res.r_type}] {res.title} ({res.url})")

# --- Implementation / Example Usage ---
if __name__ == "__main__":
    # 1. Initialize the Path
    my_path = LearningPath("Full Stack Python Developer")

    # 2. Add a Module
    python_basics = my_path.add_module("Python Fundamentals")

    # 3. Add a Topic to that Module
    vars_topic = python_basics.add_topic("Variables and Data Types")

    # 4. Add Multi-format Resources
    vars_topic.add_resource("Intro to Variables", "Video", "https://youtube.com/example")
    vars_topic.add_resource("Data Types Cheat Sheet", "Doc", "https://docs.com/cheatsheet")

    # 5. Display the Dashboard
    my_path.display_path()