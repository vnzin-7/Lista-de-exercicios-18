# core/views.py

from django.http import HttpResponse

def arquivo(request, nome_arquivo, extensao):
    """
    Recebe o nome do arquivo e a extensão. A Regex garante que a extensão
    seja apenas .pdf, .txt ou .docx.
    """
    
    nome_completo = f"{nome_arquivo}.{extensao}"
    
    mensagem = f"Validado! Pronto para processar o arquivo: {nome_completo}"
    
    # Em uma aplicação real, você faria o processamento ou download 
    # seguro deste arquivo.
    return HttpResponse(f"<h1>{mensagem}</h1>")