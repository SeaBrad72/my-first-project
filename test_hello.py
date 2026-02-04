from hello import greet

def test_greet():
    assert greet("Alice") == "Hello, Alice!"
    print("✅ greet test passed")

if __name__ == "__main__":
    test_greet()
    print("🎉 Test passed!")
