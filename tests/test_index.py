from reading_list import create_app


def test_a_new_list_is_empty():
    answer = create_app().test_client().get("/")
    assert answer.json == {"books": []}
