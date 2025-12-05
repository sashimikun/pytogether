from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .trie import Trie
from .ai_service import ai_service

# Global Trie instance for caching (simplified)
# In a real app, you might want a Trie per project or handle it differently.
# Here we will use the Trie to filter results from AI or store common keywords.
global_trie = Trie()
common_keywords = ["import", "from", "def", "class", "return", "print", "if", "else", "elif", "for", "while"]
for kw in common_keywords:
    global_trie.insert(kw)

@api_view(['POST'])
@permission_classes([AllowAny]) # Allow any for now to ease testing
def autocomplete_view(request):
    data = request.data
    code_context = data.get('code', '')
    cursor_offset = data.get('cursor_offset', 0)

    # Simple logic:
    # 1. Get word at cursor
    # 2. Check Trie for matches
    # 3. Call AI for more context-aware suggestions

    # 1. Get partial word
    # This is a bit naive, ideally the frontend sends the current word being typed
    # But let's try to extract it from code_context if possible, or just rely on what's sent.

    # For now, let's assume the frontend sends the prefix or we just use AI.
    # The prompt "Use Trie" suggests we should use it.

    # Let's use AI to generate suggestions, and maybe Trie to filter or rank them?
    # Or: Use Trie for fast local-like completion (keywords) and AI for smart completion.

    # Extract last word
    try:
        current_text_before_cursor = code_context[:cursor_offset]
        words = current_text_before_cursor.split()
        if words:
            last_word = words[-1]
        else:
            last_word = ""
    except:
        last_word = ""

    trie_suggestions = []
    if last_word:
        trie_suggestions = global_trie.search(last_word)

    # Call AI
    ai_suggestions = ai_service.get_suggestions(code_context, cursor_offset)

    # Combine results
    # We might want to add AI suggestions to the Trie for future use?
    for suggestion in ai_suggestions:
        # If suggestion is a single word/token, add to Trie
        if " " not in suggestion:
             global_trie.insert(suggestion)

    return Response({
        "suggestions": list(set(trie_suggestions + ai_suggestions))
    })
