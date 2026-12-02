# Copyright CrustDB Tech Ltd.
# SPDX-License-Identifier: Apache-2.0

"""Native local transport shared by the shell and its COPY workers."""

from cassandra.cluster import ControlConnectionQueryFallback
from cassandra.connection import EndPointFactory, UnixSocketEndPoint


class UnixSocketEndPointFactory(EndPointFactory):
    """Keep metadata discovery on the same local maintenance socket."""

    def __init__(self, path):
        self.endpoint = UnixSocketEndPoint(path)

    def create(self, row):
        return self.endpoint


def cluster_options(path):
    """Use the local control connection even before system.local is complete."""
    return {
        'contact_points': (UnixSocketEndPoint(path),),
        'endpoint_factory': UnixSocketEndPointFactory(path),
        'allow_control_connection_query_fallback': ControlConnectionQueryFallback.SkipPoolCreation,
    }


def connect_session(cluster, keyspace=None):
    """Select the initial keyspace on a control-only connection as well."""
    session = cluster.connect(keyspace)
    if keyspace and cluster.allow_control_connection_query_fallback == ControlConnectionQueryFallback.SkipPoolCreation:
        session.set_keyspace(keyspace)
    return session
