# crustdb-cqlsh

## CRustDB fork

This repository is the CRustDB fork of
[scylla-cqlsh](https://github.com/scylladb/scylla-cqlsh), the standalone
packaging of the Apache Cassandra `cqlsh` client. It starts from upstream
release `v6.0.36-scylla` and adds:

- native Unix-socket connections: `cqlsh /path/to/maintenance.sock` reaches a
  node's maintenance socket, and COPY workers keep using that socket
  (`cqlshlib/unix_socket.py`);
- the `-k` keyspace on control-only sessions, SOURCE in an isolated
  connection, and ordinary per-host pools so that USE holds on every
  connection;
- cleanup of the connections a shell owns when its initialization fails, and
  of the root connection when the command loop exits;
- a prompt reset after dropping the selected keyspace (Apache
  CASSANDRA-21548);
- the installed `cassandra-driver` instead of a driver bundled with cqlsh, so
  the [CRustDB Python driver](https://github.com/crustdb/crustdb-python-driver)
  and its sharding support are used;
- packaging as `crustdb-cqlsh`, depending on `cassandra-driver` rather than
  `scylla-driver`, with versions taken from tags such as `v6.0.36+crustdb.1`.
- SOURCE and `--file` input opened with the built-in `open()` rather than
  `codecs.open()`, which Python 3.14 deprecates.

Install it next to the CRustDB driver:

```sh
pip install "cassandra-driver @ git+https://github.com/crustdb/crustdb-python-driver.git@v3.30.1+crustdb.2"
pip install "crustdb-cqlsh @ git+https://github.com/crustdb/crustdb-cqlsh.git@v6.0.36+crustdb.3"
cqlsh 127.0.0.1 9042
```

The upstream README follows.

# scylla-cqlsh

Command line tool to connect to [scylladb](http://www.scylladb.com) (or Apache Cassandra)

A fork of the cqlsh tool from https://github.com/apache/cassandra

![Libraries.io dependency status for latest release](https://img.shields.io/librariesio/release/pypi/scylla-cqlsh)
![GitHub branch checks state](https://img.shields.io/github/checks-status/scylladb/scylla-cqlsh/master)
![PyPI](https://img.shields.io/pypi/v/scylla-cqlsh)

# Quickstart

```bash
pip install scylla-cqlsh

cqlsh ${SCYLLA_HOST} -e 'SELECT * FROM system.local'

# or just using it interactively
cqlsh ${SCYLLA_HOST} 

# running with docker image interactively
docker run -it scylladb/scylla-cqlsh ${SCYLLA_HOST}
```



# Contributing

Feel free to open a PR/issues with suggestion and improvement
Try covering you suggested change with a test, and the instruction 
for running tests are below

## Testing

Dependent 
* python 2.7/3.x (recommend virtualenv)
* minimum java8

```bash
pip install -e .
pip install -r pylib/requirements.txt

# run scylla with docker
docker run  -d scylladb/scylla:latest --cluster-name test

export DOCKER_ID=$(docker run -d scylladb/scylla:latest --cluster-name test)
export CQL_TEST_HOST=$(docker inspect --format='{{ .NetworkSettings.IPAddress }}' ${DOCKER_ID})
while ! nc -z ${CQL_TEST_HOST} 9042; do   
  sleep 0.1 # wait for 1/10 of the second before check again
done
          
 
# run scylla with CCM
ccm create cqlsh_cluster -n 1 --scylla --version unstable/master:latest
ccm start

pytest
```

## Build from source

```bash
pip install build
# optionally can disable the usage of cython
# export CQLSH_NO_CYTHON=true
python -m build -w
...
Successfully built scylla_cqlsh-6.0.24.dev0+gb09bc79361.d20240910-py3-none-any.whl
```

## Creation of the repo

A reference on how this we forked out of cassandra repo
So we can repeat the process if we want to bring change back it

```bash
git clone  -b trunk --single-branch git@github.com:apache/cassandra.git
sudo apt-get install git-filter-repo
cd cassandra

git filter-repo --path bin/cqlsh --path bin/cqlsh.py --path pylib/
```
