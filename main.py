
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from google import genai
import os


if not os.getenv("GEMINI_API_KEY"):
    raise ValueError(
        "Erro: A variável de ambiente GEMINI_API_KEY não está configurada. "
        "Por favor, configure sua chave no terminal antes de rodar o servidor."
    )

try:
    
    client = genai.Client()
    MODEL_NAME = "gemini-2.5-flash"
except Exception as e:
    raise RuntimeError(f"Erro ao inicializar o cliente Gemini: {e}")


app = FastAPI(
    title="Assistente LLM Especializado em Python",
    description="Microserviço em FastAPI integrado com o modelo Gemini para ser um assistente de código Python.",
    version="1.0.0",
)



class ChatInput(BaseModel):
    """Define o formato de entrada JSON para a rota /chat."""
   
    message: str = Field(..., description="A pergunta ou mensagem do usuário.")
    
    history: list[dict] = Field([], description="Histórico da conversa (opcional).")


class ChatOutput(BaseModel):
    """Define o formato de saída JSON da API."""
    response: str = Field(..., description="A resposta gerada pelo modelo de IA.")
    model_used: str = Field(MODEL_NAME, description="O nome do modelo Gemini utilizado.")


@app.post(
    "/chat",
    response_model=ChatOutput, 
    status_code=status.HTTP_200_OK,
    summary="Obtém a resposta do assistente especializado",
)
async def process_chat(input_data: ChatInput):
    """
    Recebe a mensagem do usuário, envia para o Gemini e retorna a resposta.
    O assistente é configurado para ser especializado em boas práticas de Python.
    """
    try:
       
        system_instruction = (
            "Você é um assistente especializado em boas práticas de programação Python. "
            "Responda de forma concisa e sempre que possível, forneça exemplos de código Python."
        )

        
        contents = input_data.history + [
            {"role": "user", "parts": [{"text": input_data.message}]} 
        ]
        
        
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=genai.types.GenerateContentConfig(
                system_instruction=system_instruction
            )
        )
        
        
        return ChatOutput(
            response=response.text,
            model_used=MODEL_NAME
        )

    
    except genai.errors.APIError as e:
        
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Erro na comunicação com a IA: {e}. Verifique sua chave API."
        )
    except Exception as e:
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno no servidor: {str(e)}"
        )