import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Django not found.") from exc
    
    # This force-starts the server at 8000
    if len(sys.argv) == 1:
        execute_from_command_line(['manage.py', 'runserver', '--noreload'])
    else:
        execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()