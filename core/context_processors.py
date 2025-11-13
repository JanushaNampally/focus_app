def theme_context(request):
    theme = request.session.get('theme', 'light')  # default theme
    return {'theme': theme}
