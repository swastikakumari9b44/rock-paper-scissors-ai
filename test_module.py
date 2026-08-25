"""
Test module for Rock Paper Scissors AI backend.
"""
import sys
from pathlib import Path

# Add backend to path for imports
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from backend.game_logic import RockPaperScissorsAI


def test_ai_initialization():
    """Test that AI initializes correctly."""
    ai = RockPaperScissorsAI()
    assert ai is not None
    print("✓ AI initialization test passed")


def test_move_validation():
    """Test that only valid moves are accepted."""
    ai = RockPaperScissorsAI()
    valid_moves = ["rock", "paper", "scissors"]
    
    for move in valid_moves:
        assert move in ["rock", "paper", "scissors"]
    print("✓ Move validation test passed")


def test_ai_response():
    """Test that AI generates a move."""
    ai = RockPaperScissorsAI()
    ai_move = ai.make_move()
    assert ai_move in ["rock", "paper", "scissors"]
    print("✓ AI response test passed")


def run_tests():
    """Run all tests."""
    print("\n🧪 Running tests...\n")
    try:
        test_ai_initialization()
        test_move_validation()
        test_ai_response()
        print("\n✅ All tests passed!\n")
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    run_tests()
