from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import os
import openai
import json
import random

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Set OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

# In-memory storage for demo
users = {}
current_user_id = "demo_user"

class UserProfile(BaseModel):
    goal: str
    level: str
    time_per_day: str
    preferred_format: str

class QuizAnswer(BaseModel):
    question_id: int
    answer: str

class ProgressUpdate(BaseModel):
    step: str
    status: str  # "completed", "in_progress"

# Quiz questions - Multi-skill assessment
quiz_questions = {
    "python": [
        {
            "id": 1,
            "question": "What is the output of: print([x for x in range(3)] == list(range(3)))?",
            "options": ["True", "False", "SyntaxError", "TypeError"],
            "correct": "True",
            "topic": "comprehensions"
        },
        {
            "id": 2,
            "question": "Which of these correctly implements a Python decorator that measures execution time?",
            "options": ["def timer(func): return time.time() - func()", "@timer def func(): pass", "def timer(func): return lambda: func()", "def timer(func): start = time.time(); result = func(); print(time.time() - start); return result"],
            "correct": "def timer(func): start = time.time(); result = func(); print(time.time() - start); return result",
            "topic": "decorators"
        },
        {
            "id": 3,
            "question": "What is the difference between __str__ and __repr__ methods in Python?",
            "options": ["No difference", "__str__ is for developers, __repr__ for users", "__repr__ is for developers, __str__ for users", "__str__ is deprecated"],
            "correct": "__repr__ is for developers, __str__ for users",
            "topic": "oop"
        },
        {
            "id": 4,
            "question": "What will be the output of: print(len([x for x in range(10) if x % 2]))?",
            "options": ["5", "10", "0", "SyntaxError"],
            "correct": "5",
            "topic": "comprehensions"
        },
        {
            "id": 5,
            "question": "Which of these is NOT a valid way to create a closure in Python?",
            "options": ["def outer(): x=1; def inner(): return x; return inner", "lambda x: lambda y: x + y", "def func(x): return lambda y: x + y", "def closure(): global x; return x"],
            "correct": "def closure(): global x; return x",
            "topic": "closures"
        },
        {
            "id": 6,
            "question": "What is the time complexity of the following operation: my_dict = {}; [my_dict.update({i: i*2}) for i in range(n)]?",
            "options": ["O(1)", "O(n)", "O(n log n)", "O(n²)"],
            "correct": "O(n)",
            "topic": "complexity"
        },
        {
            "id": 7,
            "question": "Which statement about Python's GIL (Global Interpreter Lock) is correct?",
            "options": ["It prevents all multithreading", "It allows only one thread to execute Python code at a time", "It doesn't affect CPU-bound tasks", "Both B and C"],
            "correct": "Both B and C",
            "topic": "concurrency"
        },
        {
            "id": 8,
            "question": "What will happen when you execute: a = [1, 2, 3]; b = a; b.append(4); print(a)?",
            "options": ["[1, 2, 3]", "[1, 2, 3, 4]", "[4]", "TypeError"],
            "correct": "[1, 2, 3, 4]",
            "topic": "mutability"
        },
        {
            "id": 9,
            "question": "Which of these correctly implements a context manager using a class?",
            "options": ["class MyContext: def __enter__(self): pass; def __exit__(self): pass", "class MyContext: def __init__(self): pass; def close(self): pass", "class MyContext: def start(self): pass; def end(self): pass", "class MyContext: def open(self): pass; def close(self): pass"],
            "correct": "class MyContext: def __enter__(self): pass; def __exit__(self): pass",
            "topic": "context_managers"
        },
        {
            "id": 10,
            "question": "What is the output of: print(type(lambda x: x).__name__)?",
            "options": ["function", "lambda", "type", "builtin_function_or_method"],
            "correct": "type",
            "topic": "metaprogramming"
        }
    ],
    "javascript": [
        {
            "id": 1,
            "question": "What is the output of: console.log(typeof null)?",
            "options": ["null", "undefined", "object", "boolean"],
            "correct": "object",
            "topic": "types"
        },
        {
            "id": 2,
            "question": "Which of these is NOT a valid way to declare a variable in modern JavaScript?",
            "options": ["const x = 5;", "let x = 5;", "var x = 5;", "variable x = 5;"],
            "correct": "variable x = 5;",
            "topic": "variables"
        },
        {
            "id": 3,
            "question": "What does the '===' operator do in JavaScript?",
            "options": ["Assignment", "Loose equality", "Strict equality", "Comparison"],
            "correct": "Strict equality",
            "topic": "operators"
        },
        {
            "id": 4,
            "question": "Which method is used to add an element to the end of an array?",
            "options": ["push()", "add()", "append()", "insert()"],
            "correct": "push()",
            "topic": "arrays"
        },
        {
            "id": 5,
            "question": "What is a closure in JavaScript?",
            "options": ["A way to close browser windows", "A function that has access to variables in its outer scope", "A method to end loops", "A type of error"],
            "correct": "A function that has access to variables in its outer scope",
            "topic": "closures"
        },
        {
            "id": 6,
            "question": "Which of these is the correct way to handle asynchronous operations in modern JavaScript?",
            "options": ["Callbacks only", "Promises only", "Async/await only", "All of the above"],
            "correct": "All of the above",
            "topic": "async"
        },
        {
            "id": 7,
            "question": "What does 'this' refer to in a regular function?",
            "options": ["Always the global object", "The object that called the function", "Always undefined", "The function itself"],
            "correct": "The object that called the function",
            "topic": "context"
        },
        {
            "id": 8,
            "question": "Which of these is NOT a primitive type in JavaScript?",
            "options": ["string", "number", "boolean", "object"],
            "correct": "object",
            "topic": "types"
        },
        {
            "id": 9,
            "question": "What is the purpose of the 'use strict' directive?",
            "options": ["Makes code run faster", "Enables strict mode which catches common errors", "Prevents variable hoisting", "All of the above"],
            "correct": "Enables strict mode which catches common errors",
            "topic": "strict_mode"
        },
        {
            "id": 10,
            "question": "Which method is used to convert a JSON string to a JavaScript object?",
            "options": ["JSON.parse()", "JSON.stringify()", "JSON.convert()", "JSON.objectify()"],
            "correct": "JSON.parse()",
            "topic": "json"
        }
    ],
    "java": [
        {
            "id": 1,
            "question": "Which of these is NOT a primitive data type in Java?",
            "options": ["int", "char", "String", "boolean"],
            "correct": "String",
            "topic": "types"
        },
        {
            "id": 2,
            "question": "What is the correct way to declare a constant in Java?",
            "options": ["const int x = 5;", "final int x = 5;", "static int x = 5;", "readonly int x = 5;"],
            "correct": "final int x = 5;",
            "topic": "constants"
        },
        {
            "id": 3,
            "question": "Which keyword is used to inherit a class in Java?",
            "options": ["extends", "implements", "inherits", "super"],
            "correct": "extends",
            "topic": "inheritance"
        },
        {
            "id": 4,
            "question": "What is the output of: System.out.println(5 + 5 + \"Hello\");?",
            "options": ["10Hello", "Hello10", "55Hello", "Compilation error"],
            "correct": "10Hello",
            "topic": "operators"
        },
        {
            "id": 5,
            "question": "Which collection class maintains insertion order?",
            "options": ["HashSet", "HashMap", "LinkedHashSet", "TreeSet"],
            "correct": "LinkedHashSet",
            "topic": "collections"
        },
        {
            "id": 6,
            "question": "What does the 'static' keyword mean in Java?",
            "options": ["The method/variable belongs to the class, not instances", "The method/variable cannot be changed", "The method/variable is thread-safe", "The method/variable is final"],
            "correct": "The method/variable belongs to the class, not instances",
            "topic": "static"
        },
        {
            "id": 7,
            "question": "Which exception is thrown when trying to access an array element with an invalid index?",
            "options": ["NullPointerException", "ArrayIndexOutOfBoundsException", "IllegalArgumentException", "ClassCastException"],
            "correct": "ArrayIndexOutOfBoundsException",
            "topic": "exceptions"
        },
        {
            "id": 8,
            "question": "What is the purpose of the 'synchronized' keyword?",
            "options": ["To make methods run faster", "To prevent multiple threads from accessing a resource simultaneously", "To sort collections", "To create immutable objects"],
            "correct": "To prevent multiple threads from accessing a resource simultaneously",
            "topic": "concurrency"
        },
        {
            "id": 9,
            "question": "Which interface should be implemented to make an object sortable?",
            "options": ["Runnable", "Comparable", "Serializable", "Cloneable"],
            "correct": "Comparable",
            "topic": "interfaces"
        },
        {
            "id": 10,
            "question": "What is the default value of an uninitialized boolean variable in Java?",
            "options": ["true", "false", "null", "0"],
            "correct": "false",
            "topic": "variables"
        }
    ],
    "web_development": [
        {
            "id": 1,
            "question": "Which HTTP method is used to retrieve data from a server?",
            "options": ["POST", "GET", "PUT", "DELETE"],
            "correct": "GET",
            "topic": "http"
        },
        {
            "id": 2,
            "question": "What does CSS stand for?",
            "options": ["Computer Style Sheets", "Cascading Style Sheets", "Creative Style Sheets", "Colorful Style Sheets"],
            "correct": "Cascading Style Sheets",
            "topic": "css"
        },
        {
            "id": 3,
            "question": "Which HTML tag is used to create a hyperlink?",
            "options": ["<link>", "<a>", "<href>", "<url>"],
            "correct": "<a>",
            "topic": "html"
        },
        {
            "id": 4,
            "question": "What is the purpose of the 'alt' attribute in an <img> tag?",
            "options": ["To specify image alignment", "To provide alternative text for screen readers", "To set image size", "To link to another page"],
            "correct": "To provide alternative text for screen readers",
            "topic": "accessibility"
        },
        {
            "id": 5,
            "question": "Which CSS property is used to control the layout of elements?",
            "options": ["color", "font-size", "display", "margin"],
            "correct": "display",
            "topic": "css_layout"
        },
        {
            "id": 6,
            "question": "What does API stand for in web development?",
            "options": ["Application Programming Interface", "Advanced Programming Interface", "Automated Programming Interface", "Application Process Interface"],
            "correct": "Application Programming Interface",
            "topic": "api"
        },
        {
            "id": 7,
            "question": "Which of these is NOT a valid CSS selector?",
            "options": [".class-name", "#id-name", "@attribute-selector", "element-name"],
            "correct": "@attribute-selector",
            "topic": "css_selectors"
        },
        {
            "id": 8,
            "question": "What is the purpose of the 'viewport' meta tag?",
            "options": ["To set page title", "To control responsive design on mobile devices", "To include external CSS", "To add JavaScript"],
            "correct": "To control responsive design on mobile devices",
            "topic": "responsive"
        },
        {
            "id": 9,
            "question": "Which JavaScript method is used to select an element by its ID?",
            "options": ["getElementById()", "querySelector()", "getElementsByClassName()", "getElementsByTagName()"],
            "correct": "getElementById()",
            "topic": "dom"
        },
        {
            "id": 10,
            "question": "What does CORS stand for and what is its purpose?",
            "options": ["Cross-Origin Resource Sharing - allows web pages to make requests to different domains", "Cross-Origin Request Security - blocks malicious requests", "Client-Origin Resource Sharing - shares resources between clients", "Cross-Origin Response Security - validates server responses"],
            "correct": "Cross-Origin Resource Sharing - allows web pages to make requests to different domains",
            "topic": "security"
        }
    ],
    "data_science": [
        {
            "id": 1,
            "question": "Which library is primarily used for data manipulation in Python?",
            "options": ["NumPy", "Pandas", "Matplotlib", "Scikit-learn"],
            "correct": "Pandas",
            "topic": "libraries"
        },
        {
            "id": 2,
            "question": "What does SQL stand for?",
            "options": ["Simple Query Language", "Structured Query Language", "Standard Query Language", "System Query Language"],
            "correct": "Structured Query Language",
            "topic": "sql"
        },
        {
            "id": 3,
            "question": "Which statistical measure represents the middle value in a sorted dataset?",
            "options": ["Mean", "Median", "Mode", "Range"],
            "correct": "Median",
            "topic": "statistics"
        },
        {
            "id": 4,
            "question": "What is the purpose of data normalization in machine learning?",
            "options": ["To increase data size", "To scale features to a similar range", "To remove outliers", "To create new features"],
            "correct": "To scale features to a similar range",
            "topic": "preprocessing"
        },
        {
            "id": 5,
            "question": "Which algorithm is used for classification problems?",
            "options": ["Linear Regression", "K-Means Clustering", "Decision Trees", "Principal Component Analysis"],
            "correct": "Decision Trees",
            "topic": "ml_algorithms"
        },
        {
            "id": 6,
            "question": "What is overfitting in machine learning?",
            "options": ["When the model performs well on training data but poorly on new data", "When the model performs poorly on training data", "When the model takes too long to train", "When the model uses too little data"],
            "correct": "When the model performs well on training data but poorly on new data",
            "topic": "overfitting"
        },
        {
            "id": 7,
            "question": "Which Python library is used for creating visualizations?",
            "options": ["NumPy", "Pandas", "Matplotlib", "Scikit-learn"],
            "correct": "Matplotlib",
            "topic": "visualization"
        },
        {
            "id": 8,
            "question": "What is the purpose of cross-validation?",
            "options": ["To validate data types", "To assess model performance on unseen data", "To combine multiple models", "To preprocess categorical data"],
            "correct": "To assess model performance on unseen data",
            "topic": "validation"
        },
        {
            "id": 9,
            "question": "Which of these is a supervised learning algorithm?",
            "options": ["K-Means", "PCA", "Linear Regression", "DBSCAN"],
            "correct": "Linear Regression",
            "topic": "supervised_learning"
        },
        {
            "id": 10,
            "question": "What is the primary purpose of feature engineering?",
            "options": ["To create new features from existing data", "To remove features", "To scale features", "To split data into train/test sets"],
            "correct": "To create new features from existing data",
            "topic": "feature_engineering"
        }
    ]
}

@app.get("/")
def read_root():
    return {"message": "PathForge AI Learning Path Navigator API"}

@app.post("/set-profile")
def set_profile(profile: UserProfile):
    users[current_user_id] = {
        "profile": profile.dict(),
        "progress": {},
        "quiz_results": []
    }
    return {"message": "Profile updated successfully"}

@app.get("/get-profile")
def get_profile():
    if current_user_id in users:
        return {"profile": users[current_user_id]["profile"]}
    return {"profile": None}

@app.get("/get-quiz")
def get_quiz(skill: str = Query("python", description="Programming skill to assess")):
    """Get quiz questions for a specific skill"""
    if skill not in quiz_questions:
        raise HTTPException(status_code=400, detail=f"Skill '{skill}' not supported. Available skills: {list(quiz_questions.keys())}")

    return {
        "skill": skill,
        "questions": quiz_questions[skill],
        "total_questions": len(quiz_questions[skill])
    }

@app.post("/submit-quiz")
def submit_quiz(answers: list[QuizAnswer], skill: str = Query("python", description="Programming skill assessed")):
    if current_user_id not in users:
        users[current_user_id] = {"profile": None, "progress": {}, "quiz_results": []}

    if skill not in quiz_questions:
        raise HTTPException(status_code=400, detail=f"Skill '{skill}' not supported")

    skill_questions = quiz_questions[skill]
    correct_answers = 0
    total_questions = len(skill_questions)

    for answer in answers:
        question = next((q for q in skill_questions if q["id"] == answer.question_id), None)
        if question and answer.answer == question["correct"]:
            correct_answers += 1

    score = (correct_answers / total_questions) * 100

    # Determine level based on score (more challenging thresholds)
    if score >= 90:
        estimated_level = "advanced"
    elif score >= 70:
        estimated_level = "intermediate"
    else:
        estimated_level = "beginner"

    result = {
        "score": score,
        "correct_answers": correct_answers,
        "total_questions": total_questions,
        "estimated_level": estimated_level
    }

    users[current_user_id]["quiz_results"].append(result)
    return result

@app.get("/get-resources")
def get_resources(skill: str = "python"):
    # Skill-specific resources with working URLs
    skill_resources = {
        "python": {
            "tutorials": [
                {"title": "Python Official Documentation", "url": "https://docs.python.org/3/tutorial/"},
                {"title": "Python for Everybody (freeCodeCamp)", "url": "https://www.freecodecamp.org/learn/scientific-computing-with-python/"},
                {"title": "Automate the Boring Stuff with Python", "url": "https://automatetheboringstuff.com/"}
            ],
            "videos": [
                {"title": "Python Crash Course (freeCodeCamp)", "url": "https://www.youtube.com/watch?v=rfscVS0vtbw"},
                {"title": "Python Tutorial for Beginners (Programming with Mosh)", "url": "https://www.youtube.com/watch?v=kqtD5dpn9C8"},
                {"title": "Python Full Course for Beginners (Clever Programmer)", "url": "https://www.youtube.com/watch?v=ix9cRaBkVe0"}
            ],
            "practice": [
                {"title": "Python Exercises (Exercism)", "url": "https://exercism.org/tracks/python"},
                {"title": "Python Practice (HackerRank)", "url": "https://www.hackerrank.com/domains/python"},
                {"title": "Python Challenges (LeetCode)", "url": "https://leetcode.com/problemset/all/?search=python"}
            ]
        },
        "javascript": {
            "tutorials": [
                {"title": "JavaScript MDN Documentation", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript"},
                {"title": "JavaScript Algorithms and Data Structures (freeCodeCamp)", "url": "https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/"},
                {"title": "Eloquent JavaScript (free online book)", "url": "https://eloquentjavascript.net/"}
            ],
            "videos": [
                {"title": "JavaScript Crash Course (Traversy Media)", "url": "https://www.youtube.com/watch?v=hdI2bqOjy3c"},
                {"title": "JavaScript Tutorial for Beginners (Programming with Mosh)", "url": "https://www.youtube.com/watch?v=W6NZfCO5SIk"},
                {"title": "JavaScript Full Course (Clever Programmer)", "url": "https://www.youtube.com/watch?v=jS4aFq5-91M"}
            ],
            "practice": [
                {"title": "JavaScript Exercises (Exercism)", "url": "https://exercism.org/tracks/javascript"},
                {"title": "JavaScript Practice (HackerRank)", "url": "https://www.hackerrank.com/domains/javascript"},
                {"title": "JavaScript Challenges (LeetCode)", "url": "https://leetcode.com/problemset/all/?search=javascript"}
            ]
        },
        "java": {
            "tutorials": [
                {"title": "Java Official Documentation", "url": "https://docs.oracle.com/en/java/javase/17/docs/api/index.html"},
                {"title": "Java Tutorial (Oracle)", "url": "https://docs.oracle.com/javase/tutorial/"},
                {"title": "Head First Java (book preview)", "url": "https://www.oreilly.com/library/view/head-first-java/0596009208/"}
            ],
            "videos": [
                {"title": "Java Tutorial for Beginners (Programming with Mosh)", "url": "https://www.youtube.com/watch?v=eIrMbAQSU34"},
                {"title": "Java Full Course (freeCodeCamp)", "url": "https://www.youtube.com/watch?v=Qgl81fPcLc8"},
                {"title": "Java Crash Course (Telusko)", "url": "https://www.youtube.com/watch?v=8cm1x4bC610"}
            ],
            "practice": [
                {"title": "Java Exercises (Exercism)", "url": "https://exercism.org/tracks/java"},
                {"title": "Java Practice (HackerRank)", "url": "https://www.hackerrank.com/domains/java"},
                {"title": "Java Challenges (LeetCode)", "url": "https://leetcode.com/problemset/all/?search=java"}
            ]
        },
        "web_development": {
            "tutorials": [
                {"title": "HTML & CSS (MDN)", "url": "https://developer.mozilla.org/en-US/docs/Learn/HTML"},
                {"title": "Responsive Web Design (freeCodeCamp)", "url": "https://www.freecodecamp.org/learn/responsive-web-design/"},
                {"title": "The Odin Project", "url": "https://www.theodinproject.com/"}
            ],
            "videos": [
                {"title": "HTML & CSS Crash Course (Traversy Media)", "url": "https://www.youtube.com/watch?v=UB1O30fR-EE"},
                {"title": "Full Stack Web Development (Colt Steele)", "url": "https://www.youtube.com/watch?v=iLxG2zWqHDc"},
                {"title": "Web Development Bootcamp (Angela Yu)", "url": "https://www.youtube.com/watch?v=yfoY53QXEnI"}
            ],
            "practice": [
                {"title": "Frontend Mentor", "url": "https://www.frontendmentor.io/"},
                {"title": "CSS Battle", "url": "https://cssbattle.dev/"},
                {"title": "CodePen Challenges", "url": "https://codepen.io/challenges/"}
            ]
        },
        "data_science": {
            "tutorials": [
                {"title": "Python for Data Science (freeCodeCamp)", "url": "https://www.freecodecamp.org/learn/data-analysis-with-python/"},
                {"title": "Data Science Handbook", "url": "https://jakevdp.github.io/PythonDataScienceHandbook/"},
                {"title": "Kaggle Learn", "url": "https://www.kaggle.com/learn"}
            ],
            "videos": [
                {"title": "Data Science Full Course (freeCodeCamp)", "url": "https://www.youtube.com/watch?v=ua-CiDNNj30"},
                {"title": "Machine Learning Course (Andrew Ng)", "url": "https://www.coursera.org/learn/machine-learning"},
                {"title": "Statistics for Data Science (StatQuest)", "url": "https://www.youtube.com/c/joshstarmer"}
            ],
            "practice": [
                {"title": "Kaggle Datasets & Competitions", "url": "https://www.kaggle.com/datasets"},
                {"title": "Google Colab Notebooks", "url": "https://colab.research.google.com/"},
                {"title": "Data Science Projects (Towards Data Science)", "url": "https://towardsdatascience.com/"}
            ]
        }
    }

    # Default to python if skill not found
    resources = skill_resources.get(skill.lower(), skill_resources["python"])
    return {"resources": resources}

@app.post("/generate-roadmap")
def generate_roadmap(request: dict):
    skill = request.get("skill", "Python")
    level = request.get("level", "beginner")

    # Try to use OpenAI if API key is available
    if openai.api_key:
        try:
            prompt = f"Create a detailed learning roadmap for {skill} at {level} level. Provide 8-10 specific steps with brief descriptions. Format as a numbered list."

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.7
            )

            roadmap_text = response.choices[0].message.content.strip()
            roadmap = [step.strip().lstrip("0123456789.- ") for step in roadmap_text.split("\n") if step.strip()]

            return {
                "skill": skill,
                "level": level,
                "roadmap": roadmap,
                "estimated_time": f"3-6 months for {level} level",
                "generated_by": "AI"
            }
        except Exception as e:
            print(f"OpenAI error: {e}")

    # Fallback to static roadmaps
    static_roadmaps = {
        "python": {
            "beginner": [
                "Install Python and set up development environment",
                "Learn basic syntax: variables, data types, operators",
                "Understand control structures: if/else, loops",
                "Work with data structures: lists, tuples, dictionaries",
                "Write and call functions",
                "Handle errors with try/except",
                "Read and write files",
                "Create simple scripts and automate tasks"
            ],
            "intermediate": [
                "Master object-oriented programming concepts",
                "Work with modules and packages",
                "Handle data with pandas and numpy",
                "Build web applications with Flask/Django",
                "Implement data structures and algorithms",
                "Use version control with Git",
                "Write unit tests",
                "Deploy applications"
            ]
        }
    }

    roadmap = static_roadmaps.get(skill.lower(), static_roadmaps["python"]).get(level, static_roadmaps["python"]["beginner"])

    return {
        "skill": skill,
        "level": level,
        "roadmap": roadmap,
        "estimated_time": f"3-6 months for {level} level",
        "generated_by": "Static Database"
    }

@app.get("/get-progress")
def get_progress():
    if current_user_id not in users:
        users[current_user_id] = {"profile": None, "progress": {}, "quiz_results": []}
    return {"progress": users[current_user_id]["progress"]}

@app.post("/update-progress")
def update_progress(update: ProgressUpdate):
    if current_user_id not in users:
        users[current_user_id] = {"profile": None, "progress": {}, "quiz_results": []}

    users[current_user_id]["progress"][update.step] = update.status
    return {"message": "Progress updated successfully"}

@app.get("/get-recommendations")
def get_recommendations():
    if current_user_id not in users:
        return {"recommendations": []}

    progress = users[current_user_id]["progress"]

    # Simple logic: if struggling with basics, recommend extra resources
    recommendations = []

    if "Python Basics" in progress and progress["Python Basics"] == "in_progress":
        recommendations.append({
            "type": "extra_resource",
            "title": "Additional Python Basics Video",
            "url": "https://youtube.com/extra-python"
        })

    if len(recommendations) == 0:
        recommendations.append({
            "type": "practice",
            "title": "Try Python exercises on LeetCode",
            "url": "https://leetcode.com/problemset/python"
        })

    return {"recommendations": recommendations}

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting PathForge Backend Server...")
    print("📍 Server will be available at: http://127.0.0.1:8001")
    print("📚 API Documentation: http://127.0.0.1:8001/docs")
    print("Press Ctrl+C to stop the server\n")
    uvicorn.run(app, host="127.0.0.1", port=8001)