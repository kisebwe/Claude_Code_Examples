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

class SocialLink:
    def __init__(self, label, url):
        self.label = label
        self.url = url

    def __repr__(self):
        return f"<SocialLink {self.label}>"


class ContactInfo:
    def __init__(self, name, email, address=None, social_links=None):
        self.name = name
        self.email = email
        self.address = address or []
        self.social_links = social_links or []

    def __repr__(self):
        return f"<ContactInfo {self.name}>"


contact_info = ContactInfo(
    name="Course Explainer Team",
    email="info@example.com",
    address=["123 Learning Street", "Springfield", "12345", "United States"],
    social_links=[
        SocialLink("GitHub", "https://github.com/example"),
        SocialLink("LinkedIn", "https://www.linkedin.com/company/example"),
        SocialLink("X (Twitter)", "https://x.com/example"),
        SocialLink("YouTube", "https://www.youtube.com/@example"),
    ],
)
