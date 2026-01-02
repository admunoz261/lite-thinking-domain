import json
import hashlib
from textblob import TextBlob

class ProductAnalysisService:
    """
    Servicio de Dominio.
    Contiene lógica pura de negocio independiente del framework web.
    """
    
    @staticmethod
    def generate_smart_tags(features_text):
        """
        Analiza el texto de las características del producto y retorna tags
        usando Procesamiento de Lenguaje Natural (NLP).
        """
        if not features_text:
            return []
        
        # Procesamos el texto con la librería de IA TextBlob
        blob = TextBlob(features_text)
        
        # 1. Extraemos frases nominales (sustantivos clave)
        tags = list(blob.noun_phrases)
        
        # 2. Análisis de sentimiento:
        # Si la polaridad es positiva (> 0.5), agregamos etiquetas de venta
        if blob.sentiment.polarity > 0.5:
            tags.append("Top Quality")
            tags.append("Recommended")
            
        # Retornamos una lista única eliminando duplicados
        return list(set(tags))
    
class IntegrityService:
    """Servicio de Dominio: Lógica tipo Blockchain"""

    @staticmethod
    def generate_block_hash(product_data):
        """
        Genera un hash SHA-256 basado en los datos críticos del producto.
        Si estos datos cambian, el hash no coincidirá (principio de inmutabilidad).
        """
        # Ordenamos las llaves para asegurar consistencia
        encoded_data = json.dumps(product_data, sort_keys=True).encode()
        return hashlib.sha256(encoded_data).hexdigest()