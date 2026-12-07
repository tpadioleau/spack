# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
"""Tests for concretizer:version_selection (newest vs. minimal)."""
import pytest

import spack.util.spack_yaml as syaml
from spack.concretize import concretize_one

pytestmark = pytest.mark.usefixtures("mock_packages")


@pytest.fixture(params=["newest", "minimal"])
def version_selection(request, mutable_config):
    mutable_config.set("concretizer:version_selection", request.param)
    return request.param


@pytest.mark.parametrize(
    "spec_str,expected",
    [
        # middle depends on bottom@2.1:, root adds bottom@:2
        ("cumulative-vrange-root", {"newest": "2.2", "minimal": "2.1"}),
        # only a lower bound: newest picks the latest, minimal picks the floor
        ("cumulative-vrange-middle", {"newest": "3.0", "minimal": "2.1"}),
        # a lower bound coming from the spec literal raises the floor
        (
            "cumulative-vrange-middle ^cumulative-vrange-bottom@2.2:",
            {"newest": "3.0", "minimal": "2.2"},
        ),
    ],
)
def test_minimal_version_selection_on_dependencies(spec_str, expected, version_selection):
    s = concretize_one(spec_str)
    assert s["cumulative-vrange-bottom"].satisfies(f"@={expected[version_selection]}")


def test_minimal_version_selection_keeps_newest_for_roots(version_selection):
    """Roots are what the user asks for, so they keep the default preference"""
    assert concretize_one("cumulative-vrange-bottom@2.1:").satisfies("@=3.0")


def test_minimal_version_selection_without_lower_bound(version_selection):
    """Dependencies without any lower bound fall back to the newest version"""
    s = concretize_one("mpileaks")
    assert s["callpath"].satisfies("@=1.0")


def test_minimal_version_selection_floor_from_requirement(version_selection, mutable_config):
    """A lower bound from a packages.yaml requirement counts as a floor"""
    conf = syaml.load_config(
        """\
packages:
  callpath:
    require: "@0.9:"
"""
    )
    mutable_config.set("packages", conf["packages"])
    s = concretize_one("mpileaks")
    expected = "0.9" if version_selection == "minimal" else "1.0"
    assert s["callpath"].satisfies(f"@={expected}")
