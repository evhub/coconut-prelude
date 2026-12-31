#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ebbfd7f

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../prelude-source/tests/test_redis.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Database.Redis, mostly hedis' own, on a Redis server that's started for
them (without one, only the tests that don't need any are run).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from contextlib import suppress  #6 (line in Coconut source)
import queue  #7 (line in Coconut source)
import shutil  #8 (line in Coconut source)
import socket  #9 (line in Coconut source)
import subprocess  #10 (line in Coconut source)
import threading  #11 (line in Coconut source)
import time  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

import pytest  #15 (line in Coconut source)

from prelude import Just  #17 (line in Coconut source)
from prelude import Left  #17 (line in Coconut source)
from prelude import Right  #17 (line in Coconut source)
from prelude import do  #17 (line in Coconut source)
from prelude import either  #17 (line in Coconut source)
from prelude import fmap  #17 (line in Coconut source)
from prelude import liftA2  #17 (line in Coconut source)
from prelude import mapM  #17 (line in Coconut source)
from prelude import mappend  #17 (line in Coconut source)
from prelude import mempty  #17 (line in Coconut source)
from prelude import nothing  #17 (line in Coconut source)
from prelude import pure  #17 (line in Coconut source)
from prelude import seqM  #17 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #32 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #33 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Monad import replicateM  #35 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #36 (line in Coconut source)
from prelude.Database.Redis.Cluster import CrossSlotException  #37 (line in Coconut source)
from prelude.Database.Redis.Cluster import UnsupportedClusterCommandException  #37 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import CommandInfo  #40 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import LastKeyPosition  #40 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import MinimumRequired  #40 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import Required  #40 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import UnlimitedKeys  #40 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import keysForRequest  #40 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import newInfoMap  #40 (line in Coconut source)
from prelude.Database.Redis.Commands.Connection import ping  #49 (line in Coconut source)
from prelude.Database.Redis.Core import runRedisInternal  #50 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #51 (line in Coconut source)
from prelude.base.io import IO  #52 (line in Coconut source)
from prelude.base.io import unIO  #52 (line in Coconut source)
from prelude.System.Timeout import timeout  #53 (line in Coconut source)
from prelude.tests.helpers import raised  #54 (line in Coconut source)
from prelude.Network.Wai.RateLimit import BackendError  #55 (line in Coconut source)
from prelude.Network.Wai.RateLimit.Redis import redisBackend  #56 (line in Coconut source)
import prelude.Database.Redis as Redis  #57 (line in Coconut source)
import prelude.Database.Redis.Sentinel as Sentinel  #58 (line in Coconut source)

SERVER = shutil.which("redis-server")  #60 (line in Coconut source)

needs_server = pytest.mark.skipif(SERVER is None, reason="there's no redis-server")  #62 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    Pairs = _coconut.TypeAliasType("Pairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    Pairs = _coconut_type_alias('Pairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #64 (line in Coconut source)



def free_port() -> int:  #67 (line in Coconut source)
    with socket.socket() as sock:  #68 (line in Coconut source)
        sock.bind(("127.0.0.1", 0))  #69 (line in Coconut source)
        return sock.getsockname()[1]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(free_port)  #67 (line in Coconut source)


def answers(port: int) -> bool:  #73 (line in Coconut source)
    with suppress(OSError):  #74 (line in Coconut source)
        socket.create_connection(("127.0.0.1", port), 1).close()  #75 (line in Coconut source)
        return True  #76 (line in Coconut source)
    return False  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answers)  #73 (line in Coconut source)


class Server():  #80 (line in Coconut source)
    """A redis-server on a free port, while a with block runs."""  #81 (line in Coconut source)

    def __init__(self, folder: T.Any, *args: str, config: _coconut.typing.Optional[str]=None) -> None:  #83 (line in Coconut source)
        self.port = free_port()  # NOQA (which server this is)  #84 (line in Coconut source)
        self.info = Redis.defaultConnectInfo._replace(connectAddr=Redis.ConnectAddrHostPort("127.0.0.1", self.port))  # NOQA (which server this is)  #85 (line in Coconut source)
        self.process = subprocess.Popen([SERVER or "", *([config,] if config else []), "--port", str(self.port), "--dir", str(folder), *([] if config else ["--save", "", "--enable-debug-command", "yes"]), *args], stdout=subprocess.DEVNULL)  # NOQA (which server this is)  #88 (line in Coconut source)


    def __enter__(self) -> T.Any:  #96 (line in Coconut source)
        deadline = time.monotonic() + 20  #97 (line in Coconut source)
        while not answers(self.port) and time.monotonic() < deadline:  #98 (line in Coconut source)
            time.sleep(0.02)  #99 (line in Coconut source)
        return self  #100 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #102 (line in Coconut source)
        self.process.terminate()  #103 (line in Coconut source)
        self.process.wait()  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #104 (line in Coconut source)

@pytest.fixture(scope="module")  #107 (line in Coconut source)
def server(tmp_path_factory: T.Any) -> _coconut.typing.Iterable[T.Any]:  #108 (line in Coconut source)
    if SERVER is None:  #109 (line in Coconut source)
        pytest.skip("there's no redis-server")  #110 (line in Coconut source)
    with Server(tmp_path_factory.mktemp("redis")) as running:  #111 (line in Coconut source)
        yield running  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(server)  #107 (line in Coconut source)


@pytest.fixture  #115 (line in Coconut source)
def conn(server: T.Any) -> _coconut.typing.Iterable[T.Any]:  #116 (line in Coconut source)
    opened = unIO(Redis.checkedConnect(server.info))  #117 (line in Coconut source)
    unIO(Redis.runRedis(opened, Redis.flushall))  #118 (line in Coconut source)
    yield opened  #119 (line in Coconut source)
    unIO(Redis.disconnect(opened))  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(conn)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def run(  #123 (line in Coconut source)
    conn: Redis.Connection,  #124 (line in Coconut source)
    redis: T.Any  #125 (line in Coconut source)
    ) -> T.Any:  #126 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Redis.runRedis(conn, redis))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #123 (line in Coconut source)


def okay(_: T.Any) -> bool:  #129 (line in Coconut source)
    return True  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(okay)  #129 (line in Coconut source)


def checked(conn: Redis.Connection, pairs: Pairs) -> None:  #132 (line in Coconut source)
    """Run commands one after the other, and compare what they say with what's expected."""  #133 (line in Coconut source)
    results = run(conn, mapM((_coconut.operator.itemgetter((0))), pairs))  #134 (line in Coconut source)
    assert [  #135 (line in Coconut source)
        "?" if callable(expected) and result and expected(result.x) else result  #136 (line in Coconut source)
        for result, (_, expected) in zip(results, pairs)  #137 (line in Coconut source)
        ] == ["?" if callable(expected) else Right(expected) for _, expected in pairs]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked)  #132 (line in Coconut source)


@needs_server  #141 (line in Coconut source)
@_coconut_tco  #142 (line in Coconut source)
def test_copy(conn: Redis.Connection) -> None:  #142 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #142 (line in Coconut source)
        (Redis.set("dolly", "sheep"), Redis.Ok()),  #143 (line in Coconut source)
        (Redis.copy("dolly", "clone"), True),  #144 (line in Coconut source)
        (Redis.get("clone"), Just(b"sheep")),  #145 (line in Coconut source)
        (Redis.copy("dolly", "clone"), False), (  #146 (line in Coconut source)
            Redis.copyOpts(  #148 (line in Coconut source)
                "dolly", "clone", Redis.defaultCopyOpts._replace(copyReplace=True)),  #149 (line in Coconut source)
            True)])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_copy)  #141 (line in Coconut source)


@needs_server  #156 (line in Coconut source)
@_coconut_tco  #157 (line in Coconut source)
def test_keys_noncluster(conn: Redis.Connection) -> None:  #157 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #157 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #158 (line in Coconut source)
        (Redis.keys("*"), [b"key",]),  #159 (line in Coconut source)
        (Redis.randomkey, Just(b"key")),  #160 (line in Coconut source)
        (Redis.move("key", 13), True),  #161 (line in Coconut source)
        (Redis.select(13), Redis.Ok()),  #162 (line in Coconut source)
        (Redis.get("key"), Just(b"value")),  #163 (line in Coconut source)
        (Redis.select(0), Redis.Ok())])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys_noncluster)  #156 (line in Coconut source)


@needs_server  #168 (line in Coconut source)
@_coconut_tco  #169 (line in Coconut source)
def test_object(conn: Redis.Connection) -> None:  #169 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #169 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #170 (line in Coconut source)
        (Redis.objectRefcount("key"), 1),  #171 (line in Coconut source)
        (Redis.objectEncoding("key"), okay),  #172 (line in Coconut source)
        (Redis.objectIdletime("key"), 0)])  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_object)  #168 (line in Coconut source)


@needs_server  #177 (line in Coconut source)
@_coconut_tco  #178 (line in Coconut source)
def test_strings(conn: Redis.Connection) -> None:  #178 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #178 (line in Coconut source)
        (Redis.setnx("key", "value"), True),  #179 (line in Coconut source)
        (Redis.getset("key", "hello"), Just(b"value")),  #180 (line in Coconut source)
        (Redis.append("key", "world"), 10),  #181 (line in Coconut source)
        (Redis.strlen("key"), 10),  #182 (line in Coconut source)
        (Redis.setrange("key", 0, "hello"), 10),  #183 (line in Coconut source)
        (Redis.getrange("key", 0, 4), b"hello"),  #184 (line in Coconut source)
        (Redis.substr("key", 0, 4), b"hello"),  #185 (line in Coconut source)
        (Redis.mset([("{same}k1", "v1"), ("{same}k2", "v2")]), Redis.Ok()),  #186 (line in Coconut source)
        (Redis.msetnx([("{same}k1", "v1"), ("{same}k2", "v2")]), False),  #187 (line in Coconut source)
        (Redis.mget(["key",]), [Just(b"helloworld"),]),  #188 (line in Coconut source)
        (Redis.setex("key", 1, "42"), Redis.Ok()),  #189 (line in Coconut source)
        (Redis.psetex("key", 1000, "42"), Redis.Ok()),  #190 (line in Coconut source)
        (Redis.decr("key"), 41),  #191 (line in Coconut source)
        (Redis.decrby("key", 1), 40),  #192 (line in Coconut source)
        (Redis.incr("key"), 41),  #193 (line in Coconut source)
        (Redis.incrby("key", 1), 42),  #194 (line in Coconut source)
        (Redis.incrbyfloat("key", 1), 43),  #195 (line in Coconut source)
        (Redis.del_(["key",]), 1),  #196 (line in Coconut source)
        (Redis.setbit("key", 42, "1"), 0),  #197 (line in Coconut source)
        (Redis.getbit("key", 42), 1),  #198 (line in Coconut source)
        (Redis.bitcount("key"), 1),  #199 (line in Coconut source)
        (Redis.bitcountRange("key", 0, -1), 1)])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #177 (line in Coconut source)


@needs_server  #204 (line in Coconut source)
@_coconut_tco  #205 (line in Coconut source)
def test_bitops(conn: Redis.Connection) -> None:  #205 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #205 (line in Coconut source)
        (Redis.set("{same}k1", "a"), Redis.Ok()),  #206 (line in Coconut source)
        (Redis.set("{same}k2", "b"), Redis.Ok()),  #207 (line in Coconut source)
        (Redis.bitopAnd("{same}k3", ["{same}k1", "{same}k2"]), 1),  #208 (line in Coconut source)
        (Redis.bitopOr("{same}k3", ["{same}k1", "{same}k2"]), 1),  #209 (line in Coconut source)
        (Redis.bitopXor("{same}k3", ["{same}k1", "{same}k2"]), 1),  #210 (line in Coconut source)
        (Redis.bitopNot("{same}k3", "{same}k1"), 1)])  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bitops)  #204 (line in Coconut source)


@needs_server  #215 (line in Coconut source)
@_coconut_tco  #216 (line in Coconut source)
def test_lists(conn: Redis.Connection) -> None:  #216 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #216 (line in Coconut source)
        (Redis.lpushx("notAKey", ["-",]), 0),  #217 (line in Coconut source)
        (Redis.rpushx("notAKey", ["-",]), 0),  #218 (line in Coconut source)
        (Redis.lpush("key", ["value",]), 1),  #219 (line in Coconut source)
        (Redis.lpop("key"), Just(b"value")),  #220 (line in Coconut source)
        (Redis.rpush("key", ["value",]), 1),  #221 (line in Coconut source)
        (Redis.rpop("key"), Just(b"value")),  #222 (line in Coconut source)
        (Redis.rpush("key", ["v2",]), 1),  #223 (line in Coconut source)
        (Redis.linsertBefore("key", "v2", "v1"), 2),  #224 (line in Coconut source)
        (Redis.linsertAfter("key", "v2", "v3"), 3),  #225 (line in Coconut source)
        (Redis.lindex("key", 0), Just(b"v1")),  #226 (line in Coconut source)
        (Redis.lrange("key", 0, -1), [b"v1", b"v2", b"v3"]),  #227 (line in Coconut source)
        (Redis.lset("key", 1, "v2"), Redis.Ok()),  #228 (line in Coconut source)
        (Redis.lrem("key", 0, "v2"), 1),  #229 (line in Coconut source)
        (Redis.llen("key"), 2),  #230 (line in Coconut source)
        (Redis.ltrim("key", 0, 1), Redis.Ok()),  #231 (line in Coconut source)
        (Redis.del_(["key",]), okay),  #232 (line in Coconut source)
        (Redis.lpush("key", ["value3", "value2", "value1"]), 3),  #233 (line in Coconut source)
        (Redis.lpopCount("key", 2), [b"value1", b"value2"]),  #234 (line in Coconut source)
        (Redis.lpush("key", ["value2", "value1"]), 3),  #235 (line in Coconut source)
        (Redis.rpopCount("key", 2), [b"value3", b"value2"]),  #236 (line in Coconut source)
        (Redis.del_(["key",]), okay),  #237 (line in Coconut source)
        (Redis.lpush("key", ["value3", "value2", "value1"]), 3),  #238 (line in Coconut source)
        (Redis.lpopCount("key", 4), [b"value1", b"value2", b"value3"]),  #239 (line in Coconut source)
        (Redis.del_(["key",]), okay)])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #215 (line in Coconut source)


@needs_server  #244 (line in Coconut source)
@_coconut_tco  #245 (line in Coconut source)
def test_list_commands(conn: Redis.Connection) -> None:  #245 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #245 (line in Coconut source)
        (Redis.rpush("mylist", ["a", "b", "c", "d", "1", "2", "3", "4", "3", "3", "3"]), 11),  #246 (line in Coconut source)
        (Redis.lpos("mylist", "3"), Just(6)),  #247 (line in Coconut source)
        (Redis.lposCount("mylist", "3", 0), [6, 8, 9, 10]), (  #248 (line in Coconut source)
            Redis.lposOpts("mylist", "3", Redis.defaultLPosOpts._replace(lposRank=Just(2))),  #250 (line in Coconut source)
            Just(8)),  #251 (line in Coconut source)
        (Redis.rpush("{same}src", ["one", "two", "three"]), 3), (  #253 (line in Coconut source)
            Redis.lmove("{same}src", "{same}dst", Redis.ListLeft(), Redis.ListRight()),  #255 (line in Coconut source)
            Just(b"one")),  #256 (line in Coconut source)
        (Redis.lrange("{same}src", 0, -1), [b"two", b"three"]),  #258 (line in Coconut source)
        (Redis.lrange("{same}dst", 0, -1), [b"one",]),  #259 (line in Coconut source)
        (Redis.rpush("{same}src2", ["one", "two", "three"]), 3), (  #260 (line in Coconut source)
            Redis.blmove("{same}src2", "{same}dst2", Redis.ListRight(), Redis.ListLeft(), 1),  #262 (line in Coconut source)
            Just(b"three")),  #263 (line in Coconut source)
        (Redis.lrange("{same}src2", 0, -1), [b"one", b"two"]),  #265 (line in Coconut source)
        (Redis.lrange("{same}dst2", 0, -1), [b"three",])])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_commands)  #244 (line in Coconut source)


@needs_server  #270 (line in Coconut source)
@_coconut_tco  #271 (line in Coconut source)
def test_bpop(conn: Redis.Connection) -> None:  #271 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #271 (line in Coconut source)
        (Redis.lpush("{same}key", ["v3", "v2", "v1"]), 3),  #272 (line in Coconut source)
        (Redis.blpop(["{same}key",], 1), Just((b"{same}key", b"v1"))),  #273 (line in Coconut source)
        (Redis.brpop(["{same}key",], 1), Just((b"{same}key", b"v3"))),  #274 (line in Coconut source)
        (Redis.rpush("{same}k1", ["v1", "v2"]), 2),  #275 (line in Coconut source)
        (Redis.brpoplpush("{same}k1", "{same}k2", 1), Just(b"v2")),  #276 (line in Coconut source)
        (Redis.rpoplpush("{same}k1", "{same}k2"), Just(b"v1"))])  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bpop)  #270 (line in Coconut source)


@needs_server  #281 (line in Coconut source)
@_coconut_tco  #282 (line in Coconut source)
def test_smismember(conn: Redis.Connection) -> None:  #282 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #282 (line in Coconut source)
        (Redis.sadd("myset", ["one",]), 1),  #283 (line in Coconut source)
        (Redis.smismember("myset", ["one", "notamember"]), [True, False])])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smismember)  #281 (line in Coconut source)


@needs_server  #288 (line in Coconut source)
@_coconut_tco  #289 (line in Coconut source)
def test_set_algebra(conn: Redis.Connection) -> None:  #289 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #289 (line in Coconut source)
        (Redis.sadd("{same}s1", ["member",]), 1),  #290 (line in Coconut source)
        (Redis.sdiff(["{same}s1", "{same}s2"]), [b"member",]),  #291 (line in Coconut source)
        (Redis.sunion(["{same}s1", "{same}s2"]), [b"member",]),  #292 (line in Coconut source)
        (Redis.sinter(["{same}s1", "{same}s2"]), []),  #293 (line in Coconut source)
        (Redis.sdiffstore("{same}s3", ["{same}s1", "{same}s2"]), 1),  #294 (line in Coconut source)
        (Redis.sunionstore("{same}s3", ["{same}s1", "{same}s2"]), 1),  #295 (line in Coconut source)
        (Redis.sinterstore("{same}s3", ["{same}s1", "{same}s2"]), 0)])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_algebra)  #288 (line in Coconut source)


@needs_server  #300 (line in Coconut source)
@_coconut_tco  #301 (line in Coconut source)
def test_zsets(conn: Redis.Connection) -> None:  #301 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #301 (line in Coconut source)
        (Redis.zadd("key", [(1, "v1"), (2, "v2"), (40, "v3")]), 3),  #302 (line in Coconut source)
        (Redis.zcard("key"), 3),  #303 (line in Coconut source)
        (Redis.zscore("key", "v3"), Just(40)),  #304 (line in Coconut source)
        (Redis.zincrby("key", 2, "v3"), 42),  #305 (line in Coconut source)
        (Redis.zrank("key", "v1"), Just(0)),  #306 (line in Coconut source)
        (Redis.zrevrank("key", "v1"), Just(2)),  #307 (line in Coconut source)
        (Redis.zcount("key", 10, 100), 1),  #308 (line in Coconut source)
        (Redis.zrange("key", 0, 1), [b"v1", b"v2"]),  #309 (line in Coconut source)
        (Redis.zrevrange("key", 0, 1), [b"v3", b"v2"]),  #310 (line in Coconut source)
        (Redis.zrangeWithscores("key", 0, 1), [(b"v1", 1), (b"v2", 2)]),  #311 (line in Coconut source)
        (Redis.zrevrangeWithscores("key", 0, 1), [(b"v3", 42), (b"v2", 2)]),  #312 (line in Coconut source)
        (Redis.zrangebyscore("key", 0.5, 1.5), [b"v1",]),  #313 (line in Coconut source)
        (Redis.zrangebyscoreWithscores("key", 0.5, 1.5), [(b"v1", 1),]), (  #314 (line in Coconut source)
            Redis.zrangebyscoreWithscores("key", -Redis.inf, Redis.inf),  #316 (line in Coconut source)
            [(b"v1", 1.0), (b"v2", 2.0), (b"v3", 42.0)]),  #317 (line in Coconut source)
        (Redis.zrangebyscoreLimit("key", 0.5, 2.5, 0, 1), [b"v1",]),  #319 (line in Coconut source)
        (Redis.zrangebyscoreWithscoresLimit("key", 0.5, 2.5, 0, 1), [(b"v1", 1),]),  #320 (line in Coconut source)
        (Redis.zrevrangebyscore("key", 1.5, 0.5), [b"v1",]),  #321 (line in Coconut source)
        (Redis.zrevrangebyscoreWithscores("key", 1.5, 0.5), [(b"v1", 1),]),  #322 (line in Coconut source)
        (Redis.zrevrangebyscoreLimit("key", 2.5, 0.5, 0, 1), [b"v2",]),  #323 (line in Coconut source)
        (Redis.zrevrangebyscoreWithscoresLimit("key", 2.5, 0.5, 0, 1), [(b"v2", 2),]),  #324 (line in Coconut source)
        (Redis.zrem("key", ["v2",]), 1),  #325 (line in Coconut source)
        (Redis.zremrangebyscore("key", 10, 100), 1),  #326 (line in Coconut source)
        (Redis.zremrangebyrank("key", 0, 0), 1)])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zsets)  #300 (line in Coconut source)


@needs_server  #331 (line in Coconut source)
@_coconut_tco  #332 (line in Coconut source)
def test_zstore(conn: Redis.Connection) -> None:  #332 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #332 (line in Coconut source)
        (Redis.zadd("{same}k1", [(1, "v1"), (2, "v2")]), okay),  #333 (line in Coconut source)
        (Redis.zadd("{same}k2", [(2, "v2"), (3, "v3")]), okay),  #334 (line in Coconut source)
        (Redis.zinterstore("{same}newkey", ["{same}k1", "{same}k2"], Redis.Sum()), 1), (  #335 (line in Coconut source)
            Redis.zinterstoreWeights(  #337 (line in Coconut source)
                "{same}newkey", [("{same}k1", 1), ("{same}k2", 2)], Redis.Max()),  #338 (line in Coconut source)
            1),  #340 (line in Coconut source)
        (Redis.zunionstore("{same}newkey", ["{same}k1", "{same}k2"], Redis.Sum()), 3), (  #342 (line in Coconut source)
            Redis.zunionstoreWeights(  #344 (line in Coconut source)
                "{same}newkey", [("{same}k1", 1), ("{same}k2", 2)], Redis.Min()),  #345 (line in Coconut source)
            3)])  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zstore)  #331 (line in Coconut source)


@needs_server  #352 (line in Coconut source)
@_coconut_tco  #353 (line in Coconut source)
def test_zadd(conn: Redis.Connection) -> None:  #353 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #353 (line in Coconut source)
        (Redis.zadd("set", [(42, "2"),]), 1), (  #354 (line in Coconut source)
            Redis.zaddOpts(  #356 (line in Coconut source)
                "set",  #357 (line in Coconut source)
                [(44, "6"),],  #358 (line in Coconut source)
                Redis.defaultZaddOpts._replace(zaddSizeCondition=Just(Redis.CGT()))), 1), (  #359 (line in Coconut source)
            Redis.zaddOpts(  #364 (line in Coconut source)
                "set",  #365 (line in Coconut source)
                [(46, "7"),],  #366 (line in Coconut source)
                Redis.defaultZaddOpts._replace(zaddSizeCondition=Just(Redis.CLT()))), 1)])  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zadd)  #352 (line in Coconut source)


@needs_server  #374 (line in Coconut source)
@_coconut_tco  #375 (line in Coconut source)
def test_expire_time(conn: Redis.Connection) -> None:  #375 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #375 (line in Coconut source)
        (Redis.set("mykey", "Hello"), Redis.Ok()),  #376 (line in Coconut source)
        (Redis.expireat("mykey", 33177117420), True),  #377 (line in Coconut source)
        (Redis.expiretime("mykey"), 33177117420),  #378 (line in Coconut source)
        (Redis.pexpireat("mykey", 33177117420000), True),  #379 (line in Coconut source)
        (Redis.pexpiretime("mykey"), 33177117420000)])  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expire_time)  #374 (line in Coconut source)


@needs_server  #384 (line in Coconut source)
@_coconut_tco  #385 (line in Coconut source)
def test_sintercard(conn: Redis.Connection) -> None:  #385 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #385 (line in Coconut source)
        (Redis.sadd("{same}bikes:racing:france", ["bike:1", "bike:2", "bike:3"]), 3),  #386 (line in Coconut source)
        (Redis.sadd("{same}bikes:racing:usa", ["bike:1", "bike:4"]), 2),  #387 (line in Coconut source)
        (Redis.sadd("{same}bikes:racing:japan", ["bike:1", "bike:3"]), 2), (  #388 (line in Coconut source)
            Redis.sintercard([  #390 (line in Coconut source)
                    "{same}bikes:racing:france",  #392 (line in Coconut source)
                    "{same}bikes:racing:usa",  #393 (line in Coconut source)
                    "{same}bikes:racing:japan"]), 1), (  #394 (line in Coconut source)
            Redis.sintercardOpts([  #400 (line in Coconut source)
                    "{same}bikes:racing:france",  #402 (line in Coconut source)
                    "{same}bikes:racing:usa",  #403 (line in Coconut source)
                    "{same}bikes:racing:japan"],  #404 (line in Coconut source)
                Redis.defaultSintercardOpts._replace(sintercardLimit=Just(1))), 1)])  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sintercard)  #384 (line in Coconut source)


@needs_server  #413 (line in Coconut source)
@_coconut_tco  #414 (line in Coconut source)
def test_lmpop(conn: Redis.Connection) -> None:  #414 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #414 (line in Coconut source)
        (Redis.lmpop(["non1", "non2"], Redis.ListLeft()), nothing),  #415 (line in Coconut source)
        (Redis.lpush("mylist", ["one", "two", "three", "four", "five"]), 5),  #416 (line in Coconut source)
        (Redis.lmpop(["mylist",], Redis.ListLeft()), Just((b"mylist", [b"five",]))),  #417 (line in Coconut source)
        (Redis.lrange("mylist", 0, -1), [b"four", b"three", b"two", b"one"]),  #418 (line in Coconut source)
        (Redis.lpush("mylist2", ["a", "b", "c", "d", "e"]), 5),  #419 (line in Coconut source)
        (Redis.lpush("mylist3", ["one", "two", "three", "four", "five"]), 5), (  #420 (line in Coconut source)
            Redis.lmpopCount(["mylist", "mylist2"], Redis.ListRight(), 3),  #422 (line in Coconut source)
            Just((b"mylist", [b"one", b"two", b"three"]))), (  #423 (line in Coconut source)
            Redis.blmpopCount(1, ["mylist3", "mylist2"], Redis.ListRight(), 5),  #426 (line in Coconut source)
            Just((b"mylist3", [b"one", b"two", b"three", b"four", b"five"]))), (  #427 (line in Coconut source)
            Redis.blmpopCount(1, ["mylist3", "mylist2"], Redis.ListRight(), 10),  #430 (line in Coconut source)
            Just((b"mylist2", [b"a", b"b", b"c", b"d", b"e"])))])  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lmpop)  #413 (line in Coconut source)


@needs_server  #436 (line in Coconut source)
@_coconut_tco  #437 (line in Coconut source)
def test_zmpop(conn: Redis.Connection) -> None:  #437 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #437 (line in Coconut source)
        (Redis.zadd("{same}zset1", [(1, "one"), (2, "two"), (3, "three")]), 3),  #438 (line in Coconut source)
        (Redis.zadd("{same}zset2", [(10, "ten"),]), 1), (  #439 (line in Coconut source)
            Redis.zmpop(["{same}zset1", "{same}zset2"], Redis.ZPopMax()),  #441 (line in Coconut source)
            Just(  #442 (line in Coconut source)
                Redis.ZPopResponse(  #443 (line in Coconut source)
                    zPopResponseKey=Just(b"{same}zset1"), zPopResponseValues=[(b"three", 3),]))), (  #444 (line in Coconut source)
            Redis.zmpopCount(["{same}zset1", "{same}zset2"], Redis.ZPopMin(), 2),  #449 (line in Coconut source)
            Just(  #450 (line in Coconut source)
                Redis.ZPopResponse(  #451 (line in Coconut source)
                    zPopResponseKey=Just(b"{same}zset1"),  #452 (line in Coconut source)
                    zPopResponseValues=[(b"one", 1), (b"two", 2)]))), (  #453 (line in Coconut source)
            Redis.bzmpopCount(1, ["{same}zset1", "{same}zset2"], Redis.ZPopMax(), 2),  #458 (line in Coconut source)
            Just(  #459 (line in Coconut source)
                Redis.ZPopResponse(  #460 (line in Coconut source)
                    zPopResponseKey=Just(b"{same}zset2"), zPopResponseValues=[(b"ten", 10),])))])  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zmpop)  #436 (line in Coconut source)


@needs_server  #468 (line in Coconut source)
@_coconut_tco  #469 (line in Coconut source)
def test_select(conn: Redis.Connection) -> None:  #469 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #469 (line in Coconut source)
        (Redis.select(13), Redis.Ok()),  #470 (line in Coconut source)
        (Redis.select(0), Redis.Ok())])  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select)  #468 (line in Coconut source)


@needs_server  #475 (line in Coconut source)
@_coconut_tco  #476 (line in Coconut source)
def test_client_name(conn: Redis.Connection) -> None:  #476 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #476 (line in Coconut source)
        (Redis.clientGetname, nothing),  #477 (line in Coconut source)
        (Redis.clientSetname("FooBar"), Redis.Ok()),  #478 (line in Coconut source)
        (Redis.clientGetname, Just(b"FooBar"))])  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_name)  #475 (line in Coconut source)


@needs_server  #483 (line in Coconut source)
@_coconut_tco  #484 (line in Coconut source)
def test_config(conn: Redis.Connection) -> None:  #484 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #484 (line in Coconut source)
        (Redis.configGet(["requirepass",]), [(b"requirepass", b""),]),  #485 (line in Coconut source)
        (Redis.configSet("requirepass", "pass"), Redis.Ok()),  #486 (line in Coconut source)
        (Redis.auth("pass"), Redis.Ok()),  #487 (line in Coconut source)
        (Redis.configSet("requirepass", ""), Redis.Ok())])  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_config)  #483 (line in Coconut source)


@needs_server  #492 (line in Coconut source)
@_coconut_tco  #493 (line in Coconut source)
def test_flushall(conn: Redis.Connection) -> None:  #493 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #493 (line in Coconut source)
        (Redis.flushall, Redis.Ok()),  #494 (line in Coconut source)
        (Redis.flushdb, Redis.Ok())])  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flushall)  #492 (line in Coconut source)


@needs_server  #499 (line in Coconut source)
@_coconut_tco  #500 (line in Coconut source)
def test_info(conn: Redis.Connection) -> None:  #500 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #500 (line in Coconut source)
        (Redis.info, okay),  #501 (line in Coconut source)
        (Redis.lastsave, okay),  #502 (line in Coconut source)
        (Redis.dbsize, 0),  #503 (line in Coconut source)
        (Redis.configResetstat, Redis.Ok())])  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_info)  #499 (line in Coconut source)


@needs_server  #508 (line in Coconut source)
@_coconut_tco  #509 (line in Coconut source)
def test_slowlog(conn: Redis.Connection) -> None:  #509 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #509 (line in Coconut source)
        (Redis.slowlogReset, Redis.Ok()),  #510 (line in Coconut source)
        (Redis.slowlogGet(5), []),  #511 (line in Coconut source)
        (Redis.slowlogLen, 0)])  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_slowlog)  #508 (line in Coconut source)


@needs_server  #516 (line in Coconut source)
@_coconut_tco  #517 (line in Coconut source)
def test_sscan(conn: Redis.Connection) -> None:  #517 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #517 (line in Coconut source)
        (Redis.sadd("set", ["1",]), 1),  #518 (line in Coconut source)
        (Redis.sscan("set", Redis.cursor0), (Redis.cursor0, [b"1",]))])  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sscan)  #516 (line in Coconut source)


@needs_server  #523 (line in Coconut source)
@_coconut_tco  #524 (line in Coconut source)
def test_hscan(conn: Redis.Connection) -> None:  #524 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #524 (line in Coconut source)
        (Redis.hset("hash", [("k", "v"),]), 1),  #525 (line in Coconut source)
        (Redis.hscan("hash", Redis.cursor0), (Redis.cursor0, [(b"k", b"v"),]))])  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hscan)  #523 (line in Coconut source)


@needs_server  #530 (line in Coconut source)
@_coconut_tco  #531 (line in Coconut source)
def test_zscan(conn: Redis.Connection) -> None:  #531 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #531 (line in Coconut source)
        (Redis.zadd("zset", [(42, "2"),]), 1),  #532 (line in Coconut source)
        (Redis.zscan("zset", Redis.cursor0), (Redis.cursor0, [(b"2", 42),]))])  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zscan)  #530 (line in Coconut source)


@needs_server  #537 (line in Coconut source)
@_coconut_tco  #538 (line in Coconut source)
def test_xcreate_group(conn: Redis.Connection) -> None:  #538 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [(  #538 (line in Coconut source)
            Redis.xgroupCreateOpts(  #540 (line in Coconut source)
                "somestream8",  #541 (line in Coconut source)
                "somegroup",  #542 (line in Coconut source)
                "0",  #543 (line in Coconut source)
                Redis.XGroupCreateOpts(  #544 (line in Coconut source)
                    xGroupCreateMkStream=True, xGroupCreateEntriesRead=Just("1234"))),  #545 (line in Coconut source)
            Redis.Ok()),])  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xcreate_group)  #537 (line in Coconut source)


@needs_server  #553 (line in Coconut source)
def test_force_error_reply(conn: Redis.Connection) -> None:  #554 (line in Coconut source)
    checked(conn, [(Redis.set("key", "value"), Redis.Ok()),])  #555 (line in Coconut source)
    # (it isn't a hash)
    result = run(conn, Redis.hkeys("key"))  #557 (line in Coconut source)
    assert result.x.message.startswith(b"WRONGTYPE")  #558 (line in Coconut source)
    assert not result  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_force_error_reply)  #553 (line in Coconut source)


@needs_server  #562 (line in Coconut source)
def test_pipelining(conn: Redis.Connection) -> None:  #563 (line in Coconut source)
    assert run(conn, replicateM(100, ping)) == [Right(Redis.Pong()),] * 100  #564 (line in Coconut source)
    assert run(conn, liftA2((_coconut_comma_op), Redis.set("a", "1"), Redis.get("a"))) == (  #565 (line in Coconut source)
        Right(Redis.Ok()), Right(Just(b"1")))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipelining)  #562 (line in Coconut source)


@needs_server  #570 (line in Coconut source)
def test_constant_space_pipelining(conn: Redis.Connection) -> None:  #571 (line in Coconut source)
    # (more replies than would fit into the server's and the socket's buffers)
    assert run(conn, (fmap)(len, replicateM(20000, Redis.echo("x" * 100)))) == 20000  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_constant_space_pipelining)  #570 (line in Coconut source)


@needs_server  #576 (line in Coconut source)
def test_geo(conn: Redis.Connection) -> None:  #577 (line in Coconut source)
    cities = "{geo}cities"  #578 (line in Coconut source)
    palermo = (13.361389, 38.115556, "Palermo")  #579 (line in Coconut source)
    near = Redis.GeoSearchByRadius(200, Redis.GeoKilometers())  #580 (line in Coconut source)
    checked(conn, [  #581 (line in Coconut source)
        (Redis.geoadd(cities, [palermo, (15.087269, 37.502669, "Catania")]), 2), (  #582 (line in Coconut source)
            Redis.geoaddOpts(  #584 (line in Coconut source)
                cities, [palermo, (12.496366, 41.902782, "Rome")],  #585 (line in Coconut source)
                Redis.defaultGeoAddOpts._replace(  #586 (line in Coconut source)
                    geoAddCondition=Just(Redis.Nx()), geoAddChange=True)),  #587 (line in Coconut source)
            1), (  #589 (line in Coconut source)
            Redis.geodist(cities, "Palermo", "Rome", Just(Redis.GeoKilometers())),  #592 (line in Coconut source)
            lambda distance: distance.x > 400), (  #593 (line in Coconut source)
            Redis.geoaddOpts(  #596 (line in Coconut source)
                cities, [(9.19, 45.4642, "Milan"),],  #597 (line in Coconut source)
                Redis.defaultGeoAddOpts._replace(geoAddCondition=Just(Redis.Xx()))),  #598 (line in Coconut source)
            0), (  #599 (line in Coconut source)
            Redis.geodist(cities, "Palermo", "Catania", nothing),  #602 (line in Coconut source)
            lambda distance: abs(distance.x - 166274.1516) < 1000), (  #603 (line in Coconut source)
            Redis.geopos(cities, ["Palermo", "Catania", "Atlantis"]),  #606 (line in Coconut source)
            lambda places: (  #607 (line in Coconut source)
                [place.x.geoLongitude for place in places[:2]] == pytest.approx(  #608 (line in Coconut source)
                    [13.361389, 15.087269])  #609 (line in Coconut source)
                and [place.x.geoLatitude for place in places[:2]] == pytest.approx(  #611 (line in Coconut source)
                    [38.115556, 37.502669])  #612 (line in Coconut source)
                and places[2] == nothing)), (  #614 (line in Coconut source)
            Redis.geoSearch(cities, Redis.GeoSearchFromMember("Palermo"), near, (  #618 (line in Coconut source)
                Redis.defaultGeoSearchOpts._replace(  #619 (line in Coconut source)
                    geoSearchWithDist=True, geoSearchOrder=Just(Redis.GeoAsc())))),  #620 (line in Coconut source)
            lambda found: (  #623 (line in Coconut source)
                [x.geoLocationMember for x in found] == [b"Palermo", b"Catania"]  #624 (line in Coconut source)
                and found[0].geoLocationDist.x < 0.001  #625 (line in Coconut source)
                and found[0].geoLocationCoordinates == nothing)), (  #626 (line in Coconut source)
            Redis.geoSearch(cities, Redis.GeoSearchFromMember("Palermo"), near, (  #630 (line in Coconut source)
                Redis.defaultGeoSearchOpts._replace(  #631 (line in Coconut source)
                    geoSearchWithCoord=True,  #632 (line in Coconut source)
                    geoSearchWithHash=True,  #633 (line in Coconut source)
                    geoSearchCount=Just(1)))),  #634 (line in Coconut source)
            lambda found: (  #637 (line in Coconut source)
                len(found) == 1 and found[0].geoLocationDist == nothing  #638 (line in Coconut source)
                and found[0].geoLocationCoordinates.x.geoLatitude == pytest.approx(  #639 (line in Coconut source)
                    38.115556)  #640 (line in Coconut source)
                and found[0].geoLocationHash != nothing)), (  #642 (line in Coconut source)
            Redis.geoSearchStore(  #646 (line in Coconut source)
                "{geo}near", cities, Redis.GeoSearchFromLonLat(15, 37), near,  #647 (line in Coconut source)
                Redis.defaultGeoSearchStoreOpts._replace(geoSearchStoreStoredist=True)),  #648 (line in Coconut source)
            2), (  #649 (line in Coconut source)
            Redis.zrangeWithscores("{geo}near", 0, -1),  #652 (line in Coconut source)
            lambda found: (  #653 (line in Coconut source)
                [name for name, _ in found] == [b"Catania", b"Palermo"]  #654 (line in Coconut source)
                and found[0][1] < found[1][1]))])  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_geo)  #576 (line in Coconut source)


@needs_server  #661 (line in Coconut source)
def test_wait(conn: Redis.Connection) -> None:  #662 (line in Coconut source)
    checked(conn, [(Redis.set("wait:key", "value"), Redis.Ok()), (Redis.wait(0, 0), 0)])  #663 (line in Coconut source)
    # (which came with Redis 7.2)
    _coconut_case_match_to_0 = run(conn, Redis.waitaof(0, 0, 0))  #665 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #666 (line in Coconut source)
    if TYPE_CHECKING:  #666 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #666 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #666 (line in Coconut source)
        message = _coconut_sentinel  #666 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #666 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #666 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #666 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #666 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Redis.Error):  #666 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Redis.Error, 'Redis.Error', 1)  # type: _coconut_matched_fields  #666 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #666 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_2[0]  #666 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #666 (line in Coconut source)
    if _coconut_case_match_check_0:  #666 (line in Coconut source)
        message = _coconut_match_set_name_message  #666 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #666 (line in Coconut source)
        assert b"unknown command" in message, TYPE_CHECKING or _coconut_assert_msg('b"unknown command" in message', 'message', message)  #667 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #668 (line in Coconut source)
        if TYPE_CHECKING:  #668 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #668 (line in Coconut source)
        result = _coconut_case_match_to_0  #668 (line in Coconut source)
        assert result == Right(Redis.WaitAofResult(0, 0))  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wait)  #661 (line in Coconut source)


@needs_server  #672 (line in Coconut source)
def test_keys(conn: Redis.Connection) -> None:  #673 (line in Coconut source)
    checked(conn, [  #674 (line in Coconut source)
        (Redis.set("{same}key", "value"), Redis.Ok()),  #675 (line in Coconut source)
        (Redis.get("{same}key"), Just(b"value")),  #676 (line in Coconut source)
        (Redis.exists("{same}key"), True),  #677 (line in Coconut source)
        (Redis.exists("{same}other"), False),  #678 (line in Coconut source)
        (Redis.expire("{same}key", 1), True),  #679 (line in Coconut source)
        (Redis.pexpire("{same}key", 1000), True),  #680 (line in Coconut source)
        (Redis.ttl("{same}key"), (_coconut_complex_partial(_coconut_in, {1: (0, 1)}, 2, ()))),  #681 (line in Coconut source)
        (Redis.pttl("{same}key"), lambda left: 500 < left <= 1000),  #682 (line in Coconut source)
        (Redis.persist("{same}key"), True)])  #683 (line in Coconut source)
    dumped = run(conn, Redis.dump("{same}key")).x  #685 (line in Coconut source)
    checked(conn, [  #686 (line in Coconut source)
        (Redis.restore("{same}key'", 0, dumped), Redis.Ok()),  #687 (line in Coconut source)
        (Redis.rename("{same}key", "{same}key'"), Redis.Ok()),  #688 (line in Coconut source)
        (Redis.renamenx("{same}key'", "{same}key"), True),  #689 (line in Coconut source)
        (Redis.del_(["{same}key",]), 1)])  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #672 (line in Coconut source)


@needs_server  #694 (line in Coconut source)
def test_expire_at(conn: Redis.Connection) -> None:  #695 (line in Coconut source)
    expiry = int(time.time()) + 2  #696 (line in Coconut source)
    checked(conn, [  #697 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #698 (line in Coconut source)
        (Redis.expireat("key", expiry), True),  #699 (line in Coconut source)
        (Redis.pexpireat("key", expiry * 1000), True)])  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expire_at)  #694 (line in Coconut source)


@needs_server  #704 (line in Coconut source)
@_coconut_tco  #705 (line in Coconut source)
def test_sort(conn: Redis.Connection) -> None:  #705 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #705 (line in Coconut source)
        (Redis.lpush("ids", ["1", "2", "3"]), 3),  #706 (line in Coconut source)
        (Redis.sort("ids", Redis.defaultSortOpts), [b"1", b"2", b"3"]),  #707 (line in Coconut source)
        (Redis.sortStore("ids", "anotherKey", Redis.defaultSortOpts), 3),  #708 (line in Coconut source)
        (Redis.mset([  #709 (line in Coconut source)
            ("weight_1", "1"), ("weight_2", "2"), ("weight_3", "3"),  #710 (line in Coconut source)
            ("object_1", "foo"), ("object_2", "bar"), ("object_3", "baz")]),  #711 (line in Coconut source)
        Redis.Ok()),  #712 (line in Coconut source)
        (Redis.sort("ids", Redis.defaultSortOpts._replace(  #713 (line in Coconut source)
            sortOrder=Redis.Desc(), sortAlpha=True, sortLimit=(1, 2),  #714 (line in Coconut source)
            sortBy=Just("weight_*"), sortGet=["#", "object_*"])),  #715 (line in Coconut source)
        [b"2", b"bar", b"1", b"foo"])])  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sort)  #704 (line in Coconut source)


@needs_server  #720 (line in Coconut source)
@_coconut_tco  #721 (line in Coconut source)
def test_get_type(conn: Redis.Connection) -> None:  #721 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #721 (line in Coconut source)
        (Redis.getType("key"), Redis.NoType()),  #722 (line in Coconut source)
        *flatten(  #723 (line in Coconut source)
            ([(create, okay), (Redis.getType("key"), kind), (Redis.del_(["key",]), 1)]  #724 (line in Coconut source)
            for create, kind in [  #725 (line in Coconut source)
                (Redis.set("key", "value"), Redis.String()),  #726 (line in Coconut source)
                (Redis.hset("key", [("field", "value"),]), Redis.Hash()),  #727 (line in Coconut source)
                (Redis.lpush("key", ["value",]), Redis.List()),  #728 (line in Coconut source)
                (Redis.sadd("key", ["member",]), Redis.Set()),  #729 (line in Coconut source)
                (Redis.zadd("key", [(42, "member"), (12.3, "value")]), Redis.ZSet()),  #730 (line in Coconut source)
                (Redis.xadd("key", "*", [("field", "value"),]), Redis.Stream())]))])  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_type)  #720 (line in Coconut source)


@needs_server  #737 (line in Coconut source)
@_coconut_tco  #738 (line in Coconut source)
def test_string_commands(conn: Redis.Connection) -> None:  #738 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #738 (line in Coconut source)
        (Redis.set("mykey", "Hello"), Redis.Ok()),  #739 (line in Coconut source)
        (Redis.getdel("mykey"), Just(b"Hello")),  #740 (line in Coconut source)
        (Redis.get("mykey"), nothing),  #741 (line in Coconut source)
        (Redis.set("mykey", "Hello"), Redis.Ok()), (  #742 (line in Coconut source)
            Redis.getexOpts("mykey", Redis.defaultGetExOpts._replace(getExSeconds=Just(10))),  #744 (line in Coconut source)
            Just(b"Hello")),  #745 (line in Coconut source)
        (Redis.ttl("mykey"), lambda left: 0 <= left <= 10)])  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_string_commands)  #737 (line in Coconut source)


@needs_server  #751 (line in Coconut source)
def test_random_fields(conn: Redis.Connection) -> None:  #752 (line in Coconut source)
    coin = [(b"heads", b"obverse"), (b"tails", b"reverse"), (b"edge", b"null")]  #753 (line in Coconut source)
    sides = [side for side, _ in coin]  #754 (line in Coconut source)
    checked(conn, [  #755 (line in Coconut source)
        (Redis.hset("coin", coin), 3),  #756 (line in Coconut source)
        (Redis.hrandfield("coin"), lambda field: field.x in sides), (  #757 (line in Coconut source)
            Redis.hrandfieldCount("coin", 2),  #759 (line in Coconut source)
            lambda fields: len(set(fields)) == len(fields) == 2 and set(fields) <= set(sides)), (  #760 (line in Coconut source)
            Redis.hrandfieldCountWithValues("coin", 2),  #763 (line in Coconut source)
            lambda fields: len(fields) == 2 and set(fields) <= set(coin))])  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_fields)  #751 (line in Coconut source)


@needs_server  #769 (line in Coconut source)
@_coconut_tco  #770 (line in Coconut source)
def test_sets(conn: Redis.Connection) -> None:  #770 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #770 (line in Coconut source)
        (Redis.sadd("set", ["member",]), 1),  #771 (line in Coconut source)
        (Redis.sismember("set", "member"), True),  #772 (line in Coconut source)
        (Redis.scard("set"), 1),  #773 (line in Coconut source)
        (Redis.smembers("set"), [b"member",]),  #774 (line in Coconut source)
        (Redis.srandmember("set"), Just(b"member")),  #775 (line in Coconut source)
        (Redis.spop("set"), Just(b"member")),  #776 (line in Coconut source)
        (Redis.srem("set", ["member",]), 0),  #777 (line in Coconut source)
        (Redis.smove("{same}set", "{same}set'", "member"), False),  #778 (line in Coconut source)
        (Redis.sadd("set", ["member1", "member2"]), 2),  #779 (line in Coconut source)
        (Redis.spopN("set", 2), lambda popped: sorted(popped) == [b"member1", b"member2"]),  #780 (line in Coconut source)
        (Redis.sadd("set", ["member1", "member2"]), 2),  #781 (line in Coconut source)
        (Redis.srandmemberN("set", 2), lambda found: sorted(found) == [b"member1", b"member2"])])  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sets)  #769 (line in Coconut source)


@needs_server  #786 (line in Coconut source)
def test_random_members(conn: Redis.Connection) -> None:  #787 (line in Coconut source)
    scores = [(b"one", 1), (b"two", 2), (b"three", 3)]  #788 (line in Coconut source)
    names = {name for name, _ in scores}  #789 (line in Coconut source)
    checked(conn, [  #790 (line in Coconut source)
        (Redis.zadd("zset", [(score, name) for name, score in scores]), 3),  #791 (line in Coconut source)
        (Redis.zrandmember("zset"), lambda member: member.x in names), (  #792 (line in Coconut source)
            Redis.zrandmemberN("zset", 2),  #794 (line in Coconut source)
            lambda found: len(found) == 2 and set(found) <= names), (  #795 (line in Coconut source)
            Redis.zrandmemberWithscores("zset", 2),  #798 (line in Coconut source)
            lambda found: len(found) == 2 and set(found) <= set(scores))])  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_members)  #786 (line in Coconut source)


@needs_server  #804 (line in Coconut source)
def test_sorted_set_commands(conn: Redis.Connection) -> None:  #805 (line in Coconut source)
    both = ["{same}zset1", "{same}zset2"]  #806 (line in Coconut source)
    checked(conn, [  #807 (line in Coconut source)
        (Redis.zadd("{same}zset1", [(1, "one"), (2, "two"), (3, "three")]), 3),  #808 (line in Coconut source)
        (Redis.zadd("{same}zset2", [(1, "one"), (2, "two")]), 2),  #809 (line in Coconut source)
        (Redis.zdiff(both), [b"three",]),  #810 (line in Coconut source)
        (Redis.zdiffWithscores(both), [(b"three", 3),]),  #811 (line in Coconut source)
        (Redis.zdiffstore("{same}out", both), 1),  #812 (line in Coconut source)
        (Redis.zrangeWithscores("{same}out", 0, -1), [(b"three", 3),]),  #813 (line in Coconut source)
        (Redis.zinter(both), [b"one", b"two"]),  #814 (line in Coconut source)
        (Redis.zinterWithscores(both), [(b"one", 2), (b"two", 4)]),  #815 (line in Coconut source)
        (Redis.zinterWithscoresOpts(both, Redis.defaultZAggregateOpts._replace(  #816 (line in Coconut source)
            zAggregateWeights=[2, 3], zAggregateAggregate=Redis.Max()))  #817 (line in Coconut source)
        , [(b"one", 3), (b"two", 6)]),  #818 (line in Coconut source)
        (Redis.zunion(both), [b"one", b"three", b"two"]),  #819 (line in Coconut source)
        (Redis.zunionWithscores(both), [(b"one", 2), (b"three", 3), (b"two", 4)]),  #820 (line in Coconut source)
        (Redis.zmscore("{same}zset1", ["one", "notamember"]), [Just(1), nothing]),  #821 (line in Coconut source)
        (Redis.zrangestore("{same}newzset", "{same}zset1", 2, -1), 1),  #822 (line in Coconut source)
        (Redis.zrange("{same}newzset", 0, -1), [b"three",])])  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sorted_set_commands)  #804 (line in Coconut source)


@needs_server  #827 (line in Coconut source)
def test_transaction(conn: Redis.Connection) -> None:  #828 (line in Coconut source)
    checked(conn, [  #829 (line in Coconut source)
        (Redis.watch(["{same}k1", "{same}k2"]), Redis.Ok()),  #830 (line in Coconut source)
        (Redis.unwatch, Redis.Ok()),  #831 (line in Coconut source)
        (Redis.set("{same}foo", "foo"), Redis.Ok()),  #832 (line in Coconut source)
        (Redis.set("{same}bar", "bar"), Redis.Ok())])  #833 (line in Coconut source)

    @do  #836 (line in Coconut source)
    async def both() -> Redis.RedisTx[T.Any]:  #837 (line in Coconut source)
        foo = await Redis.get("{same}foo")  #838 (line in Coconut source)
        bar = await Redis.get("{same}bar")  #839 (line in Coconut source)
        return pure(liftA2((_coconut_comma_op), foo, bar))  #840 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #836 (line in Coconut source)


    assert run(conn, Redis.multiExec(both())) == Redis.TxSuccess(  #842 (line in Coconut source)
        (Just(b"foo"), Just(b"bar")))  #843 (line in Coconut source)

    @do  #846 (line in Coconut source)
    async def meddled() -> Redis.Redis[T.Any]:  #847 (line in Coconut source)
        await Redis.watch(["{same}foo",])  #848 (line in Coconut source)
        # (another connection changes what's watched)
        await liftIO(IO(lambda: run(conn, Redis.set("{same}foo", "changed"))))  #850 (line in Coconut source)
        return Redis.multiExec(both())  #851 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(meddled, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #846 (line in Coconut source)


    assert run(conn, meddled()) == Redis.TxAborted()  #853 (line in Coconut source)

    @do  #855 (line in Coconut source)
    async def mistaken() -> Redis.RedisTx[T.Any]:  #856 (line in Coconut source)
        return Redis.lpush("{same}foo", ["x",])  #857 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mistaken, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #855 (line in Coconut source)


    assert (_coconut_complex_partial(isinstance, {1: Redis.TxError}, 2, ()))(run(conn, Redis.multiExec(mistaken())))  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transaction)  #827 (line in Coconut source)


@needs_server  #862 (line in Coconut source)
def test_set_options(conn: Redis.Connection) -> None:  #863 (line in Coconut source)
    options = [  #864 (line in Coconut source)
        dict(setUnixSeconds=Just(int(time.time()) + 2000)),  #865 (line in Coconut source)
        dict(setMilliseconds=Just(20000)),  #866 (line in Coconut source)
        dict(setKeepTTL=True)]  #867 (line in Coconut source)
    checked(conn, [  #869 (line in Coconut source)
        (Redis.set("hello", "hi"), Redis.Ok()), *((  #870 (line in Coconut source)
                Redis.setOpts("hello", "hi", Redis.defaultSetOpts._replace(**option)),  #873 (line in Coconut source)
                Redis.Ok())  #874 (line in Coconut source)
            for option in options),  #876 (line in Coconut source)
        (Redis.ttl("hello"), lambda left: 0 < left <= 20),  #878 (line in Coconut source)
        (Redis.setGet("hello", "henlo"), b"hi"), (  #879 (line in Coconut source)
            Redis.setGetOpts(  #881 (line in Coconut source)
                "hello",  #882 (line in Coconut source)
                "henlo2",  #883 (line in Coconut source)
                Redis.defaultSetOpts._replace(setCondition=Just(Redis.Nx()))),  #884 (line in Coconut source)
            b"henlo"),  #885 (line in Coconut source)
        (Redis.get("hello"), Just(b"henlo"))])  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_options)  #862 (line in Coconut source)


@needs_server  #891 (line in Coconut source)
def test_functions(conn: Redis.Connection) -> None:  #892 (line in Coconut source)
    library = """#!lua name=mylib
    redis.register_function('myfunc', function(keys, args) return args[1] end)
    redis.register_function{
        function_name='myro', flags={ 'no-writes' },
        callback=function(keys, args) return redis.call('GET', keys[1]) end
    }"""  #898 (line in Coconut source)
    several = lambda reply: (isinstance)(reply, Redis.MultiBulk)  #899 (line in Coconut source)
    checked(conn, [  #900 (line in Coconut source)
        (Redis.functionFlushOpts(Redis.FlushOptsSync()), Redis.Ok()),  #901 (line in Coconut source)
        (Redis.functionLoad(library), b"mylib"),  #902 (line in Coconut source)
        (Redis.fcall(bytes, "myfunc", [], ["hello",]), b"hello"),  #903 (line in Coconut source)
        (Redis.set("mykey", "value"), Redis.Ok()),  #904 (line in Coconut source)
        (Redis.fcallReadonly(bytes, "myro", ["mykey",], []), b"value"),  #905 (line in Coconut source)
        (Redis.functionList, several),  #906 (line in Coconut source)
        (Redis.functionListOpts(Redis.defaultFunctionListOpts._replace(  #907 (line in Coconut source)
            functionListLibraryName=Just("mylib"), functionListWithCode=True))  #908 (line in Coconut source)
        , several),  #909 (line in Coconut source)
        (Redis.functionStats, several)])  #910 (line in Coconut source)
    dumped = run(conn, Redis.functionDump).x  #912 (line in Coconut source)
    checked(conn, [  #913 (line in Coconut source)
        (Redis.functionDelete("mylib"), Redis.Ok()),  #914 (line in Coconut source)
        (Redis.functionRestore(dumped), Redis.Ok()),  #915 (line in Coconut source)
        (Redis.fcall(str, "myfunc", [], ["hello",]), "hello"),  #916 (line in Coconut source)
        (Redis.functionFlushOpts(Redis.FlushOptsSync()), Redis.Ok())])  #917 (line in Coconut source)
    # (there's nothing to kill)
    assert not run(conn, Redis.functionKill)  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #891 (line in Coconut source)


@needs_server  #923 (line in Coconut source)
@_coconut_tco  #924 (line in Coconut source)
def test_command_list(conn: Redis.Connection) -> None:  #924 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #924 (line in Coconut source)
        (Redis.commandList, (_coconut_partial(_coconut_in, b"get"))), (  #925 (line in Coconut source)
            Redis.commandListOpts(Just(Redis.CommandListFilterByPattern("x*"))),  #927 (line in Coconut source)
            lambda names: b"xadd" in names and b"get" not in names), (  #928 (line in Coconut source)
            Redis.commandListOpts(Just(Redis.CommandListFilterByAclCat("connection"))),  #931 (line in Coconut source)
            (_coconut_partial(_coconut_in, b"ping"))),  #932 (line in Coconut source)
        (Redis.command, lambda infos: any((info.name == b"get" for info in infos)))])  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_list)  #923 (line in Coconut source)


@needs_server  #938 (line in Coconut source)
def test_scans(conn: Redis.Connection) -> None:  #939 (line in Coconut source)
    matching = lambda pattern: Redis.defaultScanOpts._replace(scanMatch=Just(pattern))  #940 (line in Coconut source)
    checked(conn, [  #941 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #942 (line in Coconut source)
        (Redis.scan(Redis.cursor0), (Redis.cursor0, [b"key",])), (  #943 (line in Coconut source)
            Redis.scanOpts(Redis.cursor0, matching("k*"), nothing),  #945 (line in Coconut source)
            (Redis.cursor0, [b"key",])),  #946 (line in Coconut source)
        (Redis.scanOpts(Redis.cursor0, matching("not*"), nothing), (Redis.cursor0, []))])  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scans)  #938 (line in Coconut source)


@needs_server  #952 (line in Coconut source)
def test_zrangelex(conn: Redis.Connection) -> None:  #953 (line in Coconut source)
    lex = _coconut_partial(Redis.zrangebylex, "zrangebylex")  #954 (line in Coconut source)
    checked(conn, [(  #955 (line in Coconut source)
            Redis.zadd(  #957 (line in Coconut source)
                "zrangebylex", [(10, "aaa"), (10, "abb"), (10, "ccc"), (10, "ddd")]),  #958 (line in Coconut source)
            4),  #960 (line in Coconut source)
        (lex(Redis.Incl("aaa"), Redis.Incl("bbb")), [b"aaa", b"abb"]),  #962 (line in Coconut source)
        (lex(Redis.Excl("aaa"), Redis.Excl("ddd")), [b"abb", b"ccc"]),  #963 (line in Coconut source)
        (lex(Redis.Minr(), Redis.Maxr()), [b"aaa", b"abb", b"ccc", b"ddd"]), (  #964 (line in Coconut source)
            Redis.zrangebylexLimit("zrangebylex", Redis.Minr(), Redis.Maxr(), 2, 1),  #966 (line in Coconut source)
            [b"ccc",])])  #967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zrangelex)  #952 (line in Coconut source)


def added(stream: str, ids: _coconut.typing.Iterable[int]) -> Pairs:  #972 (line in Coconut source)
    """Entries, whose field and value are called after their position."""  #973 (line in Coconut source)
    return [(  #974 (line in Coconut source)
            Redis.xadd(stream, str(entry), [(f"key{i}", f"value{i}"),]),  #976 (line in Coconut source)
            f"{entry}-0".encode())  #977 (line in Coconut source)
        for i, entry in enumerate(ids, 1)]  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(added)  #972 (line in Coconut source)


@_coconut_tco  #983 (line in Coconut source)
def record(entry: int, *pairs: (_coconut.typing.Tuple[bytes, bytes])) -> Redis.StreamsRecord:  #983 (line in Coconut source)
    return _coconut_tail_call_of(Redis.StreamsRecord)(f"{entry}-0".encode(), list(pairs))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #983 (line in Coconut source)


@needs_server  #987 (line in Coconut source)
def test_xadd_read(conn: Redis.Connection) -> None:  #988 (line in Coconut source)
    trimmed = lambda approx: Redis.defaultXAddOpts._replace(  #989 (line in Coconut source)
        xAddTrimOpts=Just(Redis.trimOpts(Redis.TrimMaxlen(1), approx)))  #990 (line in Coconut source)
    checked(conn, [(  #992 (line in Coconut source)
            Redis.xadd("{same}stream", "123", [("key", "value"), ("key2", "value2")]),  #994 (line in Coconut source)
            b"123-0"),  #995 (line in Coconut source)
        (Redis.xadd("{same}other", "456", [("key1", "value1"),]), b"456-0"), (  #997 (line in Coconut source)
            Redis.xaddOpts("{same}third", "*", [("k", "v"),], trimmed(Redis.TrimExact())),  #999 (line in Coconut source)
            okay), (  #1000 (line in Coconut source)
            Redis.xaddOpts(  #1003 (line in Coconut source)
                "{same}third", "*", [("k", "v"),], trimmed(Redis.TrimApprox(nothing))),  #1004 (line in Coconut source)
            okay),  #1006 (line in Coconut source)
        (Redis.xread([("{same}stream", "0"), ("{same}other", "0")]), Just([  #1008 (line in Coconut source)
            Redis.XReadResponse(  #1009 (line in Coconut source)
                b"{same}stream", [record(123, (b"key", b"value"), (b"key2", b"value2")),]),  #1010 (line in Coconut source)
            Redis.XReadResponse(b"{same}other", [record(456, (b"key1", b"value1")),])])),  #1012 (line in Coconut source)
        (Redis.xread([("{same}stream", "123"),]), nothing),  #1014 (line in Coconut source)
        (Redis.xlen("{same}stream"), 1)])  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xadd_read)  #987 (line in Coconut source)


@needs_server  #1019 (line in Coconut source)
def test_xgroups(conn: Redis.Connection) -> None:  #1020 (line in Coconut source)
    first = record(121, (b"key1", b"value1"))  #1021 (line in Coconut source)
    second = record(122, (b"key2", b"value2"))  #1022 (line in Coconut source)
    checked(conn, [  #1023 (line in Coconut source)
        *added("stream", [121, 122]),  #1024 (line in Coconut source)
        (Redis.xgroupCreate("stream", "group", "0"), Redis.Ok()),  #1025 (line in Coconut source)
        (Redis.xgroupCreateOpts("new", "group", "0", Redis.defaultXGroupCreateOpts._replace(  #1026 (line in Coconut source)
            xGroupCreateMkStream=True, xGroupCreateEntriesRead=Just("1234")))  #1027 (line in Coconut source)
        , Redis.Ok()), (  #1028 (line in Coconut source)
            Redis.xreadGroupOpts("group", "one", [("stream", ">"),], (  #1030 (line in Coconut source)
                Redis.defaultXReadGroupOpts._replace(xReadGroupCount=Just(1))))  #1031 (line in Coconut source)
            , Just([Redis.XReadResponse(b"stream", [first,]),])), (  #1032 (line in Coconut source)
            Redis.xreadGroup("group", "two", [("stream", ">"),]),  #1035 (line in Coconut source)
            Just([Redis.XReadResponse(b"stream", [second,]),])),  #1036 (line in Coconut source)
        (Redis.xreadGroup("group", "two", [("stream", ">"),]), nothing), (  #1038 (line in Coconut source)
            Redis.xpendingSummary("stream", "group"),  #1040 (line in Coconut source)
            Redis.XPendingSummaryResponse(  #1041 (line in Coconut source)
                2, b"121-0", b"122-0", [(b"one", 1), (b"two", 1)])), (  #1042 (line in Coconut source)
            Redis.xpendingDetail(  #1046 (line in Coconut source)
                "stream", "group", "121", "121", 10, Redis.defaultXPendingDetailOpts),  #1047 (line in Coconut source)
            lambda found: [(x.messageId, x.consumer) for x in found] == [(b"121-0", b"one"),]), (  #1049 (line in Coconut source)
            Redis.xclaim("stream", "group", "two", 0, Redis.defaultXClaimOpts, ["121",]),  #1052 (line in Coconut source)
            [first,]), (  #1053 (line in Coconut source)
            Redis.xclaimJustIds(  #1056 (line in Coconut source)
                "stream", "group", "two", 0, Redis.defaultXClaimOpts, ["121",]),  #1057 (line in Coconut source)
            [b"121-0",]), (  #1059 (line in Coconut source)
            Redis.xautoclaim("stream", "group", "three", 0, "0"),  #1062 (line in Coconut source)
            Redis.XAutoclaimResult(b"0-0", [first, second], [])), (  #1063 (line in Coconut source)
            Redis.xautoclaimJustIds("stream", "group", "three", 0, "0"),  #1066 (line in Coconut source)
            Redis.XAutoclaimResult(b"0-0", [b"121-0", b"122-0"], [])),  #1067 (line in Coconut source)
        (Redis.xack("stream", "group", ["121", "122"]), 2),  #1069 (line in Coconut source)
        (Redis.xgroupDelConsumer("stream", "group", "three"), 0),  #1070 (line in Coconut source)
        (Redis.xgroupDestroy("stream", "group"), True)])  #1071 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xgroups)  #1019 (line in Coconut source)


@needs_server  #1075 (line in Coconut source)
def test_xinfo(conn: Redis.Connection) -> None:  #1076 (line in Coconut source)
    checked(conn, [  #1077 (line in Coconut source)
        *added("stream", [121, 122]),  #1078 (line in Coconut source)
        (Redis.xgroupCreate("stream", "group", "0"), Redis.Ok()),  #1079 (line in Coconut source)
        (Redis.xreadGroup("group", "one", [("stream", ">"),]), okay), (  #1080 (line in Coconut source)
            Redis.xinfoConsumers("stream", "group"),  #1082 (line in Coconut source)
            lambda found: [  #1083 (line in Coconut source)
                (x.xinfoConsumerName, x.xinfoConsumerNumPendingMessages) for x in found  #1084 (line in Coconut source)
            ] == [(b"one", 2),]), (  #1085 (line in Coconut source)
            Redis.xinfoGroups("stream"),  #1088 (line in Coconut source)
            lambda found: [(  #1089 (line in Coconut source)
                    x.xinfoGroupsGroupName,  #1091 (line in Coconut source)
                    x.xinfoGroupsNumConsumers,  #1092 (line in Coconut source)
                    x.xinfoGroupsNumPendingMessages)  #1093 (line in Coconut source)
                for x in found  #1095 (line in Coconut source)
            ] == [(b"group", 1, 2),]), (  #1096 (line in Coconut source)
            Redis.xinfoStream("stream"),  #1099 (line in Coconut source)
            lambda info: (  #1100 (line in Coconut source)
                info.xinfoStreamLength == 2 and info.xinfoStreamNumGroups == 1  #1101 (line in Coconut source)
                and info.xinfoStreamFirstEntry == record(121, (b"key1", b"value1"))))])  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xinfo)  #1075 (line in Coconut source)


@needs_server  #1108 (line in Coconut source)
def test_xrange(conn: Redis.Connection) -> None:  #1109 (line in Coconut source)
    second = record(122, (b"key2", b"value2"))  #1110 (line in Coconut source)
    third = record(123, (b"key3", b"value3"))  #1111 (line in Coconut source)
    checked(conn, [  #1112 (line in Coconut source)
        *added("stream", [121, 122, 123, 124]),  #1113 (line in Coconut source)
        (Redis.xrange("stream", "122", "123", nothing), [second, third]),  #1114 (line in Coconut source)
        (Redis.xrange("stream", "122", "123", Just(1)), [second,]),  #1115 (line in Coconut source)
        (Redis.xrevRange("stream", "123", "122", nothing), [third, second])])  #1116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xrange)  #1108 (line in Coconut source)


@needs_server  #1120 (line in Coconut source)
@_coconut_tco  #1121 (line in Coconut source)
def test_xdel_trim(conn: Redis.Connection) -> None:  #1121 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1121 (line in Coconut source)
        *added("stream", [121, 122, 123, 124, 125]),  #1122 (line in Coconut source)
        (Redis.xdel("stream", ["122",]), 1),  #1123 (line in Coconut source)
        (Redis.xlen("stream"), 4),  #1124 (line in Coconut source)
        (Redis.xtrim("stream", Redis.trimOpts(Redis.TrimMaxlen(2), Redis.TrimExact())), 2), (  #1125 (line in Coconut source)
            Redis.xtrim("stream", Redis.trimOpts(Redis.TrimMinId("125"), Redis.TrimExact())),  #1127 (line in Coconut source)
            1)])  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xdel_trim)  #1120 (line in Coconut source)


@needs_server  #1133 (line in Coconut source)
@_coconut_tco  #1134 (line in Coconut source)
def test_server(conn: Redis.Connection) -> None:  #1134 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1134 (line in Coconut source)
        (Redis.time, lambda now: abs(now[0] - time.time()) < 5),  #1135 (line in Coconut source)
        (Redis.slaveof("no", "one"), Redis.Ok()),  #1136 (line in Coconut source)
        (Redis.dbsize, 0),  #1137 (line in Coconut source)
        (Redis.save, Redis.Ok()),  #1138 (line in Coconut source)
        (Redis.lastsave, okay),  #1139 (line in Coconut source)
        (Redis.info, (_coconut_partial(_coconut_in, b"redis_version"))),  #1140 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #1141 (line in Coconut source)
        (Redis.debugObject("key"), (_coconut_partial(_coconut_in, b"encoding:embstr"))),  #1142 (line in Coconut source)
        (Redis.clientId, okay),  #1143 (line in Coconut source)
        (Redis.clientUnpause, Redis.Ok())])  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_server)  #1133 (line in Coconut source)


@needs_server  #1148 (line in Coconut source)
@_coconut_tco  #1149 (line in Coconut source)
def test_hashes(conn: Redis.Connection) -> None:  #1149 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1149 (line in Coconut source)
        (Redis.hset("key", [("field", "another"),]), 1),  #1150 (line in Coconut source)
        (Redis.hset("key", [("field", "another"),]), 0),  #1151 (line in Coconut source)
        (Redis.hset("key", [("field", "value"),]), 0),  #1152 (line in Coconut source)
        (Redis.hsetnx("key", "field", "value"), False),  #1153 (line in Coconut source)
        (Redis.hexists("key", "field"), True),  #1154 (line in Coconut source)
        (Redis.hlen("key"), 1),  #1155 (line in Coconut source)
        (Redis.hget("key", "field"), Just(b"value")),  #1156 (line in Coconut source)
        (Redis.hmget("key", ["field", "-"]), [Just(b"value"), nothing]),  #1157 (line in Coconut source)
        (Redis.hgetall("key"), [(b"field", b"value"),]),  #1158 (line in Coconut source)
        (Redis.hkeys("key"), [b"field",]),  #1159 (line in Coconut source)
        (Redis.hvals("key"), [b"value",]),  #1160 (line in Coconut source)
        (Redis.hdel("key", ["field",]), 1),  #1161 (line in Coconut source)
        (Redis.hmset("key", [("field", "40"),]), Redis.Ok()),  #1162 (line in Coconut source)
        (Redis.hincrby("key", "field", 2), 42),  #1163 (line in Coconut source)
        (Redis.hincrbyfloat("key", "field", 2), 44)])  #1164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashes)  #1148 (line in Coconut source)


@needs_server  #1168 (line in Coconut source)
@_coconut_tco  #1169 (line in Coconut source)
def test_hyper_log_log(conn: Redis.Connection) -> None:  #1169 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1169 (line in Coconut source)
        (Redis.pfadd("{same}hll1", ["a",]), 1),  #1170 (line in Coconut source)
        (Redis.pfcount(["{same}hll1",]), 1),  #1171 (line in Coconut source)
        (Redis.pfadd("{same}hll1", ["a",]), 0),  #1172 (line in Coconut source)
        (Redis.pfadd("{same}hll2", ["b",]), 1),  #1173 (line in Coconut source)
        (Redis.pfcount(["{same}hll1", "{same}hll2"]), 2),  #1174 (line in Coconut source)
        (Redis.pfmerge("{same}hll3", ["{same}hll1", "{same}hll2"]), b"OK"),  #1175 (line in Coconut source)
        (Redis.pfcount(["{same}hll3",]), 2)])  #1176 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hyper_log_log)  #1168 (line in Coconut source)


@needs_server  #1183 (line in Coconut source)
def test_authentication(server: T.Any, conn: Redis.Connection) -> None:  #1184 (line in Coconut source)
    connected = lambda **options: unIO(Redis.withCheckedConnect(  #1185 (line in Coconut source)
        server.info._replace(**options), lambda opened: Redis.runRedis(opened, ping)))  #1186 (line in Coconut source)
    checked(conn, [(Redis.configSet("requirepass", "pass"), Redis.Ok()),])  #1188 (line in Coconut source)
    assert connected(connectAuth=Just("pass")) == Right(Redis.Pong())  #1189 (line in Coconut source)
    denied = connected()  #1190 (line in Coconut source)
    checked(conn, [  #1191 (line in Coconut source)
        (Redis.auth("pass"), Redis.Ok()),  #1192 (line in Coconut source)
        (Redis.configSet("requirepass", ""), Redis.Ok())])  #1193 (line in Coconut source)
    assert "NOAUTH" in repr(denied)  #1195 (line in Coconut source)
    # (now, there's no password)
    unexpected = raised(lambda: connected(connectAuth=Just("pass")))  #1197 (line in Coconut source)
    assert (isinstance)(unexpected, Redis.ConnectAuthError)  #1198 (line in Coconut source)
    assert b"without any password configured" in unexpected.args[0].message, TYPE_CHECKING or _coconut_assert_msg('b"without any password configured" in unexpected.args[0].message', 'unexpected.args[0].message', unexpected.args[0].message)  #1199 (line in Coconut source)
    allowed = ["ACL", "SETUSER", "test", "on", ">pass", "~*", "&*", "+@all"]  #1200 (line in Coconut source)
    checked(conn, [(Redis.sendRequest(Redis.Status, allowed), Redis.Ok()),])  #1201 (line in Coconut source)
    test = dict(connectAuth=Just("pass"), connectUsername=Just("test"))  #1202 (line in Coconut source)
    assert connected(**test) == Right(Redis.Pong())  #1203 (line in Coconut source)
    wrong = raised(  #1204 (line in Coconut source)
        lambda: connected(connectAuth=Just("pass"), connectUsername=Just("other")))  #1205 (line in Coconut source)
    assert (isinstance)(wrong, Redis.ConnectAuthError)  #1207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_authentication)  #1183 (line in Coconut source)


@needs_server  #1210 (line in Coconut source)
def test_databases(server: T.Any, conn: Redis.Connection) -> None:  #1211 (line in Coconut source)
    checked(conn, [(Redis.set("connect", "value"), Redis.Ok()),])  #1212 (line in Coconut source)
    connected = lambda database: unIO(Redis.withCheckedConnect(  #1213 (line in Coconut source)
        server.info._replace(connectDatabase=database),  #1214 (line in Coconut source)
        lambda opened: Redis.runRedis(opened, Redis.get("connect"))))  #1215 (line in Coconut source)
    assert connected(0) == Right(Just(b"value"))  #1217 (line in Coconut source)
    assert connected(1) == Right(nothing)  #1218 (line in Coconut source)
    assert (isinstance)(raised(lambda: connected(100)), Redis.ConnectSelectError)  #1219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases)  #1210 (line in Coconut source)


@needs_server  #1222 (line in Coconut source)
def test_quit(server: T.Any) -> None:  #1223 (line in Coconut source)
    conn = unIO(Redis.connect(server.info._replace(connectMaxConnections=1)))  #1224 (line in Coconut source)
    checked(conn, [(Redis.quit, Redis.Ok()),])  #1225 (line in Coconut source)
    # (its connection is gone, which is noticed by whoever uses it next, once)
    assert (isinstance)(raised(lambda: run(conn, ping)), Redis.ConnectionLostException)  #1227 (line in Coconut source)
    checked(conn, [(ping, Redis.Pong()),])  #1228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quit)  #1222 (line in Coconut source)


def test_no_server() -> None:  #1231 (line in Coconut source)
    info = Redis.defaultConnectInfo._replace(  #1232 (line in Coconut source)
        connectAddr=Redis.ConnectAddrHostPort("127.0.0.1", free_port()))  #1233 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(Redis.checkedConnect(info))), OSError)  #1235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_server)  #1231 (line in Coconut source)


@needs_server  #1238 (line in Coconut source)
def test_shared_between_threads(conn: Redis.Connection) -> None:  #1239 (line in Coconut source)
    @_coconut_tco  #1240 (line in Coconut source)
    def added(n: int) -> T.Any:  #1240 (line in Coconut source)
        return _coconut_tail_call_of(run)(conn, mapM(lambda _: Redis.incr("count"), range(100)))  #1240 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"int": lambda: int, "T": lambda: T})  #1240 (line in Coconut source)


    with thread_map.multiple_sequential_calls(max_workers=8):  #1241 (line in Coconut source)
        replies = list(thread_map(added, range(16)))  #1242 (line in Coconut source)
    assert sorted((reply.x for reply in flatten(replies))) == list(range(1, 1601))  #1243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shared_between_threads)  #1238 (line in Coconut source)


def test_urls() -> None:  #1246 (line in Coconut source)
    parsed = lambda url: (fmap)(lambda info: (  #1247 (line in Coconut source)
        info.connectAddr, info.connectUsername, info.connectAuth, info.connectDatabase),  #1248 (line in Coconut source)
        Redis.parseConnectInfo(url))  #1247 (line in Coconut source)
    assert parsed("redis://username:password@host:42/2") == Right(  #1250 (line in Coconut source)
        (Redis.ConnectAddrHostPort("host", 42), Just("username"), Just("password"), 2))  #1251 (line in Coconut source)
    assert parsed("redis://:password@host") == Right(  #1253 (line in Coconut source)
        (Redis.ConnectAddrHostPort("host", 6379), nothing, Just("password"), 0))  #1254 (line in Coconut source)
    assert parsed("redis://") == Right(  #1256 (line in Coconut source)
        (Redis.ConnectAddrHostPort("localhost", 6379), nothing, nothing, 0))  #1257 (line in Coconut source)
    assert (  #1259 (line in Coconut source)
        either(  #1260 (line in Coconut source)
            const(nothing), ((lambda _coconut_obj: _coconut_obj.connectTLSParams) if TYPE_CHECKING else _coconut.operator.attrgetter("connectTLSParams")), Redis.parseConnectInfo("rediss://host"))  #1261 (line in Coconut source)
        != nothing)  #1263 (line in Coconut source)
    assert parsed("redis-socket:///path/to.sock?database=2") == Right(  #1265 (line in Coconut source)
        (Redis.ConnectAddrUnixSocket("/path/to.sock"), nothing, nothing, 2))  #1266 (line in Coconut source)
    assert parsed("http://host") == Left("Wrong scheme http:")  #1268 (line in Coconut source)
    assert (isinstance)(parsed("redis://host/two"), Left)  #1269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urls)  #1246 (line in Coconut source)


@needs_server  #1272 (line in Coconut source)
def test_hooks(server: T.Any) -> None:  #1273 (line in Coconut source)
    seen: T.List[str] = []  #1274 (line in Coconut source)
    noted = lambda name: (lambda hooked: lambda x: (seqM)(IO(lambda: seen.append(name)), hooked(x)))  #1275 (line in Coconut source)
    hooks = Redis.Hooks(  #1276 (line in Coconut source)
        sendRequestHook=noted("request"),  #1277 (line in Coconut source)
        sendPubSubHook=noted("pubsub"),  #1278 (line in Coconut source)
        callbackHook=noted("callback"),  #1279 (line in Coconut source)
        sendHook=noted("send"),  #1280 (line in Coconut source)
        receiveHook=lambda received: (seqM)(IO(lambda: seen.append("receive")), received))  #1281 (line in Coconut source)
    conn = unIO(Redis.connect(server.info._replace(connectHooks=hooks)))  #1283 (line in Coconut source)
    counts = lambda: dict(collectby(ident, seen, reduce_func=(_coconut.operator.add), value_func=const(1)))  #1284 (line in Coconut source)
    checked(conn, [(Redis.flushdb, Redis.Ok()), (Redis.set("key", "value"), Redis.Ok())])  #1285 (line in Coconut source)
    assert counts() == dict(request=2, send=2, receive=2)  #1286 (line in Coconut source)

    with meanwhile(lambda: publish_soon(conn, "hooks", "hi")):  #1288 (line in Coconut source)
        unIO(Redis.runRedis(conn, Redis.pubSub(  #1289 (line in Coconut source)
            Redis.subscribe(["hooks",]), lambda _: pure(Redis.unsubscribe(["hooks",])))))  #1290 (line in Coconut source)
    assert counts()["pubsub"] == 2 and counts()["callback"] == 1  #1292 (line in Coconut source)


# Publishing and subscribing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hooks)  #1272 (line in Coconut source)


class meanwhile():  #1298 (line in Coconut source)
    """Do something in another thread, while a with block runs."""  #1299 (line in Coconut source)

    def __init__(self, func: _coconut.typing.Callable[[], T.Any]) -> None:  #1301 (line in Coconut source)
        self.thread = threading.Thread(target=func)  # NOQA (which thread it is)  #1302 (line in Coconut source)


    def __enter__(self) -> None:  #1304 (line in Coconut source)
        self.thread.start()  #1305 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #1307 (line in Coconut source)
        self.thread.join(10)  #1308 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1308 (line in Coconut source)

def publish_soon(conn: Redis.Connection, channel: str, message: str) -> None:  #1311 (line in Coconut source)
    """Publish something, as soon as someone listens to its channel."""  #1312 (line in Coconut source)
    while run(conn, Redis.publish(channel, message)) == Right(0):  #1313 (line in Coconut source)
        time.sleep(0.01)  #1314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish_soon)  #1311 (line in Coconut source)


@needs_server  #1317 (line in Coconut source)
def test_pub_sub(conn: Redis.Connection) -> None:  #1318 (line in Coconut source)
    received: T.List[Redis.Message] = []  #1319 (line in Coconut source)

    @do  #1321 (line in Coconut source)
    async def callback(message: Redis.Message) -> IO[Redis.PubSub]:  #1322 (line in Coconut source)
        await IO(lambda: received.append(message))  #1323 (line in Coconut source)
        _coconut_case_match_to_1 = message  #1324 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #1325 (line in Coconut source)
        if TYPE_CHECKING:  #1325 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1325 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Redis.ChannelMessage):  #1325 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Redis.ChannelMessage, 'Redis.ChannelMessage', 2)  # type: _coconut_matched_fields  #1325 (line in Coconut source)
            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == b"chan1"):  #1325 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1325 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1325 (line in Coconut source)
            if TYPE_CHECKING:  #1325 (line in Coconut source)
                assert _coconut.isinstance(message, Redis.ChannelMessage)  #1325 (line in Coconut source)
            changes = ((mappend)(Redis.unsubscribe(["chan1",]), Redis.subscribe(["chan2",])))  #1326 (line in Coconut source)
        else:  #1328 (line in Coconut source)
            if TYPE_CHECKING:  #1328 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1328 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Redis.ChannelMessage):  #1328 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Redis.ChannelMessage, 'Redis.ChannelMessage', 2)  # type: _coconut_matched_fields  #1328 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #1328 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #1328 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1328 (line in Coconut source)
                if TYPE_CHECKING:  #1328 (line in Coconut source)
                    assert _coconut.isinstance(message, Redis.ChannelMessage)  #1328 (line in Coconut source)
                changes = Redis.unsubscribe(["chan2",])  #1328 (line in Coconut source)
            else:  #1329 (line in Coconut source)
                if TYPE_CHECKING:  #1329 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1329 (line in Coconut source)
                    assert not _coconut.isinstance(message, _coconut.unhandled_data_type(Redis.ChannelMessage, 2)[0] or Redis.ChannelMessage)  #1329 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Redis.PMessage):  #1329 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Redis.PMessage, 'Redis.PMessage', 3)  # type: _coconut_matched_fields  #1329 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #1329 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #1329 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #1329 (line in Coconut source)
                    if TYPE_CHECKING:  #1329 (line in Coconut source)
                        assert _coconut.isinstance(message, Redis.PMessage)  #1329 (line in Coconut source)
                    changes = Redis.punsubscribe([])  #1329 (line in Coconut source)
                else:  #1324 (line in Coconut source)
                    raise _coconut_MatchError('changes = match message:', _coconut_case_match_to_1)  #1324 (line in Coconut source)

        return pure(changes)  #1330 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(callback, None, lambda: {"Redis": lambda: Redis, "IO": lambda: IO})  #1321 (line in Coconut source)


    def publish() -> None:  #1332 (line in Coconut source)
        for_each = _coconut_base_compose(Redis.publish, (_coconut_partial(run, conn), 0, False))  #1333 (line in Coconut source)
        publish_soon(conn, "chan1", "hello")  #1334 (line in Coconut source)
        publish_soon(conn, "chan2", "there")  #1335 (line in Coconut source)
        for_each("pattern:x", "world")  #1336 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish)  #1332 (line in Coconut source)


    with meanwhile(publish):  #1338 (line in Coconut source)
        run(conn, Redis.pubSub(  #1339 (line in Coconut source)
            (mappend)(Redis.subscribe(["chan1",]), Redis.psubscribe(["pattern:*",])),  #1340 (line in Coconut source)
            callback))  #1341 (line in Coconut source)
    assert received == [  #1343 (line in Coconut source)
        Redis.ChannelMessage(b"chan1", b"hello"),  #1344 (line in Coconut source)
        Redis.ChannelMessage(b"chan2", b"there"),  #1345 (line in Coconut source)
        Redis.PMessage(b"pattern:*", b"pattern:x", b"world")]  #1346 (line in Coconut source)
    # (this doesn't wait for anything)
    assert run(conn, Redis.pubSub(mempty, callback)) == ()  #1349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pub_sub)  #1317 (line in Coconut source)


class Listening():  #1352 (line in Coconut source)
    """A controller whose callbacks are called for as long as a with block runs."""  #1353 (line in Coconut source)

    def __init__(  #1355 (line in Coconut source)
        self,  #1356 (line in Coconut source)
        conn: Redis.Connection,  #1357 (line in Coconut source)
        channels: Pairs=(),  #1358 (line in Coconut source)
        patterns: Pairs=()  #1359 (line in Coconut source)
        ) -> None:  #1360 (line in Coconut source)
        self.conn = conn  # NOQA (which connection it is)  #1361 (line in Coconut source)
        self.ctrl = unIO(Redis.newPubSubController(channels, patterns))  # NOQA (which it is)  #1362 (line in Coconut source)
        self.loaded = threading.Event()  # NOQA (which it is)  #1363 (line in Coconut source)
        self.thread = unIO(async_(Redis.pubSubForever(conn, self.ctrl, IO(self.loaded.set))))  # NOQA (which it is)  #1364 (line in Coconut source)


    def __enter__(self) -> T.Any:  #1368 (line in Coconut source)
        assert self.loaded.wait(10)  #1369 (line in Coconut source)
        return self  #1370 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #1372 (line in Coconut source)
        unIO(cancel(self.thread))  #1373 (line in Coconut source)


    def says(self, channel: str, message: str) -> None:  #1375 (line in Coconut source)
        run(self.conn, Redis.publish(channel, message))  #1376 (line in Coconut source)


    def channels(self) -> set[bytes]:  #1378 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #1379 (line in Coconut source)
        return set(run(self.conn, Redis.sendRequest(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["PUBSUB", "CHANNELS"])).x)  #1379 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1379 (line in Coconut source)

def into(messages: queue.Queue[T.Any], label: str) -> T.Any:  #1382 (line in Coconut source)
    """A callback that notes what it's called with."""  #1383 (line in Coconut source)
    return lambda *args: IO(lambda: messages.put((label, *args)))  #1384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(into)  #1382 (line in Coconut source)


def next_messages(messages: queue.Queue[T.Any], n: int) -> set[T.Any]:  #1387 (line in Coconut source)
    return set((messages.get(timeout=10) for _ in range(n)))  #1388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_messages)  #1387 (line in Coconut source)


@needs_server  #1391 (line in Coconut source)
def test_controller(conn: Redis.Connection) -> None:  #1392 (line in Coconut source)
    messages: queue.Queue[T.Any] = queue.Queue()  #1393 (line in Coconut source)
    first = lambda label: into(messages, label)  #1394 (line in Coconut source)
    with Listening(  #1395 (line in Coconut source)
        conn,  #1396 (line in Coconut source)
        [("foo1", first("Foo1")), ("foo2", first("Foo2"))],  #1397 (line in Coconut source)
        [("bar1:*", first("Bar1")), ("bar2:*", first("Bar2"))]  #1398 (line in Coconut source)
        ) as listening:  #1399 (line in Coconut source)
        ctrl = listening.ctrl  #1400 (line in Coconut source)
        assert listening.channels() == {b"foo1", b"foo2"}  #1401 (line in Coconut source)
        listening.says("foo1", "Hello")  #1402 (line in Coconut source)
        assert next_messages(messages, 1) == {("Foo1", b"Hello")}  #1403 (line in Coconut source)
        listening.says("bar2:zzz", "World")  #1404 (line in Coconut source)
        assert next_messages(messages, 1) == {("Bar2", b"bar2:zzz", b"World")}  #1405 (line in Coconut source)

        # subscribe to some of them again
        unIO(Redis.addChannelsAndWait(  #1408 (line in Coconut source)
            ctrl, [("foo1", first("NewFoo1")),], [("bar1:*", first("NewBar1")),]))  #1409 (line in Coconut source)
        assert listening.channels() == {b"foo1", b"foo2"}  #1411 (line in Coconut source)
        listening.says("foo1", "abcdef")  #1412 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1413 (line in Coconut source)
            ("Foo1", b"abcdef"), ("NewFoo1", b"abcdef")}  #1414 (line in Coconut source)

        # and unsubscribe
        unIO(  #1418 (line in Coconut source)
            Redis.removeChannelsAndWait(ctrl, ["foo1", "unused"], ["bar1:*", "unused:*"]))  #1419 (line in Coconut source)
        assert listening.channels() == {b"foo2"}  #1421 (line in Coconut source)
        listening.says("bar1:x", "nobody")  #1422 (line in Coconut source)
        listening.says("foo2", "12345")  #1423 (line in Coconut source)
        listening.says("bar2:aaa", "0987")  #1424 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1425 (line in Coconut source)
            ("Foo2", b"12345"), ("Bar2", b"bar2:aaa", b"0987")}  #1426 (line in Coconut source)
        assert unIO(Redis.currentChannels(ctrl)) == [b"foo2",]  #1428 (line in Coconut source)
        assert unIO(Redis.currentPChannels(ctrl)) == [b"bar2:*",]  #1429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_controller)  #1391 (line in Coconut source)


@needs_server  #1432 (line in Coconut source)
def test_unregister(conn: Redis.Connection) -> None:  #1433 (line in Coconut source)
    messages: queue.Queue[T.Any] = queue.Queue()  #1434 (line in Coconut source)
    with Listening(conn) as listening:  #1435 (line in Coconut source)
        add = _coconut_base_compose(_coconut_partial(Redis.addChannelsAndWait, listening.ctrl), (unIO, 0, False))  #1436 (line in Coconut source)
        label = _coconut_partial(into, messages)  #1437 (line in Coconut source)
        add([("abc", label("Abc")), ("xyz", label("Xyz"))], [("def:*", label("Def")),])  #1438 (line in Coconut source)
        unregister = add(  #1439 (line in Coconut source)
            [("abc", label("Abc2")), ("123", label("123"))],  #1440 (line in Coconut source)
            [("def:*", label("Def2")), ("890:*", label("890"))])  #1441 (line in Coconut source)
        assert listening.channels() == {b"abc", b"xyz", b"123"}  #1443 (line in Coconut source)
        listening.says("abc", "World")  #1444 (line in Coconut source)
        assert next_messages(messages, 2) == {("Abc", b"World"), ("Abc2", b"World")}  #1445 (line in Coconut source)
        listening.says("def:b", "World3")  #1446 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1447 (line in Coconut source)
            ("Def", b"def:b", b"World3"), ("Def2", b"def:b", b"World3")}  #1448 (line in Coconut source)
        unIO(unregister)  #1450 (line in Coconut source)
        deadline = time.monotonic() + 10  #1451 (line in Coconut source)
        while listening.channels() != {b"abc", b"xyz"} and time.monotonic() < deadline:  #1452 (line in Coconut source)
            time.sleep(0.01)  #1453 (line in Coconut source)
        listening.says("abc", "World5")  #1454 (line in Coconut source)
        listening.says("def:c", "World6")  #1455 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1456 (line in Coconut source)
            ("Abc", b"World5"), ("Def", b"def:c", b"World6")}  #1457 (line in Coconut source)
        assert messages.empty()  #1459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unregister)  #1432 (line in Coconut source)


@needs_server  #1462 (line in Coconut source)
def test_error_in_callback(conn: Redis.Connection) -> None:  #1463 (line in Coconut source)
    fails = _coconut_base_compose(ValueError, (throwIO, 0, False))  #1464 (line in Coconut source)
    with Listening(conn, [("foo", fails),]) as listening:  #1465 (line in Coconut source)
        listening.says("foo", "Hello")  #1466 (line in Coconut source)
        result = unIO(waitCatch(listening.thread))  #1467 (line in Coconut source)
    assert (isinstance)(result, Left)  #1468 (line in Coconut source)
    assert repr(result.x) == repr(ValueError(b"Hello"))  #1469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_in_callback)  #1462 (line in Coconut source)


def test_pending_channels() -> None:  #1472 (line in Coconut source)
    ctrl = unIO(Redis.newPubSubController([], []))  #1473 (line in Coconut source)
    ignore = lambda *_: pure(())  #1474 (line in Coconut source)
    unIO(Redis.addChannels(ctrl, [("chan", ignore),], [("pattern:*", ignore),]))  #1475 (line in Coconut source)
    assert unIO(Redis.pendingChannels(ctrl)) == {b"chan"}  #1476 (line in Coconut source)
    assert unIO(Redis.pendingPatternChannels(ctrl)) == {b"pattern:*"}  #1477 (line in Coconut source)
    unIO(Redis.removeChannels(ctrl, ["chan",], ["pattern:*",]))  #1478 (line in Coconut source)
    assert not unIO(Redis.pendingChannels(ctrl))  #1479 (line in Coconut source)
    assert not unIO(Redis.pendingPatternChannels(ctrl))  #1480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pending_channels)  #1472 (line in Coconut source)


@needs_server  #1483 (line in Coconut source)
def test_with_pub_sub(conn: Redis.Connection) -> None:  #1484 (line in Coconut source)
    with meanwhile(lambda: publish_soon(conn, "foo9", "bar")):  #1485 (line in Coconut source)
        received = unIO(Redis.withPubSub(conn, ["foo9",], ["foo1*",], atomically))  #1486 (line in Coconut source)
    assert received == Redis.ChannelMessage(b"foo9", b"bar")  #1487 (line in Coconut source)
    with meanwhile(lambda: publish_soon(conn, "foo100", "bar")):  #1488 (line in Coconut source)
        received_too = unIO(Redis.withPubSub(conn, ["foo9",], ["foo1*",], atomically))  #1489 (line in Coconut source)
    assert received_too == Redis.PMessage(b"foo1*", b"foo100", b"bar")  #1490 (line in Coconut source)
    waited = Redis.withPubSub(  #1491 (line in Coconut source)
        conn, ["foo9",], [], lambda fetch: timeout(50000, atomically(fetch)))  #1492 (line in Coconut source)
    assert unIO(waited) == nothing  #1494 (line in Coconut source)


# Clusters, and sentinels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_pub_sub)  #1483 (line in Coconut source)


def test_hash_slots() -> None:  #1500 (line in Coconut source)
    # (from the cluster specification)
    assert Redis.keyToSlot(b"123456789") == 0x31C3  #1502 (line in Coconut source)
    assert Redis.keyToSlot(b"{user1000}.following") == Redis.keyToSlot(  #1503 (line in Coconut source)
        b"{user1000}.followers")  #1504 (line in Coconut source)
    assert Redis.keyToSlot(b"foo{{bar}}zap") == Redis.keyToSlot(b"{bar")  #1506 (line in Coconut source)
    assert Redis.keyToSlot(b"foo{}{bar}") != Redis.keyToSlot(b"bar")  #1507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hash_slots)  #1500 (line in Coconut source)


def test_keys_for_request() -> None:  #1510 (line in Coconut source)
    infos = newInfoMap([  #1511 (line in Coconut source)
        CommandInfo(b"get", Required(2), [], 1, LastKeyPosition(1), 1),  #1512 (line in Coconut source)
        CommandInfo(b"mset", MinimumRequired(3), [], 1, UnlimitedKeys(0), 2),  #1513 (line in Coconut source)
        CommandInfo(b"blpop", MinimumRequired(3), [], 1, UnlimitedKeys(1), 1),  #1514 (line in Coconut source)
        CommandInfo(b"ping", MinimumRequired(1), [], 0, LastKeyPosition(0), 0)])  #1515 (line in Coconut source)
    keys = lambda line: keysForRequest(infos, line.encode().split())  #1517 (line in Coconut source)
    assert keys("GET a") == Just([b"a",])  #1518 (line in Coconut source)
    assert keys("mset a 1 b 2") == Just([b"a", b"b"])  #1519 (line in Coconut source)
    assert keys("BLPOP a b 5") == Just([b"a", b"b"])  #1520 (line in Coconut source)
    assert keys("PING") == Just([])  #1521 (line in Coconut source)
    assert keys("OBJECT encoding a") == Just([b"a",])  #1522 (line in Coconut source)
    assert keys("EVAL script 2 a b c") == Just([b"a", b"b"])  #1523 (line in Coconut source)
    assert keys("ZUNION 2 a b WEIGHTS 1 2") == Just([b"a", b"b"])  #1524 (line in Coconut source)
    assert keys("XREAD COUNT 2 STREAMS a b 0 0") == Just([b"a", b"b"])  #1525 (line in Coconut source)
    assert keys("XREADGROUP GROUP g c STREAMS a >") == Just([b"a",])  #1526 (line in Coconut source)
    assert keys("UNHEARD of") == nothing  #1527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys_for_request)  #1510 (line in Coconut source)


@pytest.fixture(scope="module")  #1530 (line in Coconut source)
def cluster(tmp_path_factory: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1531 (line in Coconut source)
    """Three nodes that have a third of the slots each."""  #1532 (line in Coconut source)
    if SERVER is None:  #1533 (line in Coconut source)
        pytest.skip("there's no redis-server")  #1534 (line in Coconut source)
    buses = [free_port() for _ in range(3)]  #1535 (line in Coconut source)
    servers = [  #1536 (line in Coconut source)
        Server(  #1537 (line in Coconut source)
            tmp_path_factory.mktemp("node"), "--cluster-enabled", "yes",  #1538 (line in Coconut source)
            "--cluster-port", str(bus)  #1539 (line in Coconut source)
        ) for bus in buses]  #1540 (line in Coconut source)
    with servers[0], servers[1], servers[2]:  #1542 (line in Coconut source)
        says = lambda server, *args: unIO(Redis.withConnect(  #1543 (line in Coconut source)
            server.info,  #1544 (line in Coconut source)
            lambda conn: Redis.runRedis(  #1545 (line in Coconut source)
                conn, Redis.sendRequest(Redis.Reply, ["CLUSTER", *args]))))  #1546 (line in Coconut source)
        for_each = lambda func: list(map(func, enumerate(servers)))  #1549 (line in Coconut source)
        if TYPE_CHECKING:  #1550 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(says(  #1550 (line in Coconut source)
                server, "ADDSLOTSRANGE", 5461 * i, 16383 if i == 2 else 5461 * (i + 1) - 1)) for  #1551 (line in Coconut source)
                [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1550 (line in Coconut source)
        else:  #1550 (line in Coconut source)
            @_coconut_tco  #1550 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1550 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1550 (line in Coconut source)
                if TYPE_CHECKING:  #1550 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #1550 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_sentinel  #1550 (line in Coconut source)
                    i = _coconut_sentinel  #1550 (line in Coconut source)
                    server = _coconut_sentinel  #1550 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1550 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1550 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1550 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1550 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #1550 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #1550 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1550 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_6[0]  #1550 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_6[1]  #1550 (line in Coconut source)
                if _coconut_match_kwargs:  #1550 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1550 (line in Coconut source)
                i = _coconut_match_set_name_i  #1550 (line in Coconut source)
                server = _coconut_match_set_name_server  #1550 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #1550 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, server))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1550 (line in Coconut source)
                return _coconut_tail_call_of(says)(  #1550 (line in Coconut source)
                    server, "ADDSLOTSRANGE", 5461 * i, 16383 if i == 2 else 5461 * (i + 1) - 1)  #1551 (line in Coconut source)

        for_each((((lambda _coconut_lambda_arg_0: ([(says(  #1550 (line in Coconut source)
            server, "ADDSLOTSRANGE", 5461 * i, 16383 if i == 2 else 5461 * (i + 1) - 1)) for  #1551 (line in Coconut source)
            [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #1550 (line in Coconut source)
        if TYPE_CHECKING:  #1553 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(says(server, "SET-CONFIG-EPOCH", i + 1)) for [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1553 (line in Coconut source)
        else:  #1553 (line in Coconut source)
            @_coconut_tco  #1553 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1553 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1553 (line in Coconut source)
                if TYPE_CHECKING:  #1553 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #1553 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_sentinel  #1553 (line in Coconut source)
                    i = _coconut_sentinel  #1553 (line in Coconut source)
                    server = _coconut_sentinel  #1553 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1553 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1553 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1553 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1553 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1553 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #1553 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1553 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_7[0]  #1553 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_7[1]  #1553 (line in Coconut source)
                if _coconut_match_kwargs:  #1553 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1553 (line in Coconut source)
                i = _coconut_match_set_name_i  #1553 (line in Coconut source)
                server = _coconut_match_set_name_server  #1553 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #1553 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, server))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1553 (line in Coconut source)
                return _coconut_tail_call_of(says)(server, "SET-CONFIG-EPOCH", i + 1)  #1553 (line in Coconut source)

        for_each((((lambda _coconut_lambda_arg_0: ([(says(server, "SET-CONFIG-EPOCH", i + 1)) for [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #1553 (line in Coconut source)
        if TYPE_CHECKING:  #1554 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(says(  #1554 (line in Coconut source)
                servers[0], "MEET", "127.0.0.1", server.port, buses[i])) for  #1555 (line in Coconut source)
                [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1554 (line in Coconut source)
        else:  #1554 (line in Coconut source)
            @_coconut_tco  #1554 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1554 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1554 (line in Coconut source)
                if TYPE_CHECKING:  #1554 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #1554 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_sentinel  #1554 (line in Coconut source)
                    i = _coconut_sentinel  #1554 (line in Coconut source)
                    server = _coconut_sentinel  #1554 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1554 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1554 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1554 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1554 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #1554 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #1554 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1554 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_8[0]  #1554 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_8[1]  #1554 (line in Coconut source)
                if _coconut_match_kwargs:  #1554 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1554 (line in Coconut source)
                i = _coconut_match_set_name_i  #1554 (line in Coconut source)
                server = _coconut_match_set_name_server  #1554 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #1554 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, server))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1554 (line in Coconut source)
                return _coconut_tail_call_of(says)(  #1554 (line in Coconut source)
                    servers[0], "MEET", "127.0.0.1", server.port, buses[i])  #1555 (line in Coconut source)

        for_each((((lambda _coconut_lambda_arg_0: ([(says(  #1554 (line in Coconut source)
            servers[0], "MEET", "127.0.0.1", server.port, buses[i])) for  #1555 (line in Coconut source)
            [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #1554 (line in Coconut source)
        ready = lambda: all(  #1557 (line in Coconut source)
            (b"cluster_state:ok" in info and b"cluster_known_nodes:3" in info for info in (  #1558 (line in Coconut source)
                says(server, "INFO").x.contents.x for server in servers)))  #1559 (line in Coconut source)
        deadline = time.monotonic() + 30  #1562 (line in Coconut source)
        while not ready() and time.monotonic() < deadline:  #1563 (line in Coconut source)
            time.sleep(0.05)  #1564 (line in Coconut source)
        yield servers  #1565 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(cluster)  #1530 (line in Coconut source)


@needs_server  #1568 (line in Coconut source)
def test_cluster(cluster: T.Any) -> None:  #1569 (line in Coconut source)
    conn = unIO(Redis.checkedConnectCluster(cluster[1].info))  #1570 (line in Coconut source)
    names = [f"key{i}" for i in range(50)]  #1571 (line in Coconut source)
    checked(conn, [  #1572 (line in Coconut source)
        (Redis.flushall, Redis.Ok()),  #1573 (line in Coconut source)
        *((Redis.set(name, name), Redis.Ok()) for name in names)])  #1574 (line in Coconut source)
    # (which are sent to all of the nodes together)
    assert run(conn, mapM(Redis.get, names)) == [  #1577 (line in Coconut source)
        Right(Just(name.encode())) for name in names]  #1578 (line in Coconut source)
    assert all(  #1580 (line in Coconut source)
        (unIO(  #1581 (line in Coconut source)
            Redis.withConnect(server.info, lambda one: Redis.runRedis(one, Redis.dbsize))  #1582 (line in Coconut source)
        ).x > 0  #1583 (line in Coconut source)
        for server in cluster))  #1584 (line in Coconut source)
    checked(conn, [  #1586 (line in Coconut source)
        (Redis.mset([("{same}a", "1"), ("{same}b", "2")]), Redis.Ok()),  #1587 (line in Coconut source)
        (Redis.mget(["{same}a", "{same}b"]), [Just(b"1"), Just(b"2")]),  #1588 (line in Coconut source)
        (Redis.eval(int, "return redis.call('INCR', KEYS[1])", ["{same}a",], []), 2)])  #1589 (line in Coconut source)
    assert (  #1591 (line in Coconut source)
        (isinstance)(raised(lambda: run(conn, Redis.mget(["a", "b"]))), CrossSlotException))  #1592 (line in Coconut source)
    assert (isinstance)(raised(  #1594 (line in Coconut source)
        lambda: run(conn, Redis.sendRequest(bytes, ["UNHEARD", "of"]))),  #1595 (line in Coconut source)
        UnsupportedClusterCommandException)  #1596 (line in Coconut source)

    @do  #1598 (line in Coconut source)
    async def both() -> Redis.RedisTx[T.Any]:  #1599 (line in Coconut source)
        first = await Redis.incr("{same}a")  #1600 (line in Coconut source)
        second = await Redis.incr("{same}b")  #1601 (line in Coconut source)
        return pure(liftA2((_coconut_comma_op), first, second))  #1602 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #1598 (line in Coconut source)


    assert run(conn, Redis.multiExec(both())) == Redis.TxSuccess((3, 3))  #1604 (line in Coconut source)
    unIO(Redis.disconnect(conn))  #1605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cluster)  #1568 (line in Coconut source)


@needs_server  #1608 (line in Coconut source)
def test_moved_slot(cluster: T.Any) -> None:  #1609 (line in Coconut source)
    """A slot that's given to another node, while a connection remembers the old one."""  #1610 (line in Coconut source)
    conn = unIO(Redis.connectCluster(cluster[0].info))  #1611 (line in Coconut source)
    slot = Redis.keyToSlot(b"moving")  #1612 (line in Coconut source)
    old, new = cluster[slot // 5461], cluster[(slot // 5461 + 1) % 3]  #1613 (line in Coconut source)
    ask = lambda server, redis: unIO(  #1614 (line in Coconut source)
        Redis.withConnect(server.info, lambda one: Redis.runRedis(one, redis)))  #1615 (line in Coconut source)
    id_of = lambda server: ask(server, Redis.sendRequest(bytes, ["CLUSTER", "MYID"])).x  #1617 (line in Coconut source)
    checked(conn, [(Redis.set("moving", "1"), Redis.Ok()),])  #1618 (line in Coconut source)

    # while it moves, new keys are already at the new node
    assert ask(new, Redis.clusterSetSlotImporting(slot, id_of(old))) == Right(Redis.Ok())  #1621 (line in Coconut source)
    assert ask(old, Redis.clusterSetSlotMigrating(slot, id_of(new))) == Right(Redis.Ok())  #1622 (line in Coconut source)
    checked(conn, [  #1623 (line in Coconut source)
        (Redis.get("moving"), Just(b"1")),  #1624 (line in Coconut source)
        (Redis.set("{moving}new", "2"), Redis.Ok()),  #1625 (line in Coconut source)
        (Redis.get("{moving}new"), Just(b"2"))])  #1626 (line in Coconut source)
    assert (  #1628 (line in Coconut source)
        ask(old, Redis.migrate("127.0.0.1", str(new.port), "moving", 0, 1000))  #1629 (line in Coconut source)
        == Right(Redis.Ok()))  #1630 (line in Coconut source)
    checked(conn, [(Redis.get("moving"), Just(b"1")),])  #1632 (line in Coconut source)

    # and then the slot is
    each_told = [  #1635 (line in Coconut source)
        ask(server, Redis.clusterSetSlotNode(slot, id_of(new))) for server in (new, old)]  #1636 (line in Coconut source)
    assert each_told == [Right(Redis.Ok()),] * 2  #1638 (line in Coconut source)
    checked(conn, [  #1639 (line in Coconut source)
        (Redis.get("moving"), Just(b"1")),  #1640 (line in Coconut source)
        (Redis.incr("moving"), 2),  #1641 (line in Coconut source)
        (Redis.mget(["moving", "{moving}new"]), [Just(b"2"), Just(b"2")])])  #1642 (line in Coconut source)
    unIO(Redis.disconnect(conn))  #1644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_moved_slot)  #1608 (line in Coconut source)


@needs_server  #1647 (line in Coconut source)
def test_not_a_cluster(server: T.Any) -> None:  #1648 (line in Coconut source)
    assert (  #1649 (line in Coconut source)
        (isinstance)(  #1651 (line in Coconut source)
        raised(lambda: unIO(Redis.connectCluster(server.info))),  #1650 (line in Coconut source)
        Redis.ClusterConnectError))  #1651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_not_a_cluster)  #1647 (line in Coconut source)


@needs_server  #1655 (line in Coconut source)
def test_sentinel(tmp_path: T.Any) -> None:  #1656 (line in Coconut source)
    """A sentinel that makes the replica the master when the old one is gone."""  #1657 (line in Coconut source)
    with Server(tmp_path) as old, Server(  #1658 (line in Coconut source)
        tmp_path,  #1659 (line in Coconut source)
        "--replicaof",  #1660 (line in Coconut source)
        "127.0.0.1",  #1661 (line in Coconut source)
        str(old.port),  #1662 (line in Coconut source)
        "--dbfilename",  #1663 (line in Coconut source)
        "replica.rdb"  #1664 (line in Coconut source)
        ) as new:  #1665 (line in Coconut source)
        config = tmp_path / "sentinel.conf"  #1666 (line in Coconut source)
        config.write_text(f"""
            sentinel monitor main 127.0.0.1 {old.port} 1
            sentinel down-after-milliseconds main 300
            sentinel failover-timeout main 2000
        """)  #1671 (line in Coconut source)
        with Server(tmp_path, "--sentinel", config=str(config)) as sentinel:  #1672 (line in Coconut source)
            address = ("127.0.0.1", sentinel.port)  #1673 (line in Coconut source)
            nowhere = ("127.0.0.1", free_port())  #1674 (line in Coconut source)
            conn = unIO(  #1675 (line in Coconut source)
                Sentinel.connect(  #1676 (line in Coconut source)
                    Sentinel.SentinelConnectInfo([nowhere, address], "main")))  #1677 (line in Coconut source)
            says = lambda redis: unIO(Sentinel.runRedis(conn, redis))  #1680 (line in Coconut source)
            assert says(Redis.set("key", "value")) == Right(Redis.Ok())  #1681 (line in Coconut source)
            assert (isinstance)(raised(lambda: unIO(Sentinel.connect(  #1682 (line in Coconut source)
                Sentinel.SentinelConnectInfo([nowhere, address], "other")))),  #1683 (line in Coconut source)
                Sentinel.NoSentinels)  #1684 (line in Coconut source)
            _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Redis.Reply]  #1685 (line in Coconut source)
            known = lambda: unIO(Redis.withConnect(sentinel.info, lambda one: Redis.runRedis(  #1685 (line in Coconut source)
                one,  #1686 (line in Coconut source)
                Redis.sendRequest(_coconut.Annotated['_coconut.typing.Sequence[Redis.Reply]', _coconut_type_expr_1], ["SENTINEL", "replicas", "main"])  #1687 (line in Coconut source)
                ))).x  #1688 (line in Coconut source)
            deadline = time.monotonic() + 60  #1689 (line in Coconut source)
            while not known() and time.monotonic() < deadline:  #1690 (line in Coconut source)
                time.sleep(0.05)  #1691 (line in Coconut source)
            old.process.kill()  #1692 (line in Coconut source)
            set_again = lambda: raised(lambda: says(Redis.set("key", "again"))) is None and (  #1693 (line in Coconut source)
                says(Redis.set("key", "again")) == Right(Redis.Ok()))  #1694 (line in Coconut source)
            while not set_again() and time.monotonic() < deadline:  #1696 (line in Coconut source)
                time.sleep(0.1)  #1697 (line in Coconut source)
            assert says(Redis.get("key")) == Right(Just(b"again"))  #1698 (line in Coconut source)
            assert unIO(Redis.withConnect(  #1699 (line in Coconut source)
                new.info, lambda one: Redis.runRedis(one, Redis.get("key"))  #1700 (line in Coconut source)
                )) == Right(Just(b"again"))  #1701 (line in Coconut source)


# Commands that only newer servers have (or ones with modules), by what's sent to
# them, and how their replies are read:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sentinel)  #1655 (line in Coconut source)


class Pretended(_coconut.NamedTuple("Pretended", [("replies", '_coconut.typing.Sequence[Redis.Reply]'), ("sent", 'T.List[str]')])):  #1708 (line in Coconut source)
    """A connection to a server that always says the same."""  #1709 (line in Coconut source)
    __slots__ = ()  #1708 (line in Coconut source)
    _coconut_is_data = True  #1708 (line in Coconut source)
    __match_args__ = ('replies', 'sent')  #1708 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1708 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1708 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1708 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1708 (line in Coconut source)
    def __eq__(self, other):  #1708 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1708 (line in Coconut source)
    def __hash__(self):  #1708 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1708 (line in Coconut source)
    if not TYPE_CHECKING:  #1708 (line in Coconut source)
        replies: _coconut.typing.Sequence[Redis.Reply]  #1708 (line in Coconut source)
        sent: T.List[str]  #1708 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1708 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1708 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1708 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1708 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1708 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replies, sent,) = _coconut.data_field_getters(2)  #1708 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1708 (line in Coconut source)

    @property  #1710 (line in Coconut source)
    def hooks(self) -> Redis.Hooks:  #1711 (line in Coconut source)
        return Redis.defaultHooks  #1711 (line in Coconut source)


    def exchange(self, requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> T.List[Redis.Reply]:  #1713 (line in Coconut source)
        self.sent.extend((b" ".join(request).decode() for request in requests))  #1714 (line in Coconut source)
        return list(self.replies)  #1715 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replies', 'sent'))  #1715 (line in Coconut source)

def told(redis: T.Any, reply: Redis.Reply=Redis.Error(b"")) -> (_coconut.typing.Tuple[str, T.Any]):  #1718 (line in Coconut source)
    """What a command sends, and its result for a reply."""  #1719 (line in Coconut source)
    server = Pretended([reply,], [])  #1720 (line in Coconut source)
    result = unIO(runRedisInternal(T.cast(T.Any, server), redis))  #1721 (line in Coconut source)
    return (server.sent[0], result)  #1722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(told)  #1718 (line in Coconut source)


@_coconut_tco  #1725 (line in Coconut source)
def bulks(*args: T.Any) -> Redis.Reply:  #1725 (line in Coconut source)
    return _coconut_tail_call_of(Redis.MultiBulk)(Just([  #1725 (line in Coconut source)
        Redis.Integer(arg) if (isinstance)(arg, int)  #1726 (line in Coconut source)
        else Redis.Bulk(Just(arg.encode())) if (isinstance)(arg, str)  #1727 (line in Coconut source)
        else arg for arg in args]))  #1728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bulks)  #1725 (line in Coconut source)


def test_search_commands() -> None:  #1732 (line in Coconut source)
    fields = [  #1733 (line in Coconut source)
        Redis.FTCreateTextField(  #1734 (line in Coconut source)
            Redis.FTFieldName("title"),  #1735 (line in Coconut source)
            Redis.defaultFTTextFieldOpts._replace(ftTextFieldWeight=Just(5.0))),  #1736 (line in Coconut source)
        Redis.FTCreateTagField(  #1738 (line in Coconut source)
            Redis.FTFieldNameAs("$.tag", "tag"), Redis.defaultFTTagFieldOpts)]  #1739 (line in Coconut source)
    create = Redis.ftCreateOpts("idx", fields, Redis.defaultFTCreateOpts._replace(  #1742 (line in Coconut source)
        ftCreateOn=Just(Redis.FTOnHash()),  #1743 (line in Coconut source)
        ftCreatePrefixes=["doc:",],  #1744 (line in Coconut source)
        ftCreateStopwords=Just([])))  #1745 (line in Coconut source)
    assert told(create, Redis.SingleLine(b"OK")) == (  #1747 (line in Coconut source)
        "FT.CREATE idx ON HASH PREFIX 1 doc: STOPWORDS 0 SCHEMA title TEXT WEIGHT 5.0 $.tag AS tag TAG",  #1748 (line in Coconut source)
        Right(Redis.Ok()))  #1749 (line in Coconut source)
    search = Redis.ftSearchOpts("idx", "hello", Redis.defaultFTSearchOpts._replace(  #1751 (line in Coconut source)
        ftSearchReturnFields=[  #1752 (line in Coconut source)
            Redis.FTReturnFieldNamed("title"), Redis.FTReturnFieldAs("$.a", "b")],  #1753 (line in Coconut source)
        ftSearchLimit=Just((0, 10)),  #1755 (line in Coconut source)
        ftSearchParams=[("x", "1"), ("y", "2")]))  #1756 (line in Coconut source)
    assert told(search)[0] == (  #1758 (line in Coconut source)
        "FT.SEARCH idx hello RETURN 4 title $.a AS b LIMIT 0 10 PARAMS 4 x 1 y 2")  #1759 (line in Coconut source)
    aggregate = Redis.ftAggregateOpts("idx", "*", Redis.defaultFTAggregateOpts._replace(  #1761 (line in Coconut source)
        ftAggregateSortBy=Just(([  #1762 (line in Coconut source)
                Redis.FTSortProperty("@a", Just(Redis.Desc())),  #1764 (line in Coconut source)
                Redis.FTSortProperty("@b", nothing)],  #1765 (line in Coconut source)
            Just(5)))))  #1767 (line in Coconut source)
    assert told(aggregate)[0] == "FT.AGGREGATE idx * SORTBY 3 @a DESC @b MAX 5"  #1770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_search_commands)  #1732 (line in Coconut source)


def test_time_series_commands() -> None:  #1773 (line in Coconut source)
    opts = Redis.defaultTsRangeOpts._replace(tsRangeFilterByValue=Just((1.0, 2.0)))  #1774 (line in Coconut source)
    assert told(Redis.tsRangeOpts("key", "-", "+", opts))[0] == (  #1775 (line in Coconut source)
        "TS.RANGE key - + FILTER_BY_VALUE 1.0 2.0")  #1776 (line in Coconut source)
    assert (  #1778 (line in Coconut source)
        encode(Redis.TsAggregators([Redis.TsAggMin(), Redis.TsAggMax()])) == b"min,max")  #1779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time_series_commands)  #1773 (line in Coconut source)


def test_newer_commands() -> None:  #1783 (line in Coconut source)
    assert told(Redis.zrevrankWithScore("key", "x"), bulks(3, "2.5")) == (  #1784 (line in Coconut source)
        "ZREVRANK key x WITHSCORE", Right(Just((3, 2.5))))  #1785 (line in Coconut source)
    assert told(Redis.clusterSetSlotStable(7))[0] == "CLUSTER SETSLOT 7 STABLE"  #1787 (line in Coconut source)
    assert told(Redis.blpopFloat(["a", "b"], 0.5))[0] == "BLPOP a b 0.5"  #1788 (line in Coconut source)
    stats = Redis.clusterSlotStatsSlotsRange(0, 1)  #1789 (line in Coconut source)
    metrics = bulks(  #1790 (line in Coconut source)
        "key-count", 2, "cpu-usec", 5, "network-bytes-in", 6, "network-bytes-out", 7)  #1791 (line in Coconut source)
    asked, found = told(stats, bulks(bulks(0, metrics)))  #1793 (line in Coconut source)
    assert asked == "CLUSTER SLOT-STATS SLOTSRANGE 0 1", TYPE_CHECKING or _coconut_assert_msg('asked == "CLUSTER SLOT-STATS SLOTSRANGE 0 1"', 'asked', asked)  #1794 (line in Coconut source)
    assert "KeyCount=Just(x=2)" in repr(found) and (isinstance)(found, Right)  #1795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newer_commands)  #1783 (line in Coconut source)


def test_rate_limit_backend(conn: Redis.Connection) -> None:  #1798 (line in Coconut source)
    backend = redisBackend(conn)  #1799 (line in Coconut source)
    assert unIO(backend.backendGetUsage("limited")) == 0  #1800 (line in Coconut source)
    assert unIO(backend.backendIncAndGetUsage("limited", 2)) == 2  #1801 (line in Coconut source)
    assert unIO(backend.backendIncAndGetUsage("limited", 1)) == 3  #1802 (line in Coconut source)
    unIO(backend.backendExpireIn("limited", 100))  #1803 (line in Coconut source)
    assert unIO(backend.backendGetUsage("limited")) == 3  #1804 (line in Coconut source)
    assert run(conn, Redis.ttl("limited")) == Right(100)  #1805 (line in Coconut source)
    run(conn, Redis.set("limited", "x"))  #1806 (line in Coconut source)
    assert (  #1807 (line in Coconut source)
        (isinstance)(  #1809 (line in Coconut source)
        raised(lambda: unIO(backend.backendIncAndGetUsage("limited", 1))),  #1808 (line in Coconut source)
        BackendError))  #1809 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rate_limit_backend)  #1798 (line in Coconut source)
