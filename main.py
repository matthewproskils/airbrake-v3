try:
    import main_loop.py
except Exception as e:
    import sys
    sys.print_exception(e)
    while True:
        pass  # halt safely

