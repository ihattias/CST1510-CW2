import pytest
from players import Player, load_players
from auth import hash_password, verify_password, register_user, login_user
from database import (
    create_tables,
    add_favourite,
    get_favourites,
    update_favourite,
    delete_favourite
)


# Create a separate database for testing
@pytest.fixture
def test_database(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_tables()
    assert register_user("testuser", "Football123")


# Test 1: Goal contributions
def test_goal_contributions():
    player = Player("Mohamed Salah", "Liverpool", 29, 18)
    assert player.goal_contributions() == 47


# Test 2: Load football dataset
def test_load_players():
    players = load_players()
    assert players.shape == (562, 8)


# Test 3: Check for missing data
def test_clean_data():
    players = load_players()
    assert players.isnull().sum().sum() == 0


# Test 4: Missing CSV file
def test_missing_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with pytest.raises(ValueError):
        load_players()


# Test 5: Password hashing
def test_password_hashing():
    password = "Football123"
    hashed = hash_password(password)

    assert hashed != password.encode()
    assert verify_password(password, hashed)


# Test 6: Incorrect password
def test_incorrect_password():
    hashed = hash_password("Football123")
    assert not verify_password("WrongPassword", hashed)


# Test 7: User registration
def test_registration(test_database):
    assert register_user("newuser", "Football123")


# Test 8: Duplicate username
def test_duplicate_username(test_database):
    assert not register_user("testuser", "Football123")


# Test 9: Invalid registration details
def test_invalid_registration(test_database):
    assert not register_user("", "Football123")
    assert not register_user("newuser", "123")


# Test 10: Successful login
def test_successful_login(test_database):
    assert login_user("testuser", "Football123")


# Test 11: Failed login
def test_failed_login(test_database):
    assert not login_user("testuser", "WrongPassword")
    assert not login_user("unknownuser", "Football123")


# Test 12: Create and read favourites
def test_add_favourite(test_database):
    add_favourite("testuser", "Mohamed Salah", "Liverpool", "Great player")

    favourites = get_favourites("testuser")

    assert len(favourites) == 1
    assert favourites[0][1] == "Mohamed Salah"
    assert favourites[0][2] == "Liverpool"


# Test 13: Update favourite
def test_update_favourite(test_database):
    add_favourite("testuser", "Mohamed Salah", "Liverpool", "Original note")

    favourite_id = get_favourites("testuser")[0][0]

    update_favourite("testuser", favourite_id, "Updated note")

    assert get_favourites("testuser")[0][3] == "Updated note"


# Test 14: Delete favourite
def test_delete_favourite(test_database):
    add_favourite("testuser", "Mohamed Salah", "Liverpool", "Great player")

    favourite_id = get_favourites("testuser")[0][0]

    delete_favourite("testuser", favourite_id)

    assert get_favourites("testuser") == []


# Test 15: User isolation
def test_user_isolation(test_database):
    register_user("anotheruser", "Football123")

    add_favourite("testuser", "Mohamed Salah", "Liverpool", "Original note")

    favourite_id = get_favourites("testuser")[0][0]

    assert get_favourites("anotheruser") == []

    update_favourite("anotheruser", favourite_id, "Changed note")
    delete_favourite("anotheruser", favourite_id)

    assert len(get_favourites("testuser")) == 1
    assert get_favourites("testuser")[0][3] == "Original note"