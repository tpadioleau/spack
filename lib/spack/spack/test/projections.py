# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from datetime import date

import spack.concretize
import spack.projections
import spack.spec


def test_projection_expansion(mock_packages, monkeypatch):
    """Test that env variables and spack config variables are expanded in projections"""

    monkeypatch.setenv("FOO_ENV_VAR", "test-string")
    projections = {"all": "{name}-{version}/$FOO_ENV_VAR/$date"}
    spec = spack.spec.Spec("fake@1.0")
    projection = spack.projections.get_projection(projections, spec)
    assert "{name}-{version}/test-string/%s" % date.today().strftime("%Y-%m-%d") == projection


def test_projection_for_spec_from_unknown_namespace(mock_packages, config):
    """Selecting a projection does not need the package class, so it works for concrete specs
    whose namespace is not registered anymore."""
    spec = spack.concretize.concretize_one("pkg-c")
    spec.namespace = "not_a_registered_namespace"
    spec._package = None
    projections = {"mpi": "{name}-mpi", "^zlib": "{name}-zlib", "all": "{name}-{hash}"}
    assert spack.projections.get_projection(projections, spec) == "{name}-{hash}"
