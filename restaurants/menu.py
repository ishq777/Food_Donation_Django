from django.http import HttpResponse
from pypdf import PdfReader # Use 'PyPDF2' if using the older version

def extract_pdf_text(request):
    if request.method == 'POST' and request.FILES.get('pdf_file'):
        pdf_file = request.FILES['pdf_file']
        
        # Read the uploaded PDF file
        reader = PdfReader(pdf_file)
        
        text = ""
        for page in reader.pages:
            text += page.extract_text()
            
        return HttpResponse(f"Extracted Text: {text}")
