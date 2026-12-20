class Course:
    def __init__(self, title, description, instructor, duration, topics=None):
        self.title = title
        self.description = description
        self.instructor = instructor
        self.duration = duration
        self.topics = topics or []

    def __repr__(self):
        return f"<Course {self.title} by {self.instructor}>"

courses = [
    Course("Introduction to Python", "Learn the basics of Python programming.", "John Doe", "4 weeks", ["Syntax", "Data types", "Functions"]),
    Course("Web Development with Flask", "Build web applications using Flask.", "Jane Smith", "6 weeks", ["Routing", "Templates", "Testing"]),
    Course("Data Science Fundamentals", "An introduction to data science concepts and tools.", "Alice Johnson", "8 weeks", ["Statistics", "Pandas", "Visualization"]),
    Course("Go Programming Essentials", "Learn to build fast, concurrent programs with Go.", "Bob Martinez", "5 weeks", ["Goroutines", "Channels", "Interfaces"]),
]