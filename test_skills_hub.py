import pytest
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).parent))

from skills_hub import SkillsHub, Skill, PLATFORM_CONFIGS, DEFAULT_SKILLS


class TestSkill:
    """Test the Skill class."""

    def test_skill_initialization(self, tmp_path):
        """Test skill can be initialized."""
        skill_path = tmp_path / "test-skill"
        skill_path.mkdir()
        skill_file = skill_path / "SKILL.md"
        skill_file.write_text("""---
name: test-skill
description: A test skill
---

# Test Skill
Test content
""")

        skill = Skill(skill_path)
        assert skill.name == "test-skill"
        assert skill.display_name == "test-skill"
        assert skill.metadata["description"] == "A test skill"

    def test_skill_without_frontmatter(self, tmp_path):
        """Test skill without frontmatter."""
        skill_path = tmp_path / "test-skill"
        skill_path.mkdir()
        skill_file = skill_path / "SKILL.md"
        skill_file.write_text("# Test Skill\nNo frontmatter")

        skill = Skill(skill_path)
        assert skill.name == "test-skill"
        assert skill.description == ""


class TestSkillsHub:
    """Test the SkillsHub class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.hub = SkillsHub()

    def test_get_platform_config(self):
        """Test platform configuration retrieval."""
        config = self.hub.get_platform_config("claude-code")
        assert config["name"] == "Claude Code"
        assert "skills" in config["user_skills_dir"]

    def test_search_skills(self):
        """Test skill search functionality."""
        results = self.hub.search_skills("git")
        assert len(results) > 0
        assert any("git" in r["name"].lower() or "git" in r["description"].lower() for r in results)

    def test_search_skills_no_results(self):
        """Test search returns empty for non-matching query."""
        results = self.hub.search_skills("xyznonexistent123")
        assert len(results) == 0

    def test_default_skills_exist(self):
        """Test that default skills are defined."""
        assert len(DEFAULT_SKILLS) > 0
        skill_ids = [s["id"] for s in DEFAULT_SKILLS]
        assert "project-memory" in skill_ids
        assert "git-helper" in skill_ids

    def test_install_skill_not_found(self):
        """Test installing non-existent skill."""
        with patch.object(self.hub, 'get_user_skills_dir') as mock_dir:
            mock_dir.return_value = Path("/tmp/test-skills")
            result = self.hub.install_skill("nonexistent-skill-xyz")
            assert result is False

    def test_uninstall_skill_not_installed(self):
        """Test uninstalling non-installed skill."""
        with patch.object(self.hub, 'get_user_skills_dir') as mock_dir:
            mock_dir.return_value = Path("/tmp/test-skills")
            result = self.hub.uninstall_skill("nonexistent-skill-xyz")
            assert result is False


class TestPlatformConfigs:
    """Test platform configurations."""

    def test_all_platforms_have_required_fields(self):
        """Ensure all platforms have required configuration fields."""
        required_fields = ["user_skills_dir", "project_skills_dir", "name"]

        for platform, config in PLATFORM_CONFIGS.items():
            for field in required_fields:
                assert field in config, f"Platform {platform} missing {field}"

    def test_platform_names_are_valid(self):
        """Check the display name for each supported platform."""
        expected = {
            "claude-code": "Claude Code",
            "codebuddy": "CodeBuddy",
            "opencode": "OpenCode",
            "gemini-cli": "Gemini CLI",
            "cursor": "Cursor",
        }
        assert {key: config["name"] for key, config in PLATFORM_CONFIGS.items()} == expected


class TestSkillCatalog:
    """Test skill catalog integrity."""

    def test_all_skills_have_required_fields(self):
        """Ensure all catalog skills have required fields."""
        required_fields = ["id", "name", "description", "category", "author"]

        for skill in DEFAULT_SKILLS:
            for field in required_fields:
                assert field in skill, f"Skill {skill.get('id', 'unknown')} missing {field}"

    def test_all_skills_supported_platforms(self):
        """Ensure all skills list supported platforms."""
        for skill in DEFAULT_SKILLS:
            assert "platforms" in skill
            assert len(skill["platforms"]) > 0
            for platform in skill["platforms"]:
                assert platform in PLATFORM_CONFIGS

    def test_unique_skill_ids(self):
        """Ensure all skill IDs are unique."""
        skill_ids = [s["id"] for s in DEFAULT_SKILLS]
        assert len(skill_ids) == len(set(skill_ids))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
