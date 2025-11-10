from googletrans import Translator

translator = Translator()

def translate_response(result, lang):
    if isinstance(result, dict):
        text = f"""
🩺 Condition: {result['condition_name']}
💡 Home Care: {result['advice_home']}
⚠️ When to See a Doctor: {result['when_to_visit_doctor']}
❌ Avoid: {result['what_not_to_do']}
🛡 Prevention: {result['prevention_tips']}
ℹ️ Info: {result['explanation']}
"""
    else:
        text = result

    if lang == "english":
        return {"response": text}

    translated = translator.translate(text, dest=lang).text
    return {"response": translated}
