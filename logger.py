def log_build_status(status, details=""):
    """
    Logs build status. Simulates logging dependency.
    Fails if status is invalid.
    """
    valid_statuses = ['success', 'fail']
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}': Log cannot be written!")
    print(f"BUILD LOG: Status={status}, Details={details}")

# Test
if __name__ == "__main__":
    log_build_status('success', 'All deps resolved')
    # log_build_status('unknown')  # Uncomment to fail
