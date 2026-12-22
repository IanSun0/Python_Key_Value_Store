def parse(line):
    parts = line.split()
    if not parts:
        return None
    return parts[0].upper(), parts[1:]