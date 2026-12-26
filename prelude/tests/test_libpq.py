#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7fcf0698

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_libpq.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Database.PostgreSQL.LibPQ, on a PostgreSQL server that's started for
them (without one, only the tests that don't need any are run).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import threading  #6 (line in Coconut source)
import time  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

import pytest  #10 (line in Coconut source)

from prelude import Just  #12 (line in Coconut source)
from prelude import nothing  #12 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Auth import md5_password  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Auth import saslprep  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import ConninfoError  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import parse_conninfo  #16 (line in Coconut source)
from prelude.System.IO import ReadMode  #17 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #17 (line in Coconut source)
from prelude.System.Timeout import timeout  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #20 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #20 (line in Coconut source)
from prelude.tests.postgres_server import needs_postgres  #20 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as PQ  #21 (line in Coconut source)


USERS = [  #24 (line in Coconut source)
    ("scram", "pencil", "scram-sha-256"),  #25 (line in Coconut source)
    ("md5", "crayon", "md5"),  #26 (line in Coconut source)
    ("plain", "chalk", "scram-sha-256"),  #27 (line in Coconut source)
    ("secure", "ⅸ\u00a0marker", "scram-sha-256")]  #28 (line in Coconut source)


def _add_user(connstr: str, user: (_coconut.typing.Tuple[str, str, str])) -> None:  #32 (line in Coconut source)
    name, password, encryption = user  #33 (line in Coconut source)
    opened = unIO(PQ.connectdb(connstr))  #34 (line in Coconut source)
    run(opened, f"SET password_encryption = '{encryption}'")  #35 (line in Coconut source)
    assert (  #36 (line in Coconut source)
        run(opened, f"CREATE ROLE {name} LOGIN PASSWORD '{password}'").status  #37 (line in Coconut source)
        == PQ.CommandOk())  #38 (line in Coconut source)
    unIO(PQ.finish(opened))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_user)  #32 (line in Coconut source)


@pytest.fixture(scope="module")  #43 (line in Coconut source)
def server() -> _coconut.typing.Iterable[T.Any]:  #44 (line in Coconut source)
    if not can_run:  #45 (line in Coconut source)
        pytest.skip("there's no PostgreSQL server")  #46 (line in Coconut source)
    with PostgresServer() as running:  #47 (line in Coconut source)
        consume(map(_coconut_partial(_add_user, running.connstr), USERS))  #48 (line in Coconut source)
        yield running  #49 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(server)  #43 (line in Coconut source)


@pytest.fixture  #52 (line in Coconut source)
def conn(server: T.Any) -> _coconut.typing.Iterable[T.Any]:  #53 (line in Coconut source)
    opened = unIO(PQ.connectdb(server.connstr))  #54 (line in Coconut source)
    yield opened  #55 (line in Coconut source)
    unIO(PQ.finish(opened))  #56 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(conn)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def run(conn: PQ.Connection, sql: str) -> PQ.Result:  #59 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(PQ.exec_(conn, sql))  #59 (line in Coconut source)


# Without a server:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #59 (line in Coconut source)


def test_conninfo() -> None:  #65 (line in Coconut source)
    assert parse_conninfo("host=a  port = 5433 password='it\\'s \\\\ here' dbname=''") == {  #66 (line in Coconut source)
        "host": "a", "port": "5433", "password": "it's \\ here", "dbname": ""}  #67 (line in Coconut source)
    assert parse_conninfo("postgresql://me:p%40ss@db.example:5433/app?sslmode=require&connect_timeout=3") == {  #69 (line in Coconut source)
        "user": "me",  #70 (line in Coconut source)
        "password": "p@ss",  #71 (line in Coconut source)
        "host": "db.example",  #72 (line in Coconut source)
        "port": "5433",  #73 (line in Coconut source)
        "dbname": "app",  #74 (line in Coconut source)
        "sslmode": "require", "connect_timeout": "3"}  #75 (line in Coconut source)
    assert parse_conninfo("postgres://[::1]/app")["host"] == "::1"  #77 (line in Coconut source)
    assert parse_conninfo("postgresql:///app?host=/var/run") == {  #78 (line in Coconut source)
        "dbname": "app", "host": "/var/run"}  #79 (line in Coconut source)
    assert parse_conninfo("postgresql://a:1,b:2/") == {"host": "a,b", "port": "1,2"}  #81 (line in Coconut source)
    assert [  #82 (line in Coconut source)
        type(raised(lambda: parse_conninfo(text)))  #83 (line in Coconut source)
        for text in ("host", "host=a colour=red", "host='a", "sslmode=maybe")  #84 (line in Coconut source)
        ] == [ConninfoError,] * 4  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conninfo)  #65 (line in Coconut source)


def test_passwords() -> None:  #88 (line in Coconut source)
    # (as in PostgreSQL's documentation: "md5", then md5(md5(password, user), salt))
    assert md5_password(b"postgres", b"secret", b"\x01\x02\x03\x04").startswith(b"md5")  #90 (line in Coconut source)
    assert len(md5_password(b"postgres", b"secret", b"\x01\x02\x03\x04")) == 35  #91 (line in Coconut source)
    # RFC 4013's examples
    assert [saslprep(text) for text in ("I\u00adX", "user", "USER", "\u00aa", "\u2168")] == [  #93 (line in Coconut source)
        "IX", "user", "USER", "a", "IX"]  #94 (line in Coconut source)


# With a server:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_passwords)  #88 (line in Coconut source)


@needs_postgres  #101 (line in Coconut source)
def test_smoke(server: T.Any) -> None:  #102 (line in Coconut source)
    conn = unIO(PQ.connectdb(server.connstr))  #103 (line in Coconut source)
    assert [unIO(about(conn)) for about in (PQ.db, PQ.user, PQ.host, PQ.port, PQ.status, PQ.transactionStatus)] == [  #104 (line in Coconut source)
        Just(b"postgres"),  #105 (line in Coconut source)
        Just(b"postgres"),  #106 (line in Coconut source)
        Just(server.folder.encode()),  #107 (line in Coconut source)
        Just(str(server.port).encode()),  #108 (line in Coconut source)
        PQ.ConnectionOk(), PQ.TransIdle()]  #109 (line in Coconut source)
    assert unIO(PQ.protocolVersion(conn)) == 3 and unIO(PQ.serverVersion(conn)) >= 100000  #111 (line in Coconut source)
    unIO(PQ.finish(conn))  #112 (line in Coconut source)
    assert unIO(PQ.status(conn)) == PQ.ConnectionBad()  #113 (line in Coconut source)
    unIO(PQ.finish(conn))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smoke)  #101 (line in Coconut source)


@needs_postgres  #117 (line in Coconut source)
def test_results(conn: PQ.Connection) -> None:  #118 (line in Coconut source)
    result = run(conn, "SELECT 1 AS a, 'x''y' AS b, NULL AS c")  #119 (line in Coconut source)
    assert result.status == PQ.TuplesOk() and result.rows == [[b"1", b"x'y", None],]  #120 (line in Coconut source)
    assert (PQ.ntuples(result), PQ.nfields(result)) == (1, 3)  #121 (line in Coconut source)
    assert [PQ.fname(result, i) for i in range(4)] == [  #122 (line in Coconut source)
        Just(b"a"), Just(b"b"), Just(b"c"), nothing]  #123 (line in Coconut source)
    assert PQ.fnumber(result, "b") == Just(1) and PQ.fnumber(result, "z") == nothing  #125 (line in Coconut source)
    assert PQ.getvalue(result, 0, 2) == nothing and PQ.getisnull(result, 0, 2)  #126 (line in Coconut source)
    assert run(conn, "CREATE TEMP TABLE t (a int)").status == PQ.CommandOk()  #127 (line in Coconut source)
    inserted = run(conn, "INSERT INTO t VALUES (1), (2)")  #128 (line in Coconut source)
    assert (PQ.cmdStatus(inserted), PQ.cmdTuples(inserted)) == (Just(b"INSERT 0 2"), Just(b"2")) or (  #129 (line in Coconut source)
        PQ.cmdTuples(inserted) == Just(2))  #130 (line in Coconut source)
    assert run(conn, "").status == PQ.EmptyQuery()  #132 (line in Coconut source)
    # the last of several is what there is
    assert run(conn, "SELECT 1; SELECT 2").rows == [[b"2",],]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #117 (line in Coconut source)


@needs_postgres  #137 (line in Coconut source)
def test_errors(conn: PQ.Connection) -> None:  #138 (line in Coconut source)
    result = run(conn, "SELECT * FROM nowhere")  #139 (line in Coconut source)
    assert result.status == PQ.FatalError()  #140 (line in Coconut source)
    assert PQ.resultErrorField(result, PQ.DiagSqlstate()) == Just(b"42P01")  #141 (line in Coconut source)
    assert PQ.resultErrorField(result, PQ.DiagStatementPosition()) == Just(b"15")  #142 (line in Coconut source)
    assert b'relation "nowhere" does not exist' in fromJust(  #143 (line in Coconut source)
        PQ.resultErrorMessage(result))  #144 (line in Coconut source)
    # and the connection still works
    assert run(conn, "SELECT 1").rows == [[b"1",],]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #137 (line in Coconut source)


@needs_postgres  #150 (line in Coconut source)
def test_parameters(conn: PQ.Connection) -> None:  #151 (line in Coconut source)
    result = unIO(PQ.execParams(  #152 (line in Coconut source)
        conn,  #153 (line in Coconut source)
        "SELECT $1::int + 1, $2::text",  #154 (line in Coconut source)
        [Just((PQ.Oid(0), b"41", PQ.Text())), nothing]))  #155 (line in Coconut source)
    assert result.rows == [[b"42", None],]  #157 (line in Coconut source)
    empty = unIO(PQ.execParams(  #158 (line in Coconut source)
        conn,  #159 (line in Coconut source)
        "SELECT ($1 :: bytea), ($2 :: bytea)",  #160 (line in Coconut source)
        [Just((PQ.Oid(17), b"", PQ.Binary())), Just((PQ.Oid(17), b"", PQ.Binary()))],  #161 (line in Coconut source)
        PQ.Binary()))  #162 (line in Coconut source)
    assert empty.rows == [[b"", b""],] and PQ.fformat(empty, 0) == PQ.Binary()  #164 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        unIO(PQ.prepare(conn, "double", "SELECT $1::int * 2")).status == PQ.CommandOk())  #166 (line in Coconut source)
    assert unIO(PQ.execPrepared(conn, "double", [Just((b"4", PQ.Text())),])).rows == [  #168 (line in Coconut source)
        [b"8",],]  #169 (line in Coconut source)
    described = unIO(PQ.describePrepared(conn, "double"))  #171 (line in Coconut source)
    assert (PQ.nparams(described), PQ.paramtype(described, 0)) == (1, PQ.Oid(23))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parameters)  #150 (line in Coconut source)


@needs_postgres  #175 (line in Coconut source)
def test_interrupted(conn: PQ.Connection) -> None:  #176 (line in Coconut source)
    start = time.monotonic()  #177 (line in Coconut source)
    assert unIO(timeout(200000, PQ.exec_(conn, "SELECT pg_sleep(10)"))) == nothing  #178 (line in Coconut source)
    assert run(conn, "SELECT 5").rows == [[b"5",],]  #179 (line in Coconut source)
    assert time.monotonic() - start < 5  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interrupted)  #175 (line in Coconut source)


@needs_postgres  #183 (line in Coconut source)
def test_copying(conn: PQ.Connection) -> None:  #184 (line in Coconut source)
    run(conn, "CREATE TEMP TABLE t (a int)")  #185 (line in Coconut source)
    assert run(conn, "COPY t FROM STDIN").status == PQ.CopyIn()  #186 (line in Coconut source)
    unIO(PQ.putCopyData(conn, b"7\n8"))  #187 (line in Coconut source)
    unIO(PQ.putCopyData(conn, b"9\n"))  #188 (line in Coconut source)
    assert unIO(PQ.putCopyEnd(conn)).commandTag == b"COPY 2"  #189 (line in Coconut source)
    assert run(conn, "COPY t TO STDOUT").status == PQ.CopyOut()  #190 (line in Coconut source)
    assert [unIO(PQ.getCopyData(conn)) for _ in range(3)] == [  #191 (line in Coconut source)
        PQ.CopyOutRow(b"7\n"), PQ.CopyOutRow(b"89\n"), PQ.CopyOutDone()]  #192 (line in Coconut source)
    assert unIO(PQ.getResult(conn)).commandTag == b"COPY 2"  #194 (line in Coconut source)
    # one that's left in the middle doesn't hurt the next query
    run(conn, "COPY t TO STDOUT")  #196 (line in Coconut source)
    assert run(conn, "SELECT count(*) FROM t").rows == [[b"2",],]  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_copying)  #183 (line in Coconut source)


@needs_postgres  #200 (line in Coconut source)
def test_large_objects(conn: PQ.Connection) -> None:  #201 (line in Coconut source)
    run(conn, "BEGIN")  #202 (line in Coconut source)
    oid = unIO(PQ.loCreat(conn))  #203 (line in Coconut source)
    fd = unIO(PQ.loOpen(conn, oid, ReadWriteMode()))  #204 (line in Coconut source)
    assert unIO(PQ.loWrite(conn, fd, b"hello world")) == 11  #205 (line in Coconut source)
    assert unIO(PQ.loSeek(conn, fd, PQ.AbsoluteSeek(), 6)) == 6  #206 (line in Coconut source)
    assert unIO(PQ.loRead(conn, fd, 100)) == b"world" and unIO(PQ.loTell(conn, fd)) == 11  #207 (line in Coconut source)
    unIO(PQ.loTruncate(conn, fd, 3))  #208 (line in Coconut source)
    unIO(PQ.loSeek(conn, fd, PQ.SeekFromEnd(), -2))  #209 (line in Coconut source)
    assert unIO(PQ.loRead(conn, fd, 100)) == b"el"  #210 (line in Coconut source)
    unIO(PQ.loClose(conn, fd))  #211 (line in Coconut source)
    unIO(PQ.loUnlink(conn, oid))  #212 (line in Coconut source)
    assert (  #213 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(PQ.loOpen(conn, oid, ReadMode()))), PQ.LibPQError))  #214 (line in Coconut source)
    assert unIO(PQ.transactionStatus(conn)) == PQ.TransInError()  #216 (line in Coconut source)
    run(conn, "ROLLBACK")  #217 (line in Coconut source)
    assert unIO(PQ.transactionStatus(conn)) == PQ.TransIdle()  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large_objects)  #200 (line in Coconut source)


@needs_postgres  #221 (line in Coconut source)
def test_notifications(server: T.Any, conn: PQ.Connection) -> None:  #222 (line in Coconut source)
    run(conn, "LISTEN foo")  #223 (line in Coconut source)
    other = unIO(PQ.connectdb(server.connstr))  #224 (line in Coconut source)
    sending = threading.Timer(0.1, lambda: run(other, "NOTIFY foo, 'bar'"))  #225 (line in Coconut source)
    sending.start()  #226 (line in Coconut source)
    unIO(PQ.waitForInput(conn))  #227 (line in Coconut source)
    unIO(PQ.consumeInput(conn))  #228 (line in Coconut source)
    sending.join()  #229 (line in Coconut source)
    assert unIO(PQ.notifies(conn)) == Just(  #230 (line in Coconut source)
        PQ.Notify(b"foo", unIO(PQ.backendPID(other)), b"bar"))  #231 (line in Coconut source)
    assert unIO(PQ.notifies(conn)) == nothing  #233 (line in Coconut source)
    unIO(PQ.finish(other))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_notifications)  #221 (line in Coconut source)


@needs_postgres  #237 (line in Coconut source)
def test_logins(server: T.Any) -> None:  #238 (line in Coconut source)
    def user(name: str, password: str, settings: str="") -> bytes:  #239 (line in Coconut source)
        opened = unIO(PQ.connectdb(  #240 (line in Coconut source)
            f"host=127.0.0.1 port={server.port} dbname=postgres user={name} password='{password}' {settings}"))  #241 (line in Coconut source)
        found = run(  #243 (line in Coconut source)
            opened, "SELECT user, ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()"  #244 (line in Coconut source)
            ).rows[0]  #245 (line in Coconut source)
        unIO(PQ.finish(opened))  #246 (line in Coconut source)
        return b" ".join(((b"" if x is None else x) for x in found))  #247 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(user, None, lambda: {"str": lambda: str, "bytes": lambda: bytes})  #239 (line in Coconut source)


    assert user("scram", "pencil") == b"scram t"  # (sslmode is prefer)  #249 (line in Coconut source)
    assert user("scram", "pencil", "sslmode=disable") == b"scram f"  #250 (line in Coconut source)
    assert user("md5", "crayon", "sslmode=disable") == b"md5 f"  #251 (line in Coconut source)
    assert user("plain", "chalk", "sslmode=require") == b"plain t"  #252 (line in Coconut source)
    # a password that isn't ASCII is normalized
    assert user("secure", "ix marker") == b"secure t"  #254 (line in Coconut source)
    wrong = [  #255 (line in Coconut source)
        raised(lambda: user("scram", "pen")),  #256 (line in Coconut source)
        raised(lambda: user("md5", "")),  #257 (line in Coconut source)
        raised(lambda: user("nobody", "")),  #258 (line in Coconut source)
        raised(lambda: user("secure", "ix marker", "sslmode=disable"))]  #259 (line in Coconut source)
    assert all(((isinstance)(err, PQ.LibPQError) for err in wrong))  #261 (line in Coconut source)
    assert (  #262 (line in Coconut source)
        "password authentication failed" in str(wrong[0])  #263 (line in Coconut source)
        and "asks for a password" in str(wrong[1]))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logins)  #237 (line in Coconut source)


@needs_postgres  #268 (line in Coconut source)
def test_certificates(server: T.Any) -> None:  #269 (line in Coconut source)
    def connects(  #270 (line in Coconut source)
        host: str,  #271 (line in Coconut source)
        mode: str  #272 (line in Coconut source)
        ) -> bool:  #273 (line in Coconut source)
        return raised(lambda: unIO(PQ.finish(unIO(PQ.connectdb(  #273 (line in Coconut source)
            f"host={host} hostaddr=127.0.0.1 port={server.port} user=postgres sslmode={mode} "  #274 (line in Coconut source)
            + f"sslrootcert={server.folder}/root.crt"  #275 (line in Coconut source)
            ))))) is None  #276 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects, None, lambda: {"str": lambda: str,  #270 (line in Coconut source)
        "bool": lambda: bool})  #273 (line in Coconut source)


    assert connects("localhost", "verify-full") and connects("elsewhere", "verify-ca")  #278 (line in Coconut source)
    assert not connects("elsewhere", "verify-full")  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_certificates)  #268 (line in Coconut source)


@needs_postgres  #282 (line in Coconut source)
def test_no_server(server: T.Any) -> None:  #283 (line in Coconut source)
    closed = raised(lambda: unIO(PQ.connectdb("host=/nowhere port=1")))  #284 (line in Coconut source)
    assert (isinstance)(closed, PQ.LibPQError)  #285 (line in Coconut source)
    # the first of several that answers is the one
    opened = unIO(  #287 (line in Coconut source)
        PQ.connectdb(f"host=/nowhere,{server.folder} port={server.port} user=postgres"))  #288 (line in Coconut source)
    assert unIO(PQ.host(opened)) == Just(server.folder.encode())  #290 (line in Coconut source)
    unIO(PQ.finish(opened))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_server)  #282 (line in Coconut source)


@needs_postgres  #294 (line in Coconut source)
def test_escaping(conn: PQ.Connection) -> None:  #295 (line in Coconut source)
    awkward = "it's \\ \"so\" é\n"  #296 (line in Coconut source)
    [[same]] = run(  #297 (line in Coconut source)
        conn, "SELECT '" + PQ.escapeStringConn(conn, awkward.encode()).decode() + "'"  #298 (line in Coconut source)
        ).rows  #299 (line in Coconut source)
    assert same == awkward.encode()  #300 (line in Coconut source)
    data_ = bytes(range(256))  #301 (line in Coconut source)
    [[shown]] = run(  #302 (line in Coconut source)
        conn, "SELECT '" + PQ.escapeByteaConn(conn, data_).decode() + "'::bytea"  #303 (line in Coconut source)
        ).rows  #304 (line in Coconut source)
    assert PQ.unescapeBytea((b"" if shown is None else shown)) == Just(data_)  #305 (line in Coconut source)
    run(conn, "SET bytea_output = 'escape'")  #306 (line in Coconut source)
    [[old]] = run(  #307 (line in Coconut source)
        conn, "SELECT '" + PQ.escapeByteaConn(conn, data_).decode() + "'::bytea"  #308 (line in Coconut source)
        ).rows  #309 (line in Coconut source)
    assert PQ.unescapeBytea((b"" if old is None else old)) == Just(data_)  #310 (line in Coconut source)
    assert PQ.escapeIdentifier(conn, b'a"b') == b'"a""b"'  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_escaping)  #294 (line in Coconut source)


@needs_postgres  #314 (line in Coconut source)
def test_notices(conn: PQ.Connection) -> None:  #315 (line in Coconut source)
    run(conn, "DO $$ BEGIN RAISE NOTICE 'hi'; END $$")  #316 (line in Coconut source)
    assert (  #317 (line in Coconut source)
        b"hi" in fromJust(unIO(PQ.getNotice(conn)))  #318 (line in Coconut source)
        and unIO(PQ.getNotice(conn)) == nothing)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_notices)  #314 (line in Coconut source)


@needs_postgres  #323 (line in Coconut source)
def test_lost(conn: PQ.Connection) -> None:  #324 (line in Coconut source)
    lost = raised(lambda: run(conn, "SELECT pg_terminate_backend(pg_backend_pid())"))  #325 (line in Coconut source)
    assert lost is None or (isinstance)(lost, PQ.LibPQError)  #326 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(conn, "SELECT 1")), PQ.LibPQError)  #327 (line in Coconut source)
    assert unIO(PQ.status(conn)) == PQ.ConnectionBad()  #328 (line in Coconut source)
    unIO(PQ.reset(conn))  #329 (line in Coconut source)
    assert run(conn, "SELECT 1").rows == [[b"1",],]  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lost)  #323 (line in Coconut source)
