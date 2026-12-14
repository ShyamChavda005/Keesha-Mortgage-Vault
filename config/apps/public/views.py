from django.shortcuts import render

MORTGAGE_SERVICES = [
    {
        'tag': 'FTB',
        'name': 'First-Time Buyers',
        'description': (
            'Step-by-step guidance from deposit planning and Agreement in '
            'Principle through to completion.'
        ),
    },
    {
        'tag': 'Remortgage',
        'name': 'Remortgage',
        'description': (
            'Review your current deal before it reverts to a standard variable '
            'rate and explore new lender options.'
        ),
    },
    {
        'tag': 'BTL',
        'name': 'Buy-to-Let',
        'description': (
            'Tailored mortgage pathways for individual landlords and property '
            'investors across the UK.'
        ),
    },
    {
        'tag': 'Protection',
        'name': 'Protection',
        'description': (
            'Life insurance, critical illness cover, and income protection '
            'structured around your mortgage commitment.'
        ),
    },
]


def home(request):
    """Render the public landing page with mortgage service highlights."""
    return render(request, 'home.html', {'services': MORTGAGE_SERVICES})


def about(request):
    """Render the About page."""
    return render(request, 'about.html')


def mortgage(request):
    """Render the Mortgage Services page."""
    return render(request, 'mortgage.html', {'services': MORTGAGE_SERVICES})


def contact(request):
    """Render the Contact / Book Consultation page."""
    return render(request, 'contact.html')
