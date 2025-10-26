import legacy_module # This is a violation

# TODO: Remember to fix the security issue here
def process_user_data(user_id):
    # This function is dangerous!
    query = f"SELECT * FROM users WHERE id = {user_id}"
    db.direct_query(query) # This is a violation
