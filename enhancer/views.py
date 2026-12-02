import os
import cloudinary
import cloudinary.uploader
from django.shortcuts import render
from django.http import JsonResponse

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET"),
    secure=True
)

def home(request):
    return render(request, 'index.html')

def enhance_photo(request):
    if request.method == "POST" and request.FILES.get("image"):
        uploaded_image = request.FILES["image"]
        try:
            # Upload and apply AI enhancement + upscaling automatically
            result = cloudinary.uploader.upload(
                uploaded_image,
                transformation=[
                    {"effect": "enhance"},
                    {"effect": "upscale"}
                ]
            )
            return JsonResponse({"enhanced_url": result["secure_url"]})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "No image provided"}, status=400)
