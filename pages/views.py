from django.http import HttpResponse, HttpRequest, JsonResponse
from django.shortcuts import render

# Create your views here.
def index(request: HttpRequest) -> HttpResponse:
    content = '''
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Shodiyor | Portfolio</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50 text-gray-800 font-sans">

  <!-- Navbar -->
  <header class="bg-white shadow-sm fixed w-full z-50">
    <div class="max-w-6xl mx-auto flex justify-between items-center py-4 px-6">
      <h1 class="text-xl font-bold text-indigo-600">Shodiyor</h1>
      <nav class="space-x-6 text-gray-700 font-medium">
        <a href="#home" class="hover:text-indigo-600">Home</a>
        <a href="#about" class="hover:text-indigo-600">About</a>
        <a href="#projects" class="hover:text-indigo-600">Projects</a>
        <a href="#contact" class="hover:text-indigo-600">Contact</a>
      </nav>
    </div>
  </header>

  <!-- Hero Section -->
  <section id="home" class="text-center pt-32 pb-20 bg-gradient-to-b from-gray-50 to-gray-100">
    <h2 class="text-4xl font-bold">Hi, I'm <span class="text-indigo-600">Shodiyor</span></h2>
    <p class="mt-4 text-gray-600 max-w-xl mx-auto text-lg">
      A passionate developer who loves building web apps, learning new technologies, 
      and creating meaningful digital experiences.
    </p>
    <a href="#projects" class="mt-8 inline-block bg-indigo-600 text-white px-6 py-2 rounded-full hover:bg-indigo-700 transition">
      View My Work
    </a>
  </section>

  <!-- About Section -->
  <section id="about" class="max-w-4xl mx-auto mt-16 text-center px-4">
    <h3 class="text-2xl font-semibold mb-4">About Me</h3>
    <p class="text-gray-600 text-lg leading-relaxed">
      I'm a web developer with experience in <strong>Django</strong>, <strong>FastAPI</strong>,
      and modern frontend tools. I enjoy designing elegant solutions to complex problems
      and always strive to write clean, efficient, and scalable code.
    </p>
  </section>

  <!-- Projects Section -->
  <section id="projects" class="max-w-6xl mx-auto mt-20 text-center px-4">
    <h3 class="text-2xl font-semibold mb-8">Projects</h3>
    <div class="grid md:grid-cols-3 sm:grid-cols-2 gap-6">
      <div class="bg-white rounded-2xl shadow p-6 hover:shadow-lg transition">
        <h4 class="font-semibold text-lg">Portfolio Website</h4>
        <p class="text-gray-600 mt-2 text-sm">A personal portfolio built with Django and TailwindCSS.</p>
      </div>
      <div class="bg-white rounded-2xl shadow p-6 hover:shadow-lg transition">
        <h4 class="font-semibold text-lg">FastAPI Book API</h4>
        <p class="text-gray-600 mt-2 text-sm">A REST API for managing books with PostgreSQL and JWT auth.</p>
      </div>
      <div class="bg-white rounded-2xl shadow p-6 hover:shadow-lg transition">
        <h4 class="font-semibold text-lg">Todo App</h4>
        <p class="text-gray-600 mt-2 text-sm">A simple task manager built with React and Django REST Framework.</p>
      </div>
    </div>
  </section>

  <!-- Contact Section -->
  <section id="contact" class="text-center mt-20 mb-20 px-4">
    <h3 class="text-2xl font-semibold">Get in Touch</h3>
    <p class="text-gray-600 mt-2 text-lg">Want to collaborate or just say hi? Feel free to reach out!</p>
    <a href="mailto:atoqulovshodiyor@gmail.com"
       class="mt-6 inline-block bg-indigo-600 text-white px-6 py-2 rounded-full hover:bg-indigo-700 transition">
       Say Hello
    </a>
  </section>

  <!-- Footer -->
  <footer class="text-center text-sm text-gray-500 mt-12 py-6 border-t">
    © 2025 Shodiyor. All rights reserved.
  </footer>

</body>
</html>

'''
    return HttpResponse(content=content)


def home(request: HttpRequest) -> HttpResponse:
    params = request.GET

    a = int(params.get('a', 0))
    b = int(params.get('b', 0))

    result = a + b

    return HttpResponse(f'<h1>Result: {result}</h1>')

def about(request: HttpRequest) -> HttpResponse:
    return HttpResponse('<h1>About</h1>')

def greeting(
        request: HttpRequest,
        name: str
    ) -> HttpResponse:
    
    return HttpResponse(f'<h1>hello, {name.title()}</h1>')

def products_view(
        request: HttpRequest,
        product_id: int
    ) -> HttpResponse:
    
    return JsonResponse({'message': 'ok'})