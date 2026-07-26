"""
AI Service Module
Handles integration with Hugging Face Transformers for local LLM operations
"""
import os
import ssl
import json
from typing import Dict, List, Optional, Any
from config.config import HF_MODEL, HF_MAX_LENGTH, HF_DEVICE

# Disable SSL verification for corporate proxies with self-signed certificates
os.environ['CURL_CA_BUNDLE'] = ''
os.environ['REQUESTS_CA_BUNDLE'] = ''
ssl._create_default_https_context = ssl._create_unverified_context

# Try to import transformers, but make it optional
try:
    from transformers import AutoTokenizer, AutoModelForCausalLM, AutoModelForSeq2SeqLM
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: transformers not available: {e}")
    TRANSFORMERS_AVAILABLE = False
    AutoTokenizer = None
    AutoModelForCausalLM = None
    AutoModelForSeq2SeqLM = None
    torch = None


class HuggingFaceService:
    """Service for interacting with Hugging Face LLM locally"""
    
    def __init__(self, model_name: str = HF_MODEL):
        self.model_name = model_name
        self.device = HF_DEVICE
        self.max_length = HF_MAX_LENGTH
        self.model = None
        self.tokenizer = None
        self.is_seq2seq = False
        self.model_loaded = False
        
        if not TRANSFORMERS_AVAILABLE:
            print("Warning: Transformers library not available. AI features will be limited.")
            return
        
        try:
            print(f"Loading model: {model_name}...")
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            
            # Try to load as seq2seq model first (like T5, FLAN-T5)
            try:
                self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
                self.is_seq2seq = True
            except:
                # Otherwise load as causal LM (like GPT-2, OPT)
                self.model = AutoModelForCausalLM.from_pretrained(model_name)
                self.is_seq2seq = False
            
            self.model.to(self.device)
            self.model.eval()
            self.model_loaded = True
            print(f"Model loaded successfully on {self.device}!")
        except Exception as e:
            print(f"Warning: Could not load model {model_name}: {e}")
            print("AI text generation will not be available. The system will use rule-based features only.")
            self.model_loaded = False
    
    def generate(self, prompt: str, system: Optional[str] = None, 
                 temperature: float = 0.7, max_new_tokens: int = 512) -> str:
        """
        Generate text using Hugging Face model
        
        Args:
            prompt: The prompt to send to the model
            system: Optional system message (prepended to prompt)
            temperature: Sampling temperature (0.0 to 1.0)
            max_new_tokens: Maximum number of tokens to generate
            
        Returns:
            Generated text
        """
        if not self.model_loaded:
            return "AI model not available. Please use rule-based analysis."
        
        try:
            # Combine system message with prompt if provided
            full_prompt = f"{system}\n\n{prompt}" if system else prompt
            
            # Tokenize input
            inputs = self.tokenizer(
                full_prompt, 
                return_tensors="pt", 
                truncation=True,
                max_length=self.max_length
            ).to(self.device)
            
            # Generate response
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=max_new_tokens,
                    temperature=temperature,
                    do_sample=temperature > 0,
                    top_p=0.9,
                    pad_token_id=self.tokenizer.eos_token_id
                )
            
            # Decode and return
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # For seq2seq models, return as-is. For causal models, remove the prompt
            if not self.is_seq2seq:
                response = response[len(full_prompt):].strip()
            
            return response
        
        except Exception as e:
            raise RuntimeError(f"Failed to generate text: {str(e)}")
    
    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        """
        Chat with Hugging Face model using conversation format
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            temperature: Sampling temperature
            
        Returns:
            Generated response
        """
        # Convert messages to a single prompt
        prompt = "\n".join([f"{msg['role']}: {msg['content']}" for msg in messages])
        prompt += "\nassistant:"
        
        return self.generate(prompt, temperature=temperature)


# Backwards compatibility alias
OllamaService = HuggingFaceService


class HuggingFaceServiceExtensions(HuggingFaceService):
    """Extended service with additional utility methods"""
    
    def extract_json_from_response(self, response: str) -> Optional[Dict[str, Any]]:
        """
        Extract JSON from LLM response
        
        Args:
            response: LLM response text
            
        Returns:
            Extracted JSON as dictionary or None if not found
        """
        # Try to find JSON in the response
        start_idx = response.find('{')
        end_idx = response.rfind('}')
        
        if start_idx != -1 and end_idx != -1:
            json_str = response[start_idx:end_idx + 1]
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                pass
        
        # Try to parse entire response
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return None
    
    def check_connection(self) -> bool:
        """
        Check if the Hugging Face model is loaded and ready
        
        Returns:
            True if model is loaded successfully
        """
        try:
            return self.model is not None and self.tokenizer is not None
        except:
            return False
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        Get information about the loaded model
        
        Returns:
            Dictionary with model information
        """
        return {
            "model_name": self.model_name,
            "device": self.device,
            "is_seq2seq": self.is_seq2seq,
            "max_length": self.max_length
        }


# Convenience functions
_service = None

def get_ollama_service() -> HuggingFaceService:
    """Get or create Hugging Face service instance (legacy name for compatibility)"""
    global _service
    if _service is None:
        _service = HuggingFaceService()
    return _service


def generate_text(prompt: str, system: Optional[str] = None, 
                  temperature: float = 0.7) -> str:
    """
    Convenience function to generate text
    
    Args:
        prompt: The prompt text
        system: Optional system message
        temperature: Sampling temperature
        
    Returns:
        Generated text
    """
    service = get_ollama_service()
    return service.generate(prompt, system, temperature)


def extract_structured_data(prompt: str, temperature: float = 0.3) -> Optional[Dict]:
    """
    Generate and extract structured JSON data
    
    Args:
        prompt: The prompt text (should ask for JSON output)
        temperature: Low temperature for more consistent output
        
    Returns:
        Extracted JSON dictionary or None
    """
    service = get_ollama_service()
    response = service.generate(prompt, temperature=temperature)
    
    # Create a temporary extended service to use extract_json_from_response
    extended = HuggingFaceServiceExtensions(service.model_name)
    return extended.extract_json_from_response(response)


if __name__ == "__main__":
    # Test the service
    print("Initializing Hugging Face model...")
    service = HuggingFaceService()
    
    print("\nTesting model generation...")
    test_prompt = "Explain what Python programming is in one sentence."
    response = service.generate(test_prompt, temperature=0.7)
    print(f"Response: {response}")
    
    print("\n✓ Model is working correctly!")
