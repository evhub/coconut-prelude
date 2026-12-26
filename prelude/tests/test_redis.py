#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc38933d5

# Compiled with Coconut version 3.4.0-post_dev75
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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
import prelude.Database.Redis as Redis  #55 (line in Coconut source)
import prelude.Database.Redis.Sentinel as Sentinel  #56 (line in Coconut source)

SERVER = shutil.which("redis-server")  #58 (line in Coconut source)

needs_server = pytest.mark.skipif(SERVER is None, reason="there's no redis-server")  #60 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    Pairs = _coconut.TypeAliasType("Pairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    Pairs = _coconut_type_alias('Pairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #62 (line in Coconut source)



def free_port() -> int:  #65 (line in Coconut source)
    with socket.socket() as sock:  #66 (line in Coconut source)
        sock.bind(("127.0.0.1", 0))  #67 (line in Coconut source)
        return sock.getsockname()[1]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(free_port)  #65 (line in Coconut source)


def answers(port: int) -> bool:  #71 (line in Coconut source)
    with suppress(OSError):  #72 (line in Coconut source)
        socket.create_connection(("127.0.0.1", port), 1).close()  #73 (line in Coconut source)
        return True  #74 (line in Coconut source)
    return False  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answers)  #71 (line in Coconut source)


class Server():  #78 (line in Coconut source)
    """A redis-server on a free port, while a with block runs."""  #79 (line in Coconut source)

    def __init__(self, folder: T.Any, *args: str, config: _coconut.typing.Optional[str]=None) -> None:  #81 (line in Coconut source)
        self.port = free_port()  # NOQA (which server this is)  #82 (line in Coconut source)
        self.info = Redis.defaultConnectInfo._replace(connectAddr=Redis.ConnectAddrHostPort("127.0.0.1", self.port))  # NOQA (which server this is)  #83 (line in Coconut source)
        self.process = subprocess.Popen([SERVER or "", *([config,] if config else []), "--port", str(self.port), "--dir", str(folder), *([] if config else ["--save", "", "--enable-debug-command", "yes"]), *args], stdout=subprocess.DEVNULL)  # NOQA (which server this is)  #86 (line in Coconut source)


    def __enter__(self) -> T.Any:  #94 (line in Coconut source)
        deadline = time.monotonic() + 20  #95 (line in Coconut source)
        while not answers(self.port) and time.monotonic() < deadline:  #96 (line in Coconut source)
            time.sleep(0.02)  #97 (line in Coconut source)
        return self  #98 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #100 (line in Coconut source)
        self.process.terminate()  #101 (line in Coconut source)
        self.process.wait()  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #102 (line in Coconut source)

@pytest.fixture(scope="module")  #105 (line in Coconut source)
def server(tmp_path_factory: T.Any) -> _coconut.typing.Iterable[T.Any]:  #106 (line in Coconut source)
    if SERVER is None:  #107 (line in Coconut source)
        pytest.skip("there's no redis-server")  #108 (line in Coconut source)
    with Server(tmp_path_factory.mktemp("redis")) as running:  #109 (line in Coconut source)
        yield running  #110 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(server)  #105 (line in Coconut source)


@pytest.fixture  #113 (line in Coconut source)
def conn(server: T.Any) -> _coconut.typing.Iterable[T.Any]:  #114 (line in Coconut source)
    opened = unIO(Redis.checkedConnect(server.info))  #115 (line in Coconut source)
    unIO(Redis.runRedis(opened, Redis.flushall))  #116 (line in Coconut source)
    yield opened  #117 (line in Coconut source)
    unIO(Redis.disconnect(opened))  #118 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(conn)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def run(  #121 (line in Coconut source)
    conn: Redis.Connection,  #122 (line in Coconut source)
    redis: T.Any  #123 (line in Coconut source)
    ) -> T.Any:  #124 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Redis.runRedis(conn, redis))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #121 (line in Coconut source)


def okay(_: T.Any) -> bool:  #127 (line in Coconut source)
    return True  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(okay)  #127 (line in Coconut source)


def checked(conn: Redis.Connection, pairs: Pairs) -> None:  #130 (line in Coconut source)
    """Run commands one after the other, and compare what they say with what's expected."""  #131 (line in Coconut source)
    results = run(conn, mapM((_coconut.operator.itemgetter((0))), pairs))  #132 (line in Coconut source)
    assert [  #133 (line in Coconut source)
        "?" if callable(expected) and result and expected(result.x) else result  #134 (line in Coconut source)
        for result, (_, expected) in zip(results, pairs)  #135 (line in Coconut source)
        ] == ["?" if callable(expected) else Right(expected) for _, expected in pairs]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked)  #130 (line in Coconut source)


@needs_server  #139 (line in Coconut source)
@_coconut_tco  #140 (line in Coconut source)
def test_copy(conn: Redis.Connection) -> None:  #140 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #140 (line in Coconut source)
        (Redis.set("dolly", "sheep"), Redis.Ok()),  #141 (line in Coconut source)
        (Redis.copy("dolly", "clone"), True),  #142 (line in Coconut source)
        (Redis.get("clone"), Just(b"sheep")),  #143 (line in Coconut source)
        (Redis.copy("dolly", "clone"), False), (  #144 (line in Coconut source)
            Redis.copyOpts(  #146 (line in Coconut source)
                "dolly", "clone", Redis.defaultCopyOpts._replace(copyReplace=True)),  #147 (line in Coconut source)
            True)])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_copy)  #139 (line in Coconut source)


@needs_server  #154 (line in Coconut source)
@_coconut_tco  #155 (line in Coconut source)
def test_keys_noncluster(conn: Redis.Connection) -> None:  #155 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #155 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #156 (line in Coconut source)
        (Redis.keys("*"), [b"key",]),  #157 (line in Coconut source)
        (Redis.randomkey, Just(b"key")),  #158 (line in Coconut source)
        (Redis.move("key", 13), True),  #159 (line in Coconut source)
        (Redis.select(13), Redis.Ok()),  #160 (line in Coconut source)
        (Redis.get("key"), Just(b"value")),  #161 (line in Coconut source)
        (Redis.select(0), Redis.Ok())])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys_noncluster)  #154 (line in Coconut source)


@needs_server  #166 (line in Coconut source)
@_coconut_tco  #167 (line in Coconut source)
def test_object(conn: Redis.Connection) -> None:  #167 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #167 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #168 (line in Coconut source)
        (Redis.objectRefcount("key"), 1),  #169 (line in Coconut source)
        (Redis.objectEncoding("key"), okay),  #170 (line in Coconut source)
        (Redis.objectIdletime("key"), 0)])  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_object)  #166 (line in Coconut source)


@needs_server  #175 (line in Coconut source)
@_coconut_tco  #176 (line in Coconut source)
def test_strings(conn: Redis.Connection) -> None:  #176 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #176 (line in Coconut source)
        (Redis.setnx("key", "value"), True),  #177 (line in Coconut source)
        (Redis.getset("key", "hello"), Just(b"value")),  #178 (line in Coconut source)
        (Redis.append("key", "world"), 10),  #179 (line in Coconut source)
        (Redis.strlen("key"), 10),  #180 (line in Coconut source)
        (Redis.setrange("key", 0, "hello"), 10),  #181 (line in Coconut source)
        (Redis.getrange("key", 0, 4), b"hello"),  #182 (line in Coconut source)
        (Redis.substr("key", 0, 4), b"hello"),  #183 (line in Coconut source)
        (Redis.mset([("{same}k1", "v1"), ("{same}k2", "v2")]), Redis.Ok()),  #184 (line in Coconut source)
        (Redis.msetnx([("{same}k1", "v1"), ("{same}k2", "v2")]), False),  #185 (line in Coconut source)
        (Redis.mget(["key",]), [Just(b"helloworld"),]),  #186 (line in Coconut source)
        (Redis.setex("key", 1, "42"), Redis.Ok()),  #187 (line in Coconut source)
        (Redis.psetex("key", 1000, "42"), Redis.Ok()),  #188 (line in Coconut source)
        (Redis.decr("key"), 41),  #189 (line in Coconut source)
        (Redis.decrby("key", 1), 40),  #190 (line in Coconut source)
        (Redis.incr("key"), 41),  #191 (line in Coconut source)
        (Redis.incrby("key", 1), 42),  #192 (line in Coconut source)
        (Redis.incrbyfloat("key", 1), 43),  #193 (line in Coconut source)
        (Redis.del_(["key",]), 1),  #194 (line in Coconut source)
        (Redis.setbit("key", 42, "1"), 0),  #195 (line in Coconut source)
        (Redis.getbit("key", 42), 1),  #196 (line in Coconut source)
        (Redis.bitcount("key"), 1),  #197 (line in Coconut source)
        (Redis.bitcountRange("key", 0, -1), 1)])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #175 (line in Coconut source)


@needs_server  #202 (line in Coconut source)
@_coconut_tco  #203 (line in Coconut source)
def test_bitops(conn: Redis.Connection) -> None:  #203 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #203 (line in Coconut source)
        (Redis.set("{same}k1", "a"), Redis.Ok()),  #204 (line in Coconut source)
        (Redis.set("{same}k2", "b"), Redis.Ok()),  #205 (line in Coconut source)
        (Redis.bitopAnd("{same}k3", ["{same}k1", "{same}k2"]), 1),  #206 (line in Coconut source)
        (Redis.bitopOr("{same}k3", ["{same}k1", "{same}k2"]), 1),  #207 (line in Coconut source)
        (Redis.bitopXor("{same}k3", ["{same}k1", "{same}k2"]), 1),  #208 (line in Coconut source)
        (Redis.bitopNot("{same}k3", "{same}k1"), 1)])  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bitops)  #202 (line in Coconut source)


@needs_server  #213 (line in Coconut source)
@_coconut_tco  #214 (line in Coconut source)
def test_lists(conn: Redis.Connection) -> None:  #214 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #214 (line in Coconut source)
        (Redis.lpushx("notAKey", ["-",]), 0),  #215 (line in Coconut source)
        (Redis.rpushx("notAKey", ["-",]), 0),  #216 (line in Coconut source)
        (Redis.lpush("key", ["value",]), 1),  #217 (line in Coconut source)
        (Redis.lpop("key"), Just(b"value")),  #218 (line in Coconut source)
        (Redis.rpush("key", ["value",]), 1),  #219 (line in Coconut source)
        (Redis.rpop("key"), Just(b"value")),  #220 (line in Coconut source)
        (Redis.rpush("key", ["v2",]), 1),  #221 (line in Coconut source)
        (Redis.linsertBefore("key", "v2", "v1"), 2),  #222 (line in Coconut source)
        (Redis.linsertAfter("key", "v2", "v3"), 3),  #223 (line in Coconut source)
        (Redis.lindex("key", 0), Just(b"v1")),  #224 (line in Coconut source)
        (Redis.lrange("key", 0, -1), [b"v1", b"v2", b"v3"]),  #225 (line in Coconut source)
        (Redis.lset("key", 1, "v2"), Redis.Ok()),  #226 (line in Coconut source)
        (Redis.lrem("key", 0, "v2"), 1),  #227 (line in Coconut source)
        (Redis.llen("key"), 2),  #228 (line in Coconut source)
        (Redis.ltrim("key", 0, 1), Redis.Ok()),  #229 (line in Coconut source)
        (Redis.del_(["key",]), okay),  #230 (line in Coconut source)
        (Redis.lpush("key", ["value3", "value2", "value1"]), 3),  #231 (line in Coconut source)
        (Redis.lpopCount("key", 2), [b"value1", b"value2"]),  #232 (line in Coconut source)
        (Redis.lpush("key", ["value2", "value1"]), 3),  #233 (line in Coconut source)
        (Redis.rpopCount("key", 2), [b"value3", b"value2"]),  #234 (line in Coconut source)
        (Redis.del_(["key",]), okay),  #235 (line in Coconut source)
        (Redis.lpush("key", ["value3", "value2", "value1"]), 3),  #236 (line in Coconut source)
        (Redis.lpopCount("key", 4), [b"value1", b"value2", b"value3"]),  #237 (line in Coconut source)
        (Redis.del_(["key",]), okay)])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #213 (line in Coconut source)


@needs_server  #242 (line in Coconut source)
@_coconut_tco  #243 (line in Coconut source)
def test_list_commands(conn: Redis.Connection) -> None:  #243 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #243 (line in Coconut source)
        (Redis.rpush("mylist", ["a", "b", "c", "d", "1", "2", "3", "4", "3", "3", "3"]), 11),  #244 (line in Coconut source)
        (Redis.lpos("mylist", "3"), Just(6)),  #245 (line in Coconut source)
        (Redis.lposCount("mylist", "3", 0), [6, 8, 9, 10]), (  #246 (line in Coconut source)
            Redis.lposOpts("mylist", "3", Redis.defaultLPosOpts._replace(lposRank=Just(2))),  #248 (line in Coconut source)
            Just(8)),  #249 (line in Coconut source)
        (Redis.rpush("{same}src", ["one", "two", "three"]), 3), (  #251 (line in Coconut source)
            Redis.lmove("{same}src", "{same}dst", Redis.ListLeft(), Redis.ListRight()),  #253 (line in Coconut source)
            Just(b"one")),  #254 (line in Coconut source)
        (Redis.lrange("{same}src", 0, -1), [b"two", b"three"]),  #256 (line in Coconut source)
        (Redis.lrange("{same}dst", 0, -1), [b"one",]),  #257 (line in Coconut source)
        (Redis.rpush("{same}src2", ["one", "two", "three"]), 3), (  #258 (line in Coconut source)
            Redis.blmove("{same}src2", "{same}dst2", Redis.ListRight(), Redis.ListLeft(), 1),  #260 (line in Coconut source)
            Just(b"three")),  #261 (line in Coconut source)
        (Redis.lrange("{same}src2", 0, -1), [b"one", b"two"]),  #263 (line in Coconut source)
        (Redis.lrange("{same}dst2", 0, -1), [b"three",])])  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_commands)  #242 (line in Coconut source)


@needs_server  #268 (line in Coconut source)
@_coconut_tco  #269 (line in Coconut source)
def test_bpop(conn: Redis.Connection) -> None:  #269 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #269 (line in Coconut source)
        (Redis.lpush("{same}key", ["v3", "v2", "v1"]), 3),  #270 (line in Coconut source)
        (Redis.blpop(["{same}key",], 1), Just((b"{same}key", b"v1"))),  #271 (line in Coconut source)
        (Redis.brpop(["{same}key",], 1), Just((b"{same}key", b"v3"))),  #272 (line in Coconut source)
        (Redis.rpush("{same}k1", ["v1", "v2"]), 2),  #273 (line in Coconut source)
        (Redis.brpoplpush("{same}k1", "{same}k2", 1), Just(b"v2")),  #274 (line in Coconut source)
        (Redis.rpoplpush("{same}k1", "{same}k2"), Just(b"v1"))])  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bpop)  #268 (line in Coconut source)


@needs_server  #279 (line in Coconut source)
@_coconut_tco  #280 (line in Coconut source)
def test_smismember(conn: Redis.Connection) -> None:  #280 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #280 (line in Coconut source)
        (Redis.sadd("myset", ["one",]), 1),  #281 (line in Coconut source)
        (Redis.smismember("myset", ["one", "notamember"]), [True, False])])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smismember)  #279 (line in Coconut source)


@needs_server  #286 (line in Coconut source)
@_coconut_tco  #287 (line in Coconut source)
def test_set_algebra(conn: Redis.Connection) -> None:  #287 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #287 (line in Coconut source)
        (Redis.sadd("{same}s1", ["member",]), 1),  #288 (line in Coconut source)
        (Redis.sdiff(["{same}s1", "{same}s2"]), [b"member",]),  #289 (line in Coconut source)
        (Redis.sunion(["{same}s1", "{same}s2"]), [b"member",]),  #290 (line in Coconut source)
        (Redis.sinter(["{same}s1", "{same}s2"]), []),  #291 (line in Coconut source)
        (Redis.sdiffstore("{same}s3", ["{same}s1", "{same}s2"]), 1),  #292 (line in Coconut source)
        (Redis.sunionstore("{same}s3", ["{same}s1", "{same}s2"]), 1),  #293 (line in Coconut source)
        (Redis.sinterstore("{same}s3", ["{same}s1", "{same}s2"]), 0)])  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_algebra)  #286 (line in Coconut source)


@needs_server  #298 (line in Coconut source)
@_coconut_tco  #299 (line in Coconut source)
def test_zsets(conn: Redis.Connection) -> None:  #299 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #299 (line in Coconut source)
        (Redis.zadd("key", [(1, "v1"), (2, "v2"), (40, "v3")]), 3),  #300 (line in Coconut source)
        (Redis.zcard("key"), 3),  #301 (line in Coconut source)
        (Redis.zscore("key", "v3"), Just(40)),  #302 (line in Coconut source)
        (Redis.zincrby("key", 2, "v3"), 42),  #303 (line in Coconut source)
        (Redis.zrank("key", "v1"), Just(0)),  #304 (line in Coconut source)
        (Redis.zrevrank("key", "v1"), Just(2)),  #305 (line in Coconut source)
        (Redis.zcount("key", 10, 100), 1),  #306 (line in Coconut source)
        (Redis.zrange("key", 0, 1), [b"v1", b"v2"]),  #307 (line in Coconut source)
        (Redis.zrevrange("key", 0, 1), [b"v3", b"v2"]),  #308 (line in Coconut source)
        (Redis.zrangeWithscores("key", 0, 1), [(b"v1", 1), (b"v2", 2)]),  #309 (line in Coconut source)
        (Redis.zrevrangeWithscores("key", 0, 1), [(b"v3", 42), (b"v2", 2)]),  #310 (line in Coconut source)
        (Redis.zrangebyscore("key", 0.5, 1.5), [b"v1",]),  #311 (line in Coconut source)
        (Redis.zrangebyscoreWithscores("key", 0.5, 1.5), [(b"v1", 1),]), (  #312 (line in Coconut source)
            Redis.zrangebyscoreWithscores("key", -Redis.inf, Redis.inf),  #314 (line in Coconut source)
            [(b"v1", 1.0), (b"v2", 2.0), (b"v3", 42.0)]),  #315 (line in Coconut source)
        (Redis.zrangebyscoreLimit("key", 0.5, 2.5, 0, 1), [b"v1",]),  #317 (line in Coconut source)
        (Redis.zrangebyscoreWithscoresLimit("key", 0.5, 2.5, 0, 1), [(b"v1", 1),]),  #318 (line in Coconut source)
        (Redis.zrevrangebyscore("key", 1.5, 0.5), [b"v1",]),  #319 (line in Coconut source)
        (Redis.zrevrangebyscoreWithscores("key", 1.5, 0.5), [(b"v1", 1),]),  #320 (line in Coconut source)
        (Redis.zrevrangebyscoreLimit("key", 2.5, 0.5, 0, 1), [b"v2",]),  #321 (line in Coconut source)
        (Redis.zrevrangebyscoreWithscoresLimit("key", 2.5, 0.5, 0, 1), [(b"v2", 2),]),  #322 (line in Coconut source)
        (Redis.zrem("key", ["v2",]), 1),  #323 (line in Coconut source)
        (Redis.zremrangebyscore("key", 10, 100), 1),  #324 (line in Coconut source)
        (Redis.zremrangebyrank("key", 0, 0), 1)])  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zsets)  #298 (line in Coconut source)


@needs_server  #329 (line in Coconut source)
@_coconut_tco  #330 (line in Coconut source)
def test_zstore(conn: Redis.Connection) -> None:  #330 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #330 (line in Coconut source)
        (Redis.zadd("{same}k1", [(1, "v1"), (2, "v2")]), okay),  #331 (line in Coconut source)
        (Redis.zadd("{same}k2", [(2, "v2"), (3, "v3")]), okay),  #332 (line in Coconut source)
        (Redis.zinterstore("{same}newkey", ["{same}k1", "{same}k2"], Redis.Sum()), 1), (  #333 (line in Coconut source)
            Redis.zinterstoreWeights(  #335 (line in Coconut source)
                "{same}newkey", [("{same}k1", 1), ("{same}k2", 2)], Redis.Max()),  #336 (line in Coconut source)
            1),  #338 (line in Coconut source)
        (Redis.zunionstore("{same}newkey", ["{same}k1", "{same}k2"], Redis.Sum()), 3), (  #340 (line in Coconut source)
            Redis.zunionstoreWeights(  #342 (line in Coconut source)
                "{same}newkey", [("{same}k1", 1), ("{same}k2", 2)], Redis.Min()),  #343 (line in Coconut source)
            3)])  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zstore)  #329 (line in Coconut source)


@needs_server  #350 (line in Coconut source)
@_coconut_tco  #351 (line in Coconut source)
def test_zadd(conn: Redis.Connection) -> None:  #351 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #351 (line in Coconut source)
        (Redis.zadd("set", [(42, "2"),]), 1), (  #352 (line in Coconut source)
            Redis.zaddOpts(  #354 (line in Coconut source)
                "set",  #355 (line in Coconut source)
                [(44, "6"),],  #356 (line in Coconut source)
                Redis.defaultZaddOpts._replace(zaddSizeCondition=Just(Redis.CGT()))), 1), (  #357 (line in Coconut source)
            Redis.zaddOpts(  #362 (line in Coconut source)
                "set",  #363 (line in Coconut source)
                [(46, "7"),],  #364 (line in Coconut source)
                Redis.defaultZaddOpts._replace(zaddSizeCondition=Just(Redis.CLT()))), 1)])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zadd)  #350 (line in Coconut source)


@needs_server  #372 (line in Coconut source)
@_coconut_tco  #373 (line in Coconut source)
def test_expire_time(conn: Redis.Connection) -> None:  #373 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #373 (line in Coconut source)
        (Redis.set("mykey", "Hello"), Redis.Ok()),  #374 (line in Coconut source)
        (Redis.expireat("mykey", 33177117420), True),  #375 (line in Coconut source)
        (Redis.expiretime("mykey"), 33177117420),  #376 (line in Coconut source)
        (Redis.pexpireat("mykey", 33177117420000), True),  #377 (line in Coconut source)
        (Redis.pexpiretime("mykey"), 33177117420000)])  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expire_time)  #372 (line in Coconut source)


@needs_server  #382 (line in Coconut source)
@_coconut_tco  #383 (line in Coconut source)
def test_sintercard(conn: Redis.Connection) -> None:  #383 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #383 (line in Coconut source)
        (Redis.sadd("{same}bikes:racing:france", ["bike:1", "bike:2", "bike:3"]), 3),  #384 (line in Coconut source)
        (Redis.sadd("{same}bikes:racing:usa", ["bike:1", "bike:4"]), 2),  #385 (line in Coconut source)
        (Redis.sadd("{same}bikes:racing:japan", ["bike:1", "bike:3"]), 2), (  #386 (line in Coconut source)
            Redis.sintercard([  #388 (line in Coconut source)
                    "{same}bikes:racing:france",  #390 (line in Coconut source)
                    "{same}bikes:racing:usa",  #391 (line in Coconut source)
                    "{same}bikes:racing:japan"]), 1), (  #392 (line in Coconut source)
            Redis.sintercardOpts([  #398 (line in Coconut source)
                    "{same}bikes:racing:france",  #400 (line in Coconut source)
                    "{same}bikes:racing:usa",  #401 (line in Coconut source)
                    "{same}bikes:racing:japan"],  #402 (line in Coconut source)
                Redis.defaultSintercardOpts._replace(sintercardLimit=Just(1))), 1)])  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sintercard)  #382 (line in Coconut source)


@needs_server  #411 (line in Coconut source)
@_coconut_tco  #412 (line in Coconut source)
def test_lmpop(conn: Redis.Connection) -> None:  #412 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #412 (line in Coconut source)
        (Redis.lmpop(["non1", "non2"], Redis.ListLeft()), nothing),  #413 (line in Coconut source)
        (Redis.lpush("mylist", ["one", "two", "three", "four", "five"]), 5),  #414 (line in Coconut source)
        (Redis.lmpop(["mylist",], Redis.ListLeft()), Just((b"mylist", [b"five",]))),  #415 (line in Coconut source)
        (Redis.lrange("mylist", 0, -1), [b"four", b"three", b"two", b"one"]),  #416 (line in Coconut source)
        (Redis.lpush("mylist2", ["a", "b", "c", "d", "e"]), 5),  #417 (line in Coconut source)
        (Redis.lpush("mylist3", ["one", "two", "three", "four", "five"]), 5), (  #418 (line in Coconut source)
            Redis.lmpopCount(["mylist", "mylist2"], Redis.ListRight(), 3),  #420 (line in Coconut source)
            Just((b"mylist", [b"one", b"two", b"three"]))), (  #421 (line in Coconut source)
            Redis.blmpopCount(1, ["mylist3", "mylist2"], Redis.ListRight(), 5),  #424 (line in Coconut source)
            Just((b"mylist3", [b"one", b"two", b"three", b"four", b"five"]))), (  #425 (line in Coconut source)
            Redis.blmpopCount(1, ["mylist3", "mylist2"], Redis.ListRight(), 10),  #428 (line in Coconut source)
            Just((b"mylist2", [b"a", b"b", b"c", b"d", b"e"])))])  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lmpop)  #411 (line in Coconut source)


@needs_server  #434 (line in Coconut source)
@_coconut_tco  #435 (line in Coconut source)
def test_zmpop(conn: Redis.Connection) -> None:  #435 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #435 (line in Coconut source)
        (Redis.zadd("{same}zset1", [(1, "one"), (2, "two"), (3, "three")]), 3),  #436 (line in Coconut source)
        (Redis.zadd("{same}zset2", [(10, "ten"),]), 1), (  #437 (line in Coconut source)
            Redis.zmpop(["{same}zset1", "{same}zset2"], Redis.ZPopMax()),  #439 (line in Coconut source)
            Just(  #440 (line in Coconut source)
                Redis.ZPopResponse(  #441 (line in Coconut source)
                    zPopResponseKey=Just(b"{same}zset1"), zPopResponseValues=[(b"three", 3),]))), (  #442 (line in Coconut source)
            Redis.zmpopCount(["{same}zset1", "{same}zset2"], Redis.ZPopMin(), 2),  #447 (line in Coconut source)
            Just(  #448 (line in Coconut source)
                Redis.ZPopResponse(  #449 (line in Coconut source)
                    zPopResponseKey=Just(b"{same}zset1"),  #450 (line in Coconut source)
                    zPopResponseValues=[(b"one", 1), (b"two", 2)]))), (  #451 (line in Coconut source)
            Redis.bzmpopCount(1, ["{same}zset1", "{same}zset2"], Redis.ZPopMax(), 2),  #456 (line in Coconut source)
            Just(  #457 (line in Coconut source)
                Redis.ZPopResponse(  #458 (line in Coconut source)
                    zPopResponseKey=Just(b"{same}zset2"), zPopResponseValues=[(b"ten", 10),])))])  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zmpop)  #434 (line in Coconut source)


@needs_server  #466 (line in Coconut source)
@_coconut_tco  #467 (line in Coconut source)
def test_select(conn: Redis.Connection) -> None:  #467 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #467 (line in Coconut source)
        (Redis.select(13), Redis.Ok()),  #468 (line in Coconut source)
        (Redis.select(0), Redis.Ok())])  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select)  #466 (line in Coconut source)


@needs_server  #473 (line in Coconut source)
@_coconut_tco  #474 (line in Coconut source)
def test_client_name(conn: Redis.Connection) -> None:  #474 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #474 (line in Coconut source)
        (Redis.clientGetname, nothing),  #475 (line in Coconut source)
        (Redis.clientSetname("FooBar"), Redis.Ok()),  #476 (line in Coconut source)
        (Redis.clientGetname, Just(b"FooBar"))])  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_name)  #473 (line in Coconut source)


@needs_server  #481 (line in Coconut source)
@_coconut_tco  #482 (line in Coconut source)
def test_config(conn: Redis.Connection) -> None:  #482 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #482 (line in Coconut source)
        (Redis.configGet(["requirepass",]), [(b"requirepass", b""),]),  #483 (line in Coconut source)
        (Redis.configSet("requirepass", "pass"), Redis.Ok()),  #484 (line in Coconut source)
        (Redis.auth("pass"), Redis.Ok()),  #485 (line in Coconut source)
        (Redis.configSet("requirepass", ""), Redis.Ok())])  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_config)  #481 (line in Coconut source)


@needs_server  #490 (line in Coconut source)
@_coconut_tco  #491 (line in Coconut source)
def test_flushall(conn: Redis.Connection) -> None:  #491 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #491 (line in Coconut source)
        (Redis.flushall, Redis.Ok()),  #492 (line in Coconut source)
        (Redis.flushdb, Redis.Ok())])  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flushall)  #490 (line in Coconut source)


@needs_server  #497 (line in Coconut source)
@_coconut_tco  #498 (line in Coconut source)
def test_info(conn: Redis.Connection) -> None:  #498 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #498 (line in Coconut source)
        (Redis.info, okay),  #499 (line in Coconut source)
        (Redis.lastsave, okay),  #500 (line in Coconut source)
        (Redis.dbsize, 0),  #501 (line in Coconut source)
        (Redis.configResetstat, Redis.Ok())])  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_info)  #497 (line in Coconut source)


@needs_server  #506 (line in Coconut source)
@_coconut_tco  #507 (line in Coconut source)
def test_slowlog(conn: Redis.Connection) -> None:  #507 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #507 (line in Coconut source)
        (Redis.slowlogReset, Redis.Ok()),  #508 (line in Coconut source)
        (Redis.slowlogGet(5), []),  #509 (line in Coconut source)
        (Redis.slowlogLen, 0)])  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_slowlog)  #506 (line in Coconut source)


@needs_server  #514 (line in Coconut source)
@_coconut_tco  #515 (line in Coconut source)
def test_sscan(conn: Redis.Connection) -> None:  #515 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #515 (line in Coconut source)
        (Redis.sadd("set", ["1",]), 1),  #516 (line in Coconut source)
        (Redis.sscan("set", Redis.cursor0), (Redis.cursor0, [b"1",]))])  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sscan)  #514 (line in Coconut source)


@needs_server  #521 (line in Coconut source)
@_coconut_tco  #522 (line in Coconut source)
def test_hscan(conn: Redis.Connection) -> None:  #522 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #522 (line in Coconut source)
        (Redis.hset("hash", [("k", "v"),]), 1),  #523 (line in Coconut source)
        (Redis.hscan("hash", Redis.cursor0), (Redis.cursor0, [(b"k", b"v"),]))])  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hscan)  #521 (line in Coconut source)


@needs_server  #528 (line in Coconut source)
@_coconut_tco  #529 (line in Coconut source)
def test_zscan(conn: Redis.Connection) -> None:  #529 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #529 (line in Coconut source)
        (Redis.zadd("zset", [(42, "2"),]), 1),  #530 (line in Coconut source)
        (Redis.zscan("zset", Redis.cursor0), (Redis.cursor0, [(b"2", 42),]))])  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zscan)  #528 (line in Coconut source)


@needs_server  #535 (line in Coconut source)
@_coconut_tco  #536 (line in Coconut source)
def test_xcreate_group(conn: Redis.Connection) -> None:  #536 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [(  #536 (line in Coconut source)
            Redis.xgroupCreateOpts(  #538 (line in Coconut source)
                "somestream8",  #539 (line in Coconut source)
                "somegroup",  #540 (line in Coconut source)
                "0",  #541 (line in Coconut source)
                Redis.XGroupCreateOpts(  #542 (line in Coconut source)
                    xGroupCreateMkStream=True, xGroupCreateEntriesRead=Just("1234"))),  #543 (line in Coconut source)
            Redis.Ok()),])  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xcreate_group)  #535 (line in Coconut source)


@needs_server  #551 (line in Coconut source)
def test_force_error_reply(conn: Redis.Connection) -> None:  #552 (line in Coconut source)
    checked(conn, [(Redis.set("key", "value"), Redis.Ok()),])  #553 (line in Coconut source)
    # (it isn't a hash)
    result = run(conn, Redis.hkeys("key"))  #555 (line in Coconut source)
    assert result.x.message.startswith(b"WRONGTYPE")  #556 (line in Coconut source)
    assert not result  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_force_error_reply)  #551 (line in Coconut source)


@needs_server  #560 (line in Coconut source)
def test_pipelining(conn: Redis.Connection) -> None:  #561 (line in Coconut source)
    assert run(conn, replicateM(100, ping)) == [Right(Redis.Pong()),] * 100  #562 (line in Coconut source)
    assert run(conn, liftA2((_coconut_comma_op), Redis.set("a", "1"), Redis.get("a"))) == (  #563 (line in Coconut source)
        Right(Redis.Ok()), Right(Just(b"1")))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipelining)  #560 (line in Coconut source)


@needs_server  #568 (line in Coconut source)
def test_constant_space_pipelining(conn: Redis.Connection) -> None:  #569 (line in Coconut source)
    # (more replies than would fit into the server's and the socket's buffers)
    assert run(conn, (fmap)(len, replicateM(20000, Redis.echo("x" * 100)))) == 20000  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_constant_space_pipelining)  #568 (line in Coconut source)


@needs_server  #574 (line in Coconut source)
def test_geo(conn: Redis.Connection) -> None:  #575 (line in Coconut source)
    cities = "{geo}cities"  #576 (line in Coconut source)
    palermo = (13.361389, 38.115556, "Palermo")  #577 (line in Coconut source)
    near = Redis.GeoSearchByRadius(200, Redis.GeoKilometers())  #578 (line in Coconut source)
    checked(conn, [  #579 (line in Coconut source)
        (Redis.geoadd(cities, [palermo, (15.087269, 37.502669, "Catania")]), 2), (  #580 (line in Coconut source)
            Redis.geoaddOpts(  #582 (line in Coconut source)
                cities, [palermo, (12.496366, 41.902782, "Rome")],  #583 (line in Coconut source)
                Redis.defaultGeoAddOpts._replace(  #584 (line in Coconut source)
                    geoAddCondition=Just(Redis.Nx()), geoAddChange=True)),  #585 (line in Coconut source)
            1), (  #587 (line in Coconut source)
            Redis.geodist(cities, "Palermo", "Rome", Just(Redis.GeoKilometers())),  #590 (line in Coconut source)
            lambda distance: distance.x > 400), (  #591 (line in Coconut source)
            Redis.geoaddOpts(  #594 (line in Coconut source)
                cities, [(9.19, 45.4642, "Milan"),],  #595 (line in Coconut source)
                Redis.defaultGeoAddOpts._replace(geoAddCondition=Just(Redis.Xx()))),  #596 (line in Coconut source)
            0), (  #597 (line in Coconut source)
            Redis.geodist(cities, "Palermo", "Catania", nothing),  #600 (line in Coconut source)
            lambda distance: abs(distance.x - 166274.1516) < 1000), (  #601 (line in Coconut source)
            Redis.geopos(cities, ["Palermo", "Catania", "Atlantis"]),  #604 (line in Coconut source)
            lambda places: (  #605 (line in Coconut source)
                [place.x.geoLongitude for place in places[:2]] == pytest.approx(  #606 (line in Coconut source)
                    [13.361389, 15.087269])  #607 (line in Coconut source)
                and [place.x.geoLatitude for place in places[:2]] == pytest.approx(  #609 (line in Coconut source)
                    [38.115556, 37.502669])  #610 (line in Coconut source)
                and places[2] == nothing)), (  #612 (line in Coconut source)
            Redis.geoSearch(cities, Redis.GeoSearchFromMember("Palermo"), near, (  #616 (line in Coconut source)
                Redis.defaultGeoSearchOpts._replace(  #617 (line in Coconut source)
                    geoSearchWithDist=True, geoSearchOrder=Just(Redis.GeoAsc())))),  #618 (line in Coconut source)
            lambda found: (  #621 (line in Coconut source)
                [x.geoLocationMember for x in found] == [b"Palermo", b"Catania"]  #622 (line in Coconut source)
                and found[0].geoLocationDist.x < 0.001  #623 (line in Coconut source)
                and found[0].geoLocationCoordinates == nothing)), (  #624 (line in Coconut source)
            Redis.geoSearch(cities, Redis.GeoSearchFromMember("Palermo"), near, (  #628 (line in Coconut source)
                Redis.defaultGeoSearchOpts._replace(  #629 (line in Coconut source)
                    geoSearchWithCoord=True,  #630 (line in Coconut source)
                    geoSearchWithHash=True,  #631 (line in Coconut source)
                    geoSearchCount=Just(1)))),  #632 (line in Coconut source)
            lambda found: (  #635 (line in Coconut source)
                len(found) == 1 and found[0].geoLocationDist == nothing  #636 (line in Coconut source)
                and found[0].geoLocationCoordinates.x.geoLatitude == pytest.approx(  #637 (line in Coconut source)
                    38.115556)  #638 (line in Coconut source)
                and found[0].geoLocationHash != nothing)), (  #640 (line in Coconut source)
            Redis.geoSearchStore(  #644 (line in Coconut source)
                "{geo}near", cities, Redis.GeoSearchFromLonLat(15, 37), near,  #645 (line in Coconut source)
                Redis.defaultGeoSearchStoreOpts._replace(geoSearchStoreStoredist=True)),  #646 (line in Coconut source)
            2), (  #647 (line in Coconut source)
            Redis.zrangeWithscores("{geo}near", 0, -1),  #650 (line in Coconut source)
            lambda found: (  #651 (line in Coconut source)
                [name for name, _ in found] == [b"Catania", b"Palermo"]  #652 (line in Coconut source)
                and found[0][1] < found[1][1]))])  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_geo)  #574 (line in Coconut source)


@needs_server  #659 (line in Coconut source)
def test_wait(conn: Redis.Connection) -> None:  #660 (line in Coconut source)
    checked(conn, [(Redis.set("wait:key", "value"), Redis.Ok()), (Redis.wait(0, 0), 0)])  #661 (line in Coconut source)
    # (which came with Redis 7.2)
    _coconut_case_match_to_0 = run(conn, Redis.waitaof(0, 0, 0))  #663 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #664 (line in Coconut source)
    if TYPE_CHECKING:  #664 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #664 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #664 (line in Coconut source)
        message = _coconut_sentinel  #664 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #664 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #664 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #664 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #664 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Redis.Error):  #664 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Redis.Error, 'Redis.Error', 1)  # type: _coconut_matched_fields  #664 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #664 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_2[0]  #664 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #664 (line in Coconut source)
    if _coconut_case_match_check_0:  #664 (line in Coconut source)
        message = _coconut_match_set_name_message  #664 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #664 (line in Coconut source)
        assert b"unknown command" in message, TYPE_CHECKING or _coconut_assert_msg('b"unknown command" in message', 'message', message)  #665 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #666 (line in Coconut source)
        if TYPE_CHECKING:  #666 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #666 (line in Coconut source)
        result = _coconut_case_match_to_0  #666 (line in Coconut source)
        assert result == Right(Redis.WaitAofResult(0, 0))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wait)  #659 (line in Coconut source)


@needs_server  #670 (line in Coconut source)
def test_keys(conn: Redis.Connection) -> None:  #671 (line in Coconut source)
    checked(conn, [  #672 (line in Coconut source)
        (Redis.set("{same}key", "value"), Redis.Ok()),  #673 (line in Coconut source)
        (Redis.get("{same}key"), Just(b"value")),  #674 (line in Coconut source)
        (Redis.exists("{same}key"), True),  #675 (line in Coconut source)
        (Redis.exists("{same}other"), False),  #676 (line in Coconut source)
        (Redis.expire("{same}key", 1), True),  #677 (line in Coconut source)
        (Redis.pexpire("{same}key", 1000), True),  #678 (line in Coconut source)
        (Redis.ttl("{same}key"), (_coconut_complex_partial(_coconut_in, {1: (0, 1)}, 2, ()))),  #679 (line in Coconut source)
        (Redis.pttl("{same}key"), lambda left: 500 < left <= 1000),  #680 (line in Coconut source)
        (Redis.persist("{same}key"), True)])  #681 (line in Coconut source)
    dumped = run(conn, Redis.dump("{same}key")).x  #683 (line in Coconut source)
    checked(conn, [  #684 (line in Coconut source)
        (Redis.restore("{same}key'", 0, dumped), Redis.Ok()),  #685 (line in Coconut source)
        (Redis.rename("{same}key", "{same}key'"), Redis.Ok()),  #686 (line in Coconut source)
        (Redis.renamenx("{same}key'", "{same}key"), True),  #687 (line in Coconut source)
        (Redis.del_(["{same}key",]), 1)])  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #670 (line in Coconut source)


@needs_server  #692 (line in Coconut source)
def test_expire_at(conn: Redis.Connection) -> None:  #693 (line in Coconut source)
    expiry = int(time.time()) + 2  #694 (line in Coconut source)
    checked(conn, [  #695 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #696 (line in Coconut source)
        (Redis.expireat("key", expiry), True),  #697 (line in Coconut source)
        (Redis.pexpireat("key", expiry * 1000), True)])  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expire_at)  #692 (line in Coconut source)


@needs_server  #702 (line in Coconut source)
@_coconut_tco  #703 (line in Coconut source)
def test_sort(conn: Redis.Connection) -> None:  #703 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #703 (line in Coconut source)
        (Redis.lpush("ids", ["1", "2", "3"]), 3),  #704 (line in Coconut source)
        (Redis.sort("ids", Redis.defaultSortOpts), [b"1", b"2", b"3"]),  #705 (line in Coconut source)
        (Redis.sortStore("ids", "anotherKey", Redis.defaultSortOpts), 3),  #706 (line in Coconut source)
        (Redis.mset([  #707 (line in Coconut source)
            ("weight_1", "1"), ("weight_2", "2"), ("weight_3", "3"),  #708 (line in Coconut source)
            ("object_1", "foo"), ("object_2", "bar"), ("object_3", "baz")]),  #709 (line in Coconut source)
        Redis.Ok()),  #710 (line in Coconut source)
        (Redis.sort("ids", Redis.defaultSortOpts._replace(  #711 (line in Coconut source)
            sortOrder=Redis.Desc(), sortAlpha=True, sortLimit=(1, 2),  #712 (line in Coconut source)
            sortBy=Just("weight_*"), sortGet=["#", "object_*"])),  #713 (line in Coconut source)
        [b"2", b"bar", b"1", b"foo"])])  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sort)  #702 (line in Coconut source)


@needs_server  #718 (line in Coconut source)
@_coconut_tco  #719 (line in Coconut source)
def test_get_type(conn: Redis.Connection) -> None:  #719 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #719 (line in Coconut source)
        (Redis.getType("key"), Redis.NoType()),  #720 (line in Coconut source)
        *flatten(  #721 (line in Coconut source)
            ([(create, okay), (Redis.getType("key"), kind), (Redis.del_(["key",]), 1)]  #722 (line in Coconut source)
            for create, kind in [  #723 (line in Coconut source)
                (Redis.set("key", "value"), Redis.String()),  #724 (line in Coconut source)
                (Redis.hset("key", [("field", "value"),]), Redis.Hash()),  #725 (line in Coconut source)
                (Redis.lpush("key", ["value",]), Redis.List()),  #726 (line in Coconut source)
                (Redis.sadd("key", ["member",]), Redis.Set()),  #727 (line in Coconut source)
                (Redis.zadd("key", [(42, "member"), (12.3, "value")]), Redis.ZSet()),  #728 (line in Coconut source)
                (Redis.xadd("key", "*", [("field", "value"),]), Redis.Stream())]))])  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_type)  #718 (line in Coconut source)


@needs_server  #735 (line in Coconut source)
@_coconut_tco  #736 (line in Coconut source)
def test_string_commands(conn: Redis.Connection) -> None:  #736 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #736 (line in Coconut source)
        (Redis.set("mykey", "Hello"), Redis.Ok()),  #737 (line in Coconut source)
        (Redis.getdel("mykey"), Just(b"Hello")),  #738 (line in Coconut source)
        (Redis.get("mykey"), nothing),  #739 (line in Coconut source)
        (Redis.set("mykey", "Hello"), Redis.Ok()), (  #740 (line in Coconut source)
            Redis.getexOpts("mykey", Redis.defaultGetExOpts._replace(getExSeconds=Just(10))),  #742 (line in Coconut source)
            Just(b"Hello")),  #743 (line in Coconut source)
        (Redis.ttl("mykey"), lambda left: 0 <= left <= 10)])  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_string_commands)  #735 (line in Coconut source)


@needs_server  #749 (line in Coconut source)
def test_random_fields(conn: Redis.Connection) -> None:  #750 (line in Coconut source)
    coin = [(b"heads", b"obverse"), (b"tails", b"reverse"), (b"edge", b"null")]  #751 (line in Coconut source)
    sides = [side for side, _ in coin]  #752 (line in Coconut source)
    checked(conn, [  #753 (line in Coconut source)
        (Redis.hset("coin", coin), 3),  #754 (line in Coconut source)
        (Redis.hrandfield("coin"), lambda field: field.x in sides), (  #755 (line in Coconut source)
            Redis.hrandfieldCount("coin", 2),  #757 (line in Coconut source)
            lambda fields: len(set(fields)) == len(fields) == 2 and set(fields) <= set(sides)), (  #758 (line in Coconut source)
            Redis.hrandfieldCountWithValues("coin", 2),  #761 (line in Coconut source)
            lambda fields: len(fields) == 2 and set(fields) <= set(coin))])  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_fields)  #749 (line in Coconut source)


@needs_server  #767 (line in Coconut source)
@_coconut_tco  #768 (line in Coconut source)
def test_sets(conn: Redis.Connection) -> None:  #768 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #768 (line in Coconut source)
        (Redis.sadd("set", ["member",]), 1),  #769 (line in Coconut source)
        (Redis.sismember("set", "member"), True),  #770 (line in Coconut source)
        (Redis.scard("set"), 1),  #771 (line in Coconut source)
        (Redis.smembers("set"), [b"member",]),  #772 (line in Coconut source)
        (Redis.srandmember("set"), Just(b"member")),  #773 (line in Coconut source)
        (Redis.spop("set"), Just(b"member")),  #774 (line in Coconut source)
        (Redis.srem("set", ["member",]), 0),  #775 (line in Coconut source)
        (Redis.smove("{same}set", "{same}set'", "member"), False),  #776 (line in Coconut source)
        (Redis.sadd("set", ["member1", "member2"]), 2),  #777 (line in Coconut source)
        (Redis.spopN("set", 2), lambda popped: sorted(popped) == [b"member1", b"member2"]),  #778 (line in Coconut source)
        (Redis.sadd("set", ["member1", "member2"]), 2),  #779 (line in Coconut source)
        (Redis.srandmemberN("set", 2), lambda found: sorted(found) == [b"member1", b"member2"])])  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sets)  #767 (line in Coconut source)


@needs_server  #784 (line in Coconut source)
def test_random_members(conn: Redis.Connection) -> None:  #785 (line in Coconut source)
    scores = [(b"one", 1), (b"two", 2), (b"three", 3)]  #786 (line in Coconut source)
    names = {name for name, _ in scores}  #787 (line in Coconut source)
    checked(conn, [  #788 (line in Coconut source)
        (Redis.zadd("zset", [(score, name) for name, score in scores]), 3),  #789 (line in Coconut source)
        (Redis.zrandmember("zset"), lambda member: member.x in names), (  #790 (line in Coconut source)
            Redis.zrandmemberN("zset", 2),  #792 (line in Coconut source)
            lambda found: len(found) == 2 and set(found) <= names), (  #793 (line in Coconut source)
            Redis.zrandmemberWithscores("zset", 2),  #796 (line in Coconut source)
            lambda found: len(found) == 2 and set(found) <= set(scores))])  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_members)  #784 (line in Coconut source)


@needs_server  #802 (line in Coconut source)
def test_sorted_set_commands(conn: Redis.Connection) -> None:  #803 (line in Coconut source)
    both = ["{same}zset1", "{same}zset2"]  #804 (line in Coconut source)
    checked(conn, [  #805 (line in Coconut source)
        (Redis.zadd("{same}zset1", [(1, "one"), (2, "two"), (3, "three")]), 3),  #806 (line in Coconut source)
        (Redis.zadd("{same}zset2", [(1, "one"), (2, "two")]), 2),  #807 (line in Coconut source)
        (Redis.zdiff(both), [b"three",]),  #808 (line in Coconut source)
        (Redis.zdiffWithscores(both), [(b"three", 3),]),  #809 (line in Coconut source)
        (Redis.zdiffstore("{same}out", both), 1),  #810 (line in Coconut source)
        (Redis.zrangeWithscores("{same}out", 0, -1), [(b"three", 3),]),  #811 (line in Coconut source)
        (Redis.zinter(both), [b"one", b"two"]),  #812 (line in Coconut source)
        (Redis.zinterWithscores(both), [(b"one", 2), (b"two", 4)]),  #813 (line in Coconut source)
        (Redis.zinterWithscoresOpts(both, Redis.defaultZAggregateOpts._replace(  #814 (line in Coconut source)
            zAggregateWeights=[2, 3], zAggregateAggregate=Redis.Max()))  #815 (line in Coconut source)
        , [(b"one", 3), (b"two", 6)]),  #816 (line in Coconut source)
        (Redis.zunion(both), [b"one", b"three", b"two"]),  #817 (line in Coconut source)
        (Redis.zunionWithscores(both), [(b"one", 2), (b"three", 3), (b"two", 4)]),  #818 (line in Coconut source)
        (Redis.zmscore("{same}zset1", ["one", "notamember"]), [Just(1), nothing]),  #819 (line in Coconut source)
        (Redis.zrangestore("{same}newzset", "{same}zset1", 2, -1), 1),  #820 (line in Coconut source)
        (Redis.zrange("{same}newzset", 0, -1), [b"three",])])  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sorted_set_commands)  #802 (line in Coconut source)


@needs_server  #825 (line in Coconut source)
def test_transaction(conn: Redis.Connection) -> None:  #826 (line in Coconut source)
    checked(conn, [  #827 (line in Coconut source)
        (Redis.watch(["{same}k1", "{same}k2"]), Redis.Ok()),  #828 (line in Coconut source)
        (Redis.unwatch, Redis.Ok()),  #829 (line in Coconut source)
        (Redis.set("{same}foo", "foo"), Redis.Ok()),  #830 (line in Coconut source)
        (Redis.set("{same}bar", "bar"), Redis.Ok())])  #831 (line in Coconut source)

    @do  #834 (line in Coconut source)
    async def both() -> Redis.RedisTx[T.Any]:  #835 (line in Coconut source)
        foo = await Redis.get("{same}foo")  #836 (line in Coconut source)
        bar = await Redis.get("{same}bar")  #837 (line in Coconut source)
        return pure(liftA2((_coconut_comma_op), foo, bar))  #838 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #834 (line in Coconut source)


    assert run(conn, Redis.multiExec(both())) == Redis.TxSuccess(  #840 (line in Coconut source)
        (Just(b"foo"), Just(b"bar")))  #841 (line in Coconut source)

    @do  #844 (line in Coconut source)
    async def meddled() -> Redis.Redis[T.Any]:  #845 (line in Coconut source)
        await Redis.watch(["{same}foo",])  #846 (line in Coconut source)
        # (another connection changes what's watched)
        await liftIO(IO(lambda: run(conn, Redis.set("{same}foo", "changed"))))  #848 (line in Coconut source)
        return Redis.multiExec(both())  #849 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(meddled, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #844 (line in Coconut source)


    assert run(conn, meddled()) == Redis.TxAborted()  #851 (line in Coconut source)

    @do  #853 (line in Coconut source)
    async def mistaken() -> Redis.RedisTx[T.Any]:  #854 (line in Coconut source)
        return Redis.lpush("{same}foo", ["x",])  #855 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mistaken, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #853 (line in Coconut source)


    assert (_coconut_complex_partial(isinstance, {1: Redis.TxError}, 2, ()))(run(conn, Redis.multiExec(mistaken())))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transaction)  #825 (line in Coconut source)


@needs_server  #860 (line in Coconut source)
def test_set_options(conn: Redis.Connection) -> None:  #861 (line in Coconut source)
    options = [  #862 (line in Coconut source)
        dict(setUnixSeconds=Just(int(time.time()) + 2000)),  #863 (line in Coconut source)
        dict(setMilliseconds=Just(20000)),  #864 (line in Coconut source)
        dict(setKeepTTL=True)]  #865 (line in Coconut source)
    checked(conn, [  #867 (line in Coconut source)
        (Redis.set("hello", "hi"), Redis.Ok()), *((  #868 (line in Coconut source)
                Redis.setOpts("hello", "hi", Redis.defaultSetOpts._replace(**option)),  #871 (line in Coconut source)
                Redis.Ok())  #872 (line in Coconut source)
            for option in options),  #874 (line in Coconut source)
        (Redis.ttl("hello"), lambda left: 0 < left <= 20),  #876 (line in Coconut source)
        (Redis.setGet("hello", "henlo"), b"hi"), (  #877 (line in Coconut source)
            Redis.setGetOpts(  #879 (line in Coconut source)
                "hello",  #880 (line in Coconut source)
                "henlo2",  #881 (line in Coconut source)
                Redis.defaultSetOpts._replace(setCondition=Just(Redis.Nx()))),  #882 (line in Coconut source)
            b"henlo"),  #883 (line in Coconut source)
        (Redis.get("hello"), Just(b"henlo"))])  #885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_options)  #860 (line in Coconut source)


@needs_server  #889 (line in Coconut source)
def test_functions(conn: Redis.Connection) -> None:  #890 (line in Coconut source)
    library = """#!lua name=mylib
    redis.register_function('myfunc', function(keys, args) return args[1] end)
    redis.register_function{
        function_name='myro', flags={ 'no-writes' },
        callback=function(keys, args) return redis.call('GET', keys[1]) end
    }"""  #896 (line in Coconut source)
    several = lambda reply: (isinstance)(reply, Redis.MultiBulk)  #897 (line in Coconut source)
    checked(conn, [  #898 (line in Coconut source)
        (Redis.functionFlushOpts(Redis.FlushOptsSync()), Redis.Ok()),  #899 (line in Coconut source)
        (Redis.functionLoad(library), b"mylib"),  #900 (line in Coconut source)
        (Redis.fcall(bytes, "myfunc", [], ["hello",]), b"hello"),  #901 (line in Coconut source)
        (Redis.set("mykey", "value"), Redis.Ok()),  #902 (line in Coconut source)
        (Redis.fcallReadonly(bytes, "myro", ["mykey",], []), b"value"),  #903 (line in Coconut source)
        (Redis.functionList, several),  #904 (line in Coconut source)
        (Redis.functionListOpts(Redis.defaultFunctionListOpts._replace(  #905 (line in Coconut source)
            functionListLibraryName=Just("mylib"), functionListWithCode=True))  #906 (line in Coconut source)
        , several),  #907 (line in Coconut source)
        (Redis.functionStats, several)])  #908 (line in Coconut source)
    dumped = run(conn, Redis.functionDump).x  #910 (line in Coconut source)
    checked(conn, [  #911 (line in Coconut source)
        (Redis.functionDelete("mylib"), Redis.Ok()),  #912 (line in Coconut source)
        (Redis.functionRestore(dumped), Redis.Ok()),  #913 (line in Coconut source)
        (Redis.fcall(str, "myfunc", [], ["hello",]), "hello"),  #914 (line in Coconut source)
        (Redis.functionFlushOpts(Redis.FlushOptsSync()), Redis.Ok())])  #915 (line in Coconut source)
    # (there's nothing to kill)
    assert not run(conn, Redis.functionKill)  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #889 (line in Coconut source)


@needs_server  #921 (line in Coconut source)
@_coconut_tco  #922 (line in Coconut source)
def test_command_list(conn: Redis.Connection) -> None:  #922 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #922 (line in Coconut source)
        (Redis.commandList, (_coconut_partial(_coconut_in, b"get"))), (  #923 (line in Coconut source)
            Redis.commandListOpts(Just(Redis.CommandListFilterByPattern("x*"))),  #925 (line in Coconut source)
            lambda names: b"xadd" in names and b"get" not in names), (  #926 (line in Coconut source)
            Redis.commandListOpts(Just(Redis.CommandListFilterByAclCat("connection"))),  #929 (line in Coconut source)
            (_coconut_partial(_coconut_in, b"ping"))),  #930 (line in Coconut source)
        (Redis.command, lambda infos: any((info.name == b"get" for info in infos)))])  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_list)  #921 (line in Coconut source)


@needs_server  #936 (line in Coconut source)
def test_scans(conn: Redis.Connection) -> None:  #937 (line in Coconut source)
    matching = lambda pattern: Redis.defaultScanOpts._replace(scanMatch=Just(pattern))  #938 (line in Coconut source)
    checked(conn, [  #939 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #940 (line in Coconut source)
        (Redis.scan(Redis.cursor0), (Redis.cursor0, [b"key",])), (  #941 (line in Coconut source)
            Redis.scanOpts(Redis.cursor0, matching("k*"), nothing),  #943 (line in Coconut source)
            (Redis.cursor0, [b"key",])),  #944 (line in Coconut source)
        (Redis.scanOpts(Redis.cursor0, matching("not*"), nothing), (Redis.cursor0, []))])  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scans)  #936 (line in Coconut source)


@needs_server  #950 (line in Coconut source)
def test_zrangelex(conn: Redis.Connection) -> None:  #951 (line in Coconut source)
    lex = _coconut_partial(Redis.zrangebylex, "zrangebylex")  #952 (line in Coconut source)
    checked(conn, [(  #953 (line in Coconut source)
            Redis.zadd(  #955 (line in Coconut source)
                "zrangebylex", [(10, "aaa"), (10, "abb"), (10, "ccc"), (10, "ddd")]),  #956 (line in Coconut source)
            4),  #958 (line in Coconut source)
        (lex(Redis.Incl("aaa"), Redis.Incl("bbb")), [b"aaa", b"abb"]),  #960 (line in Coconut source)
        (lex(Redis.Excl("aaa"), Redis.Excl("ddd")), [b"abb", b"ccc"]),  #961 (line in Coconut source)
        (lex(Redis.Minr(), Redis.Maxr()), [b"aaa", b"abb", b"ccc", b"ddd"]), (  #962 (line in Coconut source)
            Redis.zrangebylexLimit("zrangebylex", Redis.Minr(), Redis.Maxr(), 2, 1),  #964 (line in Coconut source)
            [b"ccc",])])  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zrangelex)  #950 (line in Coconut source)


def added(stream: str, ids: _coconut.typing.Iterable[int]) -> Pairs:  #970 (line in Coconut source)
    """Entries, whose field and value are called after their position."""  #971 (line in Coconut source)
    return [(  #972 (line in Coconut source)
            Redis.xadd(stream, str(entry), [(f"key{i}", f"value{i}"),]),  #974 (line in Coconut source)
            f"{entry}-0".encode())  #975 (line in Coconut source)
        for i, entry in enumerate(ids, 1)]  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(added)  #970 (line in Coconut source)


@_coconut_tco  #981 (line in Coconut source)
def record(entry: int, *pairs: (_coconut.typing.Tuple[bytes, bytes])) -> Redis.StreamsRecord:  #981 (line in Coconut source)
    return _coconut_tail_call_of(Redis.StreamsRecord)(f"{entry}-0".encode(), list(pairs))  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #981 (line in Coconut source)


@needs_server  #985 (line in Coconut source)
def test_xadd_read(conn: Redis.Connection) -> None:  #986 (line in Coconut source)
    trimmed = lambda approx: Redis.defaultXAddOpts._replace(  #987 (line in Coconut source)
        xAddTrimOpts=Just(Redis.trimOpts(Redis.TrimMaxlen(1), approx)))  #988 (line in Coconut source)
    checked(conn, [(  #990 (line in Coconut source)
            Redis.xadd("{same}stream", "123", [("key", "value"), ("key2", "value2")]),  #992 (line in Coconut source)
            b"123-0"),  #993 (line in Coconut source)
        (Redis.xadd("{same}other", "456", [("key1", "value1"),]), b"456-0"), (  #995 (line in Coconut source)
            Redis.xaddOpts("{same}third", "*", [("k", "v"),], trimmed(Redis.TrimExact())),  #997 (line in Coconut source)
            okay), (  #998 (line in Coconut source)
            Redis.xaddOpts(  #1001 (line in Coconut source)
                "{same}third", "*", [("k", "v"),], trimmed(Redis.TrimApprox(nothing))),  #1002 (line in Coconut source)
            okay),  #1004 (line in Coconut source)
        (Redis.xread([("{same}stream", "0"), ("{same}other", "0")]), Just([  #1006 (line in Coconut source)
            Redis.XReadResponse(  #1007 (line in Coconut source)
                b"{same}stream", [record(123, (b"key", b"value"), (b"key2", b"value2")),]),  #1008 (line in Coconut source)
            Redis.XReadResponse(b"{same}other", [record(456, (b"key1", b"value1")),])])),  #1010 (line in Coconut source)
        (Redis.xread([("{same}stream", "123"),]), nothing),  #1012 (line in Coconut source)
        (Redis.xlen("{same}stream"), 1)])  #1013 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xadd_read)  #985 (line in Coconut source)


@needs_server  #1017 (line in Coconut source)
def test_xgroups(conn: Redis.Connection) -> None:  #1018 (line in Coconut source)
    first = record(121, (b"key1", b"value1"))  #1019 (line in Coconut source)
    second = record(122, (b"key2", b"value2"))  #1020 (line in Coconut source)
    checked(conn, [  #1021 (line in Coconut source)
        *added("stream", [121, 122]),  #1022 (line in Coconut source)
        (Redis.xgroupCreate("stream", "group", "0"), Redis.Ok()),  #1023 (line in Coconut source)
        (Redis.xgroupCreateOpts("new", "group", "0", Redis.defaultXGroupCreateOpts._replace(  #1024 (line in Coconut source)
            xGroupCreateMkStream=True, xGroupCreateEntriesRead=Just("1234")))  #1025 (line in Coconut source)
        , Redis.Ok()), (  #1026 (line in Coconut source)
            Redis.xreadGroupOpts("group", "one", [("stream", ">"),], (  #1028 (line in Coconut source)
                Redis.defaultXReadGroupOpts._replace(xReadGroupCount=Just(1))))  #1029 (line in Coconut source)
            , Just([Redis.XReadResponse(b"stream", [first,]),])), (  #1030 (line in Coconut source)
            Redis.xreadGroup("group", "two", [("stream", ">"),]),  #1033 (line in Coconut source)
            Just([Redis.XReadResponse(b"stream", [second,]),])),  #1034 (line in Coconut source)
        (Redis.xreadGroup("group", "two", [("stream", ">"),]), nothing), (  #1036 (line in Coconut source)
            Redis.xpendingSummary("stream", "group"),  #1038 (line in Coconut source)
            Redis.XPendingSummaryResponse(  #1039 (line in Coconut source)
                2, b"121-0", b"122-0", [(b"one", 1), (b"two", 1)])), (  #1040 (line in Coconut source)
            Redis.xpendingDetail(  #1044 (line in Coconut source)
                "stream", "group", "121", "121", 10, Redis.defaultXPendingDetailOpts),  #1045 (line in Coconut source)
            lambda found: [(x.messageId, x.consumer) for x in found] == [(b"121-0", b"one"),]), (  #1047 (line in Coconut source)
            Redis.xclaim("stream", "group", "two", 0, Redis.defaultXClaimOpts, ["121",]),  #1050 (line in Coconut source)
            [first,]), (  #1051 (line in Coconut source)
            Redis.xclaimJustIds(  #1054 (line in Coconut source)
                "stream", "group", "two", 0, Redis.defaultXClaimOpts, ["121",]),  #1055 (line in Coconut source)
            [b"121-0",]), (  #1057 (line in Coconut source)
            Redis.xautoclaim("stream", "group", "three", 0, "0"),  #1060 (line in Coconut source)
            Redis.XAutoclaimResult(b"0-0", [first, second], [])), (  #1061 (line in Coconut source)
            Redis.xautoclaimJustIds("stream", "group", "three", 0, "0"),  #1064 (line in Coconut source)
            Redis.XAutoclaimResult(b"0-0", [b"121-0", b"122-0"], [])),  #1065 (line in Coconut source)
        (Redis.xack("stream", "group", ["121", "122"]), 2),  #1067 (line in Coconut source)
        (Redis.xgroupDelConsumer("stream", "group", "three"), 0),  #1068 (line in Coconut source)
        (Redis.xgroupDestroy("stream", "group"), True)])  #1069 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xgroups)  #1017 (line in Coconut source)


@needs_server  #1073 (line in Coconut source)
def test_xinfo(conn: Redis.Connection) -> None:  #1074 (line in Coconut source)
    checked(conn, [  #1075 (line in Coconut source)
        *added("stream", [121, 122]),  #1076 (line in Coconut source)
        (Redis.xgroupCreate("stream", "group", "0"), Redis.Ok()),  #1077 (line in Coconut source)
        (Redis.xreadGroup("group", "one", [("stream", ">"),]), okay), (  #1078 (line in Coconut source)
            Redis.xinfoConsumers("stream", "group"),  #1080 (line in Coconut source)
            lambda found: [  #1081 (line in Coconut source)
                (x.xinfoConsumerName, x.xinfoConsumerNumPendingMessages) for x in found  #1082 (line in Coconut source)
            ] == [(b"one", 2),]), (  #1083 (line in Coconut source)
            Redis.xinfoGroups("stream"),  #1086 (line in Coconut source)
            lambda found: [(  #1087 (line in Coconut source)
                    x.xinfoGroupsGroupName,  #1089 (line in Coconut source)
                    x.xinfoGroupsNumConsumers,  #1090 (line in Coconut source)
                    x.xinfoGroupsNumPendingMessages)  #1091 (line in Coconut source)
                for x in found  #1093 (line in Coconut source)
            ] == [(b"group", 1, 2),]), (  #1094 (line in Coconut source)
            Redis.xinfoStream("stream"),  #1097 (line in Coconut source)
            lambda info: (  #1098 (line in Coconut source)
                info.xinfoStreamLength == 2 and info.xinfoStreamNumGroups == 1  #1099 (line in Coconut source)
                and info.xinfoStreamFirstEntry == record(121, (b"key1", b"value1"))))])  #1100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xinfo)  #1073 (line in Coconut source)


@needs_server  #1106 (line in Coconut source)
def test_xrange(conn: Redis.Connection) -> None:  #1107 (line in Coconut source)
    second = record(122, (b"key2", b"value2"))  #1108 (line in Coconut source)
    third = record(123, (b"key3", b"value3"))  #1109 (line in Coconut source)
    checked(conn, [  #1110 (line in Coconut source)
        *added("stream", [121, 122, 123, 124]),  #1111 (line in Coconut source)
        (Redis.xrange("stream", "122", "123", nothing), [second, third]),  #1112 (line in Coconut source)
        (Redis.xrange("stream", "122", "123", Just(1)), [second,]),  #1113 (line in Coconut source)
        (Redis.xrevRange("stream", "123", "122", nothing), [third, second])])  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xrange)  #1106 (line in Coconut source)


@needs_server  #1118 (line in Coconut source)
@_coconut_tco  #1119 (line in Coconut source)
def test_xdel_trim(conn: Redis.Connection) -> None:  #1119 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1119 (line in Coconut source)
        *added("stream", [121, 122, 123, 124, 125]),  #1120 (line in Coconut source)
        (Redis.xdel("stream", ["122",]), 1),  #1121 (line in Coconut source)
        (Redis.xlen("stream"), 4),  #1122 (line in Coconut source)
        (Redis.xtrim("stream", Redis.trimOpts(Redis.TrimMaxlen(2), Redis.TrimExact())), 2), (  #1123 (line in Coconut source)
            Redis.xtrim("stream", Redis.trimOpts(Redis.TrimMinId("125"), Redis.TrimExact())),  #1125 (line in Coconut source)
            1)])  #1126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xdel_trim)  #1118 (line in Coconut source)


@needs_server  #1131 (line in Coconut source)
@_coconut_tco  #1132 (line in Coconut source)
def test_server(conn: Redis.Connection) -> None:  #1132 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1132 (line in Coconut source)
        (Redis.time, lambda now: abs(now[0] - time.time()) < 5),  #1133 (line in Coconut source)
        (Redis.slaveof("no", "one"), Redis.Ok()),  #1134 (line in Coconut source)
        (Redis.dbsize, 0),  #1135 (line in Coconut source)
        (Redis.save, Redis.Ok()),  #1136 (line in Coconut source)
        (Redis.lastsave, okay),  #1137 (line in Coconut source)
        (Redis.info, (_coconut_partial(_coconut_in, b"redis_version"))),  #1138 (line in Coconut source)
        (Redis.set("key", "value"), Redis.Ok()),  #1139 (line in Coconut source)
        (Redis.debugObject("key"), (_coconut_partial(_coconut_in, b"encoding:embstr"))),  #1140 (line in Coconut source)
        (Redis.clientId, okay),  #1141 (line in Coconut source)
        (Redis.clientUnpause, Redis.Ok())])  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_server)  #1131 (line in Coconut source)


@needs_server  #1146 (line in Coconut source)
@_coconut_tco  #1147 (line in Coconut source)
def test_hashes(conn: Redis.Connection) -> None:  #1147 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1147 (line in Coconut source)
        (Redis.hset("key", [("field", "another"),]), 1),  #1148 (line in Coconut source)
        (Redis.hset("key", [("field", "another"),]), 0),  #1149 (line in Coconut source)
        (Redis.hset("key", [("field", "value"),]), 0),  #1150 (line in Coconut source)
        (Redis.hsetnx("key", "field", "value"), False),  #1151 (line in Coconut source)
        (Redis.hexists("key", "field"), True),  #1152 (line in Coconut source)
        (Redis.hlen("key"), 1),  #1153 (line in Coconut source)
        (Redis.hget("key", "field"), Just(b"value")),  #1154 (line in Coconut source)
        (Redis.hmget("key", ["field", "-"]), [Just(b"value"), nothing]),  #1155 (line in Coconut source)
        (Redis.hgetall("key"), [(b"field", b"value"),]),  #1156 (line in Coconut source)
        (Redis.hkeys("key"), [b"field",]),  #1157 (line in Coconut source)
        (Redis.hvals("key"), [b"value",]),  #1158 (line in Coconut source)
        (Redis.hdel("key", ["field",]), 1),  #1159 (line in Coconut source)
        (Redis.hmset("key", [("field", "40"),]), Redis.Ok()),  #1160 (line in Coconut source)
        (Redis.hincrby("key", "field", 2), 42),  #1161 (line in Coconut source)
        (Redis.hincrbyfloat("key", "field", 2), 44)])  #1162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashes)  #1146 (line in Coconut source)


@needs_server  #1166 (line in Coconut source)
@_coconut_tco  #1167 (line in Coconut source)
def test_hyper_log_log(conn: Redis.Connection) -> None:  #1167 (line in Coconut source)
    return _coconut_tail_call_of(checked)(conn, [  #1167 (line in Coconut source)
        (Redis.pfadd("{same}hll1", ["a",]), 1),  #1168 (line in Coconut source)
        (Redis.pfcount(["{same}hll1",]), 1),  #1169 (line in Coconut source)
        (Redis.pfadd("{same}hll1", ["a",]), 0),  #1170 (line in Coconut source)
        (Redis.pfadd("{same}hll2", ["b",]), 1),  #1171 (line in Coconut source)
        (Redis.pfcount(["{same}hll1", "{same}hll2"]), 2),  #1172 (line in Coconut source)
        (Redis.pfmerge("{same}hll3", ["{same}hll1", "{same}hll2"]), b"OK"),  #1173 (line in Coconut source)
        (Redis.pfcount(["{same}hll3",]), 2)])  #1174 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hyper_log_log)  #1166 (line in Coconut source)


@needs_server  #1181 (line in Coconut source)
def test_authentication(server: T.Any, conn: Redis.Connection) -> None:  #1182 (line in Coconut source)
    connected = lambda **options: unIO(Redis.withCheckedConnect(  #1183 (line in Coconut source)
        server.info._replace(**options), lambda opened: Redis.runRedis(opened, ping)))  #1184 (line in Coconut source)
    checked(conn, [(Redis.configSet("requirepass", "pass"), Redis.Ok()),])  #1186 (line in Coconut source)
    assert connected(connectAuth=Just("pass")) == Right(Redis.Pong())  #1187 (line in Coconut source)
    denied = connected()  #1188 (line in Coconut source)
    checked(conn, [  #1189 (line in Coconut source)
        (Redis.auth("pass"), Redis.Ok()),  #1190 (line in Coconut source)
        (Redis.configSet("requirepass", ""), Redis.Ok())])  #1191 (line in Coconut source)
    assert "NOAUTH" in repr(denied)  #1193 (line in Coconut source)
    # (now, there's no password)
    unexpected = raised(lambda: connected(connectAuth=Just("pass")))  #1195 (line in Coconut source)
    assert (isinstance)(unexpected, Redis.ConnectAuthError)  #1196 (line in Coconut source)
    assert b"without any password configured" in unexpected.args[0].message, TYPE_CHECKING or _coconut_assert_msg('b"without any password configured" in unexpected.args[0].message', 'unexpected.args[0].message', unexpected.args[0].message)  #1197 (line in Coconut source)
    allowed = ["ACL", "SETUSER", "test", "on", ">pass", "~*", "&*", "+@all"]  #1198 (line in Coconut source)
    checked(conn, [(Redis.sendRequest(Redis.Status, allowed), Redis.Ok()),])  #1199 (line in Coconut source)
    test = dict(connectAuth=Just("pass"), connectUsername=Just("test"))  #1200 (line in Coconut source)
    assert connected(**test) == Right(Redis.Pong())  #1201 (line in Coconut source)
    wrong = raised(  #1202 (line in Coconut source)
        lambda: connected(connectAuth=Just("pass"), connectUsername=Just("other")))  #1203 (line in Coconut source)
    assert (isinstance)(wrong, Redis.ConnectAuthError)  #1205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_authentication)  #1181 (line in Coconut source)


@needs_server  #1208 (line in Coconut source)
def test_databases(server: T.Any, conn: Redis.Connection) -> None:  #1209 (line in Coconut source)
    checked(conn, [(Redis.set("connect", "value"), Redis.Ok()),])  #1210 (line in Coconut source)
    connected = lambda database: unIO(Redis.withCheckedConnect(  #1211 (line in Coconut source)
        server.info._replace(connectDatabase=database),  #1212 (line in Coconut source)
        lambda opened: Redis.runRedis(opened, Redis.get("connect"))))  #1213 (line in Coconut source)
    assert connected(0) == Right(Just(b"value"))  #1215 (line in Coconut source)
    assert connected(1) == Right(nothing)  #1216 (line in Coconut source)
    assert (isinstance)(raised(lambda: connected(100)), Redis.ConnectSelectError)  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases)  #1208 (line in Coconut source)


@needs_server  #1220 (line in Coconut source)
def test_quit(server: T.Any) -> None:  #1221 (line in Coconut source)
    conn = unIO(Redis.connect(server.info._replace(connectMaxConnections=1)))  #1222 (line in Coconut source)
    checked(conn, [(Redis.quit, Redis.Ok()),])  #1223 (line in Coconut source)
    # (its connection is gone, which is noticed by whoever uses it next, once)
    assert (isinstance)(raised(lambda: run(conn, ping)), Redis.ConnectionLostException)  #1225 (line in Coconut source)
    checked(conn, [(ping, Redis.Pong()),])  #1226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quit)  #1220 (line in Coconut source)


def test_no_server() -> None:  #1229 (line in Coconut source)
    info = Redis.defaultConnectInfo._replace(  #1230 (line in Coconut source)
        connectAddr=Redis.ConnectAddrHostPort("127.0.0.1", free_port()))  #1231 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(Redis.checkedConnect(info))), OSError)  #1233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_server)  #1229 (line in Coconut source)


@needs_server  #1236 (line in Coconut source)
def test_shared_between_threads(conn: Redis.Connection) -> None:  #1237 (line in Coconut source)
    @_coconut_tco  #1238 (line in Coconut source)
    def added(n: int) -> T.Any:  #1238 (line in Coconut source)
        return _coconut_tail_call_of(run)(conn, mapM(lambda _: Redis.incr("count"), range(100)))  #1238 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"int": lambda: int, "T": lambda: T})  #1238 (line in Coconut source)


    with thread_map.multiple_sequential_calls(max_workers=8):  #1239 (line in Coconut source)
        replies = list(thread_map(added, range(16)))  #1240 (line in Coconut source)
    assert sorted((reply.x for reply in flatten(replies))) == list(range(1, 1601))  #1241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shared_between_threads)  #1236 (line in Coconut source)


def test_urls() -> None:  #1244 (line in Coconut source)
    parsed = lambda url: (fmap)(lambda info: (  #1245 (line in Coconut source)
        info.connectAddr, info.connectUsername, info.connectAuth, info.connectDatabase),  #1246 (line in Coconut source)
        Redis.parseConnectInfo(url))  #1245 (line in Coconut source)
    assert parsed("redis://username:password@host:42/2") == Right(  #1248 (line in Coconut source)
        (Redis.ConnectAddrHostPort("host", 42), Just("username"), Just("password"), 2))  #1249 (line in Coconut source)
    assert parsed("redis://:password@host") == Right(  #1251 (line in Coconut source)
        (Redis.ConnectAddrHostPort("host", 6379), nothing, Just("password"), 0))  #1252 (line in Coconut source)
    assert parsed("redis://") == Right(  #1254 (line in Coconut source)
        (Redis.ConnectAddrHostPort("localhost", 6379), nothing, nothing, 0))  #1255 (line in Coconut source)
    assert (  #1257 (line in Coconut source)
        either(  #1258 (line in Coconut source)
            const(nothing), ((lambda _coconut_obj: _coconut_obj.connectTLSParams) if TYPE_CHECKING else _coconut.operator.attrgetter("connectTLSParams")), Redis.parseConnectInfo("rediss://host"))  #1259 (line in Coconut source)
        != nothing)  #1261 (line in Coconut source)
    assert parsed("redis-socket:///path/to.sock?database=2") == Right(  #1263 (line in Coconut source)
        (Redis.ConnectAddrUnixSocket("/path/to.sock"), nothing, nothing, 2))  #1264 (line in Coconut source)
    assert parsed("http://host") == Left("Wrong scheme http:")  #1266 (line in Coconut source)
    assert (isinstance)(parsed("redis://host/two"), Left)  #1267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urls)  #1244 (line in Coconut source)


@needs_server  #1270 (line in Coconut source)
def test_hooks(server: T.Any) -> None:  #1271 (line in Coconut source)
    seen: T.List[str] = []  #1272 (line in Coconut source)
    noted = lambda name: (lambda hooked: lambda x: (seqM)(IO(lambda: seen.append(name)), hooked(x)))  #1273 (line in Coconut source)
    hooks = Redis.Hooks(  #1274 (line in Coconut source)
        sendRequestHook=noted("request"),  #1275 (line in Coconut source)
        sendPubSubHook=noted("pubsub"),  #1276 (line in Coconut source)
        callbackHook=noted("callback"),  #1277 (line in Coconut source)
        sendHook=noted("send"),  #1278 (line in Coconut source)
        receiveHook=lambda received: (seqM)(IO(lambda: seen.append("receive")), received))  #1279 (line in Coconut source)
    conn = unIO(Redis.connect(server.info._replace(connectHooks=hooks)))  #1281 (line in Coconut source)
    counts = lambda: dict(collectby(ident, seen, reduce_func=(_coconut.operator.add), value_func=const(1)))  #1282 (line in Coconut source)
    checked(conn, [(Redis.flushdb, Redis.Ok()), (Redis.set("key", "value"), Redis.Ok())])  #1283 (line in Coconut source)
    assert counts() == dict(request=2, send=2, receive=2)  #1284 (line in Coconut source)

    with meanwhile(lambda: publish_soon(conn, "hooks", "hi")):  #1286 (line in Coconut source)
        unIO(Redis.runRedis(conn, Redis.pubSub(  #1287 (line in Coconut source)
            Redis.subscribe(["hooks",]), lambda _: pure(Redis.unsubscribe(["hooks",])))))  #1288 (line in Coconut source)
    assert counts()["pubsub"] == 2 and counts()["callback"] == 1  #1290 (line in Coconut source)


# Publishing and subscribing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hooks)  #1270 (line in Coconut source)


class meanwhile():  #1296 (line in Coconut source)
    """Do something in another thread, while a with block runs."""  #1297 (line in Coconut source)

    def __init__(self, func: _coconut.typing.Callable[[], T.Any]) -> None:  #1299 (line in Coconut source)
        self.thread = threading.Thread(target=func)  # NOQA (which thread it is)  #1300 (line in Coconut source)


    def __enter__(self) -> None:  #1302 (line in Coconut source)
        self.thread.start()  #1303 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #1305 (line in Coconut source)
        self.thread.join(10)  #1306 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1306 (line in Coconut source)

def publish_soon(conn: Redis.Connection, channel: str, message: str) -> None:  #1309 (line in Coconut source)
    """Publish something, as soon as someone listens to its channel."""  #1310 (line in Coconut source)
    while run(conn, Redis.publish(channel, message)) == Right(0):  #1311 (line in Coconut source)
        time.sleep(0.01)  #1312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish_soon)  #1309 (line in Coconut source)


@needs_server  #1315 (line in Coconut source)
def test_pub_sub(conn: Redis.Connection) -> None:  #1316 (line in Coconut source)
    received: T.List[Redis.Message] = []  #1317 (line in Coconut source)

    @do  #1319 (line in Coconut source)
    async def callback(message: Redis.Message) -> IO[Redis.PubSub]:  #1320 (line in Coconut source)
        await IO(lambda: received.append(message))  #1321 (line in Coconut source)
        _coconut_case_match_to_1 = message  #1322 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #1323 (line in Coconut source)
        if TYPE_CHECKING:  #1323 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1323 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Redis.ChannelMessage):  #1323 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Redis.ChannelMessage, 'Redis.ChannelMessage', 2)  # type: _coconut_matched_fields  #1323 (line in Coconut source)
            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == b"chan1"):  #1323 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1323 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1323 (line in Coconut source)
            if TYPE_CHECKING:  #1323 (line in Coconut source)
                try: assert _coconut.isinstance(message, Redis.ChannelMessage)  #1323 (line in Coconut source)
                finally: pass  #1323 (line in Coconut source)
            changes = ((mappend)(Redis.unsubscribe(["chan1",]), Redis.subscribe(["chan2",])))  #1324 (line in Coconut source)
        else:  #1326 (line in Coconut source)
            if TYPE_CHECKING:  #1326 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1326 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Redis.ChannelMessage):  #1326 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Redis.ChannelMessage, 'Redis.ChannelMessage', 2)  # type: _coconut_matched_fields  #1326 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #1326 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #1326 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #1326 (line in Coconut source)
                if TYPE_CHECKING:  #1326 (line in Coconut source)
                    try: assert _coconut.isinstance(message, Redis.ChannelMessage)  #1326 (line in Coconut source)
                    finally: pass  #1326 (line in Coconut source)
                changes = Redis.unsubscribe(["chan2",])  #1326 (line in Coconut source)
            else:  #1327 (line in Coconut source)
                if TYPE_CHECKING:  #1327 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1327 (line in Coconut source)
                    try: assert not _coconut.isinstance(message, _coconut.unhandled_data_type(Redis.ChannelMessage, 2)[0] or Redis.ChannelMessage)  #1327 (line in Coconut source)
                    finally: pass  #1327 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Redis.PMessage):  #1327 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Redis.PMessage, 'Redis.PMessage', 3)  # type: _coconut_matched_fields  #1327 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #1327 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #1327 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #1327 (line in Coconut source)
                    if TYPE_CHECKING:  #1327 (line in Coconut source)
                        try: assert _coconut.isinstance(message, Redis.PMessage)  #1327 (line in Coconut source)
                        finally: pass  #1327 (line in Coconut source)
                    changes = Redis.punsubscribe([])  #1327 (line in Coconut source)
                else:  #1322 (line in Coconut source)
                    raise _coconut_MatchError('changes = match message:', _coconut_case_match_to_1)  #1322 (line in Coconut source)

        return pure(changes)  #1328 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(callback, None, lambda: {"Redis": lambda: Redis, "IO": lambda: IO})  #1319 (line in Coconut source)


    def publish() -> None:  #1330 (line in Coconut source)
        for_each = _coconut_base_compose(Redis.publish, (_coconut_partial(run, conn), 0, False))  #1331 (line in Coconut source)
        publish_soon(conn, "chan1", "hello")  #1332 (line in Coconut source)
        publish_soon(conn, "chan2", "there")  #1333 (line in Coconut source)
        for_each("pattern:x", "world")  #1334 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish)  #1330 (line in Coconut source)


    with meanwhile(publish):  #1336 (line in Coconut source)
        run(conn, Redis.pubSub(  #1337 (line in Coconut source)
            (mappend)(Redis.subscribe(["chan1",]), Redis.psubscribe(["pattern:*",])),  #1338 (line in Coconut source)
            callback))  #1339 (line in Coconut source)
    assert received == [  #1341 (line in Coconut source)
        Redis.ChannelMessage(b"chan1", b"hello"),  #1342 (line in Coconut source)
        Redis.ChannelMessage(b"chan2", b"there"),  #1343 (line in Coconut source)
        Redis.PMessage(b"pattern:*", b"pattern:x", b"world")]  #1344 (line in Coconut source)
    # (this doesn't wait for anything)
    assert run(conn, Redis.pubSub(mempty, callback)) == ()  #1347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pub_sub)  #1315 (line in Coconut source)


class Listening():  #1350 (line in Coconut source)
    """A controller whose callbacks are called for as long as a with block runs."""  #1351 (line in Coconut source)

    def __init__(  #1353 (line in Coconut source)
        self,  #1354 (line in Coconut source)
        conn: Redis.Connection,  #1355 (line in Coconut source)
        channels: Pairs=(),  #1356 (line in Coconut source)
        patterns: Pairs=()  #1357 (line in Coconut source)
        ) -> None:  #1358 (line in Coconut source)
        self.conn = conn  # NOQA (which connection it is)  #1359 (line in Coconut source)
        self.ctrl = unIO(Redis.newPubSubController(channels, patterns))  # NOQA (which it is)  #1360 (line in Coconut source)
        self.loaded = threading.Event()  # NOQA (which it is)  #1361 (line in Coconut source)
        self.thread = unIO(async_(Redis.pubSubForever(conn, self.ctrl, IO(self.loaded.set))))  # NOQA (which it is)  #1362 (line in Coconut source)


    def __enter__(self) -> T.Any:  #1366 (line in Coconut source)
        assert self.loaded.wait(10)  #1367 (line in Coconut source)
        return self  #1368 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #1370 (line in Coconut source)
        unIO(cancel(self.thread))  #1371 (line in Coconut source)


    def says(self, channel: str, message: str) -> None:  #1373 (line in Coconut source)
        run(self.conn, Redis.publish(channel, message))  #1374 (line in Coconut source)


    def channels(self) -> set[bytes]:  #1376 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #1377 (line in Coconut source)
        return set(run(self.conn, Redis.sendRequest(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["PUBSUB", "CHANNELS"])).x)  #1377 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1377 (line in Coconut source)

def into(messages: queue.Queue[T.Any], label: str) -> T.Any:  #1380 (line in Coconut source)
    """A callback that notes what it's called with."""  #1381 (line in Coconut source)
    return lambda *args: IO(lambda: messages.put((label, *args)))  #1382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(into)  #1380 (line in Coconut source)


def next_messages(messages: queue.Queue[T.Any], n: int) -> set[T.Any]:  #1385 (line in Coconut source)
    return set((messages.get(timeout=10) for _ in range(n)))  #1386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_messages)  #1385 (line in Coconut source)


@needs_server  #1389 (line in Coconut source)
def test_controller(conn: Redis.Connection) -> None:  #1390 (line in Coconut source)
    messages: queue.Queue[T.Any] = queue.Queue()  #1391 (line in Coconut source)
    first = lambda label: into(messages, label)  #1392 (line in Coconut source)
    with Listening(  #1393 (line in Coconut source)
        conn,  #1394 (line in Coconut source)
        [("foo1", first("Foo1")), ("foo2", first("Foo2"))],  #1395 (line in Coconut source)
        [("bar1:*", first("Bar1")), ("bar2:*", first("Bar2"))]  #1396 (line in Coconut source)
        ) as listening:  #1397 (line in Coconut source)
        ctrl = listening.ctrl  #1398 (line in Coconut source)
        assert listening.channels() == {b"foo1", b"foo2"}  #1399 (line in Coconut source)
        listening.says("foo1", "Hello")  #1400 (line in Coconut source)
        assert next_messages(messages, 1) == {("Foo1", b"Hello")}  #1401 (line in Coconut source)
        listening.says("bar2:zzz", "World")  #1402 (line in Coconut source)
        assert next_messages(messages, 1) == {("Bar2", b"bar2:zzz", b"World")}  #1403 (line in Coconut source)

        # subscribe to some of them again
        unIO(Redis.addChannelsAndWait(  #1406 (line in Coconut source)
            ctrl, [("foo1", first("NewFoo1")),], [("bar1:*", first("NewBar1")),]))  #1407 (line in Coconut source)
        assert listening.channels() == {b"foo1", b"foo2"}  #1409 (line in Coconut source)
        listening.says("foo1", "abcdef")  #1410 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1411 (line in Coconut source)
            ("Foo1", b"abcdef"), ("NewFoo1", b"abcdef")}  #1412 (line in Coconut source)

        # and unsubscribe
        unIO(  #1416 (line in Coconut source)
            Redis.removeChannelsAndWait(ctrl, ["foo1", "unused"], ["bar1:*", "unused:*"]))  #1417 (line in Coconut source)
        assert listening.channels() == {b"foo2"}  #1419 (line in Coconut source)
        listening.says("bar1:x", "nobody")  #1420 (line in Coconut source)
        listening.says("foo2", "12345")  #1421 (line in Coconut source)
        listening.says("bar2:aaa", "0987")  #1422 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1423 (line in Coconut source)
            ("Foo2", b"12345"), ("Bar2", b"bar2:aaa", b"0987")}  #1424 (line in Coconut source)
        assert unIO(Redis.currentChannels(ctrl)) == [b"foo2",]  #1426 (line in Coconut source)
        assert unIO(Redis.currentPChannels(ctrl)) == [b"bar2:*",]  #1427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_controller)  #1389 (line in Coconut source)


@needs_server  #1430 (line in Coconut source)
def test_unregister(conn: Redis.Connection) -> None:  #1431 (line in Coconut source)
    messages: queue.Queue[T.Any] = queue.Queue()  #1432 (line in Coconut source)
    with Listening(conn) as listening:  #1433 (line in Coconut source)
        add = _coconut_base_compose(_coconut_partial(Redis.addChannelsAndWait, listening.ctrl), (unIO, 0, False))  #1434 (line in Coconut source)
        label = _coconut_partial(into, messages)  #1435 (line in Coconut source)
        add([("abc", label("Abc")), ("xyz", label("Xyz"))], [("def:*", label("Def")),])  #1436 (line in Coconut source)
        unregister = add(  #1437 (line in Coconut source)
            [("abc", label("Abc2")), ("123", label("123"))],  #1438 (line in Coconut source)
            [("def:*", label("Def2")), ("890:*", label("890"))])  #1439 (line in Coconut source)
        assert listening.channels() == {b"abc", b"xyz", b"123"}  #1441 (line in Coconut source)
        listening.says("abc", "World")  #1442 (line in Coconut source)
        assert next_messages(messages, 2) == {("Abc", b"World"), ("Abc2", b"World")}  #1443 (line in Coconut source)
        listening.says("def:b", "World3")  #1444 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1445 (line in Coconut source)
            ("Def", b"def:b", b"World3"), ("Def2", b"def:b", b"World3")}  #1446 (line in Coconut source)
        unIO(unregister)  #1448 (line in Coconut source)
        deadline = time.monotonic() + 10  #1449 (line in Coconut source)
        while listening.channels() != {b"abc", b"xyz"} and time.monotonic() < deadline:  #1450 (line in Coconut source)
            time.sleep(0.01)  #1451 (line in Coconut source)
        listening.says("abc", "World5")  #1452 (line in Coconut source)
        listening.says("def:c", "World6")  #1453 (line in Coconut source)
        assert next_messages(messages, 2) == {  #1454 (line in Coconut source)
            ("Abc", b"World5"), ("Def", b"def:c", b"World6")}  #1455 (line in Coconut source)
        assert messages.empty()  #1457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unregister)  #1430 (line in Coconut source)


@needs_server  #1460 (line in Coconut source)
def test_error_in_callback(conn: Redis.Connection) -> None:  #1461 (line in Coconut source)
    fails = _coconut_base_compose(ValueError, (throwIO, 0, False))  #1462 (line in Coconut source)
    with Listening(conn, [("foo", fails),]) as listening:  #1463 (line in Coconut source)
        listening.says("foo", "Hello")  #1464 (line in Coconut source)
        result = unIO(waitCatch(listening.thread))  #1465 (line in Coconut source)
    assert (isinstance)(result, Left)  #1466 (line in Coconut source)
    assert repr(result.x) == repr(ValueError(b"Hello"))  #1467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_in_callback)  #1460 (line in Coconut source)


def test_pending_channels() -> None:  #1470 (line in Coconut source)
    ctrl = unIO(Redis.newPubSubController([], []))  #1471 (line in Coconut source)
    ignore = lambda *_: pure(())  #1472 (line in Coconut source)
    unIO(Redis.addChannels(ctrl, [("chan", ignore),], [("pattern:*", ignore),]))  #1473 (line in Coconut source)
    assert unIO(Redis.pendingChannels(ctrl)) == {b"chan"}  #1474 (line in Coconut source)
    assert unIO(Redis.pendingPatternChannels(ctrl)) == {b"pattern:*"}  #1475 (line in Coconut source)
    unIO(Redis.removeChannels(ctrl, ["chan",], ["pattern:*",]))  #1476 (line in Coconut source)
    assert not unIO(Redis.pendingChannels(ctrl))  #1477 (line in Coconut source)
    assert not unIO(Redis.pendingPatternChannels(ctrl))  #1478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pending_channels)  #1470 (line in Coconut source)


@needs_server  #1481 (line in Coconut source)
def test_with_pub_sub(conn: Redis.Connection) -> None:  #1482 (line in Coconut source)
    with meanwhile(lambda: publish_soon(conn, "foo9", "bar")):  #1483 (line in Coconut source)
        received = unIO(Redis.withPubSub(conn, ["foo9",], ["foo1*",], atomically))  #1484 (line in Coconut source)
    assert received == Redis.ChannelMessage(b"foo9", b"bar")  #1485 (line in Coconut source)
    with meanwhile(lambda: publish_soon(conn, "foo100", "bar")):  #1486 (line in Coconut source)
        received_too = unIO(Redis.withPubSub(conn, ["foo9",], ["foo1*",], atomically))  #1487 (line in Coconut source)
    assert received_too == Redis.PMessage(b"foo1*", b"foo100", b"bar")  #1488 (line in Coconut source)
    waited = Redis.withPubSub(  #1489 (line in Coconut source)
        conn, ["foo9",], [], lambda fetch: timeout(50000, atomically(fetch)))  #1490 (line in Coconut source)
    assert unIO(waited) == nothing  #1492 (line in Coconut source)


# Clusters, and sentinels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_pub_sub)  #1481 (line in Coconut source)


def test_hash_slots() -> None:  #1498 (line in Coconut source)
    # (from the cluster specification)
    assert Redis.keyToSlot(b"123456789") == 0x31C3  #1500 (line in Coconut source)
    assert Redis.keyToSlot(b"{user1000}.following") == Redis.keyToSlot(  #1501 (line in Coconut source)
        b"{user1000}.followers")  #1502 (line in Coconut source)
    assert Redis.keyToSlot(b"foo{{bar}}zap") == Redis.keyToSlot(b"{bar")  #1504 (line in Coconut source)
    assert Redis.keyToSlot(b"foo{}{bar}") != Redis.keyToSlot(b"bar")  #1505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hash_slots)  #1498 (line in Coconut source)


def test_keys_for_request() -> None:  #1508 (line in Coconut source)
    infos = newInfoMap([  #1509 (line in Coconut source)
        CommandInfo(b"get", Required(2), [], 1, LastKeyPosition(1), 1),  #1510 (line in Coconut source)
        CommandInfo(b"mset", MinimumRequired(3), [], 1, UnlimitedKeys(0), 2),  #1511 (line in Coconut source)
        CommandInfo(b"blpop", MinimumRequired(3), [], 1, UnlimitedKeys(1), 1),  #1512 (line in Coconut source)
        CommandInfo(b"ping", MinimumRequired(1), [], 0, LastKeyPosition(0), 0)])  #1513 (line in Coconut source)
    keys = lambda line: keysForRequest(infos, line.encode().split())  #1515 (line in Coconut source)
    assert keys("GET a") == Just([b"a",])  #1516 (line in Coconut source)
    assert keys("mset a 1 b 2") == Just([b"a", b"b"])  #1517 (line in Coconut source)
    assert keys("BLPOP a b 5") == Just([b"a", b"b"])  #1518 (line in Coconut source)
    assert keys("PING") == Just([])  #1519 (line in Coconut source)
    assert keys("OBJECT encoding a") == Just([b"a",])  #1520 (line in Coconut source)
    assert keys("EVAL script 2 a b c") == Just([b"a", b"b"])  #1521 (line in Coconut source)
    assert keys("ZUNION 2 a b WEIGHTS 1 2") == Just([b"a", b"b"])  #1522 (line in Coconut source)
    assert keys("XREAD COUNT 2 STREAMS a b 0 0") == Just([b"a", b"b"])  #1523 (line in Coconut source)
    assert keys("XREADGROUP GROUP g c STREAMS a >") == Just([b"a",])  #1524 (line in Coconut source)
    assert keys("UNHEARD of") == nothing  #1525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys_for_request)  #1508 (line in Coconut source)


@pytest.fixture(scope="module")  #1528 (line in Coconut source)
def cluster(tmp_path_factory: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1529 (line in Coconut source)
    """Three nodes that have a third of the slots each."""  #1530 (line in Coconut source)
    if SERVER is None:  #1531 (line in Coconut source)
        pytest.skip("there's no redis-server")  #1532 (line in Coconut source)
    buses = [free_port() for _ in range(3)]  #1533 (line in Coconut source)
    servers = [  #1534 (line in Coconut source)
        Server(  #1535 (line in Coconut source)
            tmp_path_factory.mktemp("node"), "--cluster-enabled", "yes",  #1536 (line in Coconut source)
            "--cluster-port", str(bus)  #1537 (line in Coconut source)
        ) for bus in buses]  #1538 (line in Coconut source)
    with servers[0], servers[1], servers[2]:  #1540 (line in Coconut source)
        says = lambda server, *args: unIO(Redis.withConnect(  #1541 (line in Coconut source)
            server.info,  #1542 (line in Coconut source)
            lambda conn: Redis.runRedis(  #1543 (line in Coconut source)
                conn, Redis.sendRequest(Redis.Reply, ["CLUSTER", *args]))))  #1544 (line in Coconut source)
        for_each = lambda func: list(map(func, enumerate(servers)))  #1547 (line in Coconut source)
        if TYPE_CHECKING:  #1548 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(says(  #1548 (line in Coconut source)
                server, "ADDSLOTSRANGE", 5461 * i, 16383 if i == 2 else 5461 * (i + 1) - 1)) for  #1549 (line in Coconut source)
                [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1548 (line in Coconut source)
        else:  #1548 (line in Coconut source)
            @_coconut_tco  #1548 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1548 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1548 (line in Coconut source)
                if TYPE_CHECKING:  #1548 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #1548 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_sentinel  #1548 (line in Coconut source)
                    i = _coconut_sentinel  #1548 (line in Coconut source)
                    server = _coconut_sentinel  #1548 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1548 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1548 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1548 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1548 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #1548 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #1548 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1548 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_6[0]  #1548 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_6[1]  #1548 (line in Coconut source)
                if _coconut_match_kwargs:  #1548 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1548 (line in Coconut source)
                i = _coconut_match_set_name_i  #1548 (line in Coconut source)
                server = _coconut_match_set_name_server  #1548 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #1548 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, server))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1548 (line in Coconut source)
                return _coconut_tail_call_of(says)(  #1548 (line in Coconut source)
                    server, "ADDSLOTSRANGE", 5461 * i, 16383 if i == 2 else 5461 * (i + 1) - 1)  #1549 (line in Coconut source)

        for_each((((lambda _coconut_lambda_arg_0: ([(says(  #1548 (line in Coconut source)
            server, "ADDSLOTSRANGE", 5461 * i, 16383 if i == 2 else 5461 * (i + 1) - 1)) for  #1549 (line in Coconut source)
            [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #1548 (line in Coconut source)
        if TYPE_CHECKING:  #1551 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(says(server, "SET-CONFIG-EPOCH", i + 1)) for [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1551 (line in Coconut source)
        else:  #1551 (line in Coconut source)
            @_coconut_tco  #1551 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1551 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1551 (line in Coconut source)
                if TYPE_CHECKING:  #1551 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #1551 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_sentinel  #1551 (line in Coconut source)
                    i = _coconut_sentinel  #1551 (line in Coconut source)
                    server = _coconut_sentinel  #1551 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1551 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1551 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1551 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1551 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1551 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #1551 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1551 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_7[0]  #1551 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_7[1]  #1551 (line in Coconut source)
                if _coconut_match_kwargs:  #1551 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1551 (line in Coconut source)
                i = _coconut_match_set_name_i  #1551 (line in Coconut source)
                server = _coconut_match_set_name_server  #1551 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #1551 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, server))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1551 (line in Coconut source)
                return _coconut_tail_call_of(says)(server, "SET-CONFIG-EPOCH", i + 1)  #1551 (line in Coconut source)

        for_each((((lambda _coconut_lambda_arg_0: ([(says(server, "SET-CONFIG-EPOCH", i + 1)) for [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #1551 (line in Coconut source)
        if TYPE_CHECKING:  #1552 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(says(  #1552 (line in Coconut source)
                servers[0], "MEET", "127.0.0.1", server.port, buses[i])) for  #1553 (line in Coconut source)
                [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1552 (line in Coconut source)
        else:  #1552 (line in Coconut source)
            @_coconut_tco  #1552 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1552 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1552 (line in Coconut source)
                if TYPE_CHECKING:  #1552 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #1552 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_sentinel  #1552 (line in Coconut source)
                    i = _coconut_sentinel  #1552 (line in Coconut source)
                    server = _coconut_sentinel  #1552 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1552 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1552 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1552 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1552 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #1552 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #1552 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1552 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_8[0]  #1552 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_8[1]  #1552 (line in Coconut source)
                if _coconut_match_kwargs:  #1552 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, server))', _coconut_match_args, _coconut_match_kwargs)  #1552 (line in Coconut source)
                i = _coconut_match_set_name_i  #1552 (line in Coconut source)
                server = _coconut_match_set_name_server  #1552 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #1552 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, server))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1552 (line in Coconut source)
                return _coconut_tail_call_of(says)(  #1552 (line in Coconut source)
                    servers[0], "MEET", "127.0.0.1", server.port, buses[i])  #1553 (line in Coconut source)

        for_each((((lambda _coconut_lambda_arg_0: ([(says(  #1552 (line in Coconut source)
            servers[0], "MEET", "127.0.0.1", server.port, buses[i])) for  #1553 (line in Coconut source)
            [i, server] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #1552 (line in Coconut source)
        ready = lambda: all(  #1555 (line in Coconut source)
            (b"cluster_state:ok" in info and b"cluster_known_nodes:3" in info for info in (  #1556 (line in Coconut source)
                says(server, "INFO").x.contents.x for server in servers)))  #1557 (line in Coconut source)
        deadline = time.monotonic() + 30  #1560 (line in Coconut source)
        while not ready() and time.monotonic() < deadline:  #1561 (line in Coconut source)
            time.sleep(0.05)  #1562 (line in Coconut source)
        yield servers  #1563 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(cluster)  #1528 (line in Coconut source)


@needs_server  #1566 (line in Coconut source)
def test_cluster(cluster: T.Any) -> None:  #1567 (line in Coconut source)
    conn = unIO(Redis.checkedConnectCluster(cluster[1].info))  #1568 (line in Coconut source)
    names = [f"key{i}" for i in range(50)]  #1569 (line in Coconut source)
    checked(conn, [  #1570 (line in Coconut source)
        (Redis.flushall, Redis.Ok()),  #1571 (line in Coconut source)
        *((Redis.set(name, name), Redis.Ok()) for name in names)])  #1572 (line in Coconut source)
    # (which are sent to all of the nodes together)
    assert run(conn, mapM(Redis.get, names)) == [  #1575 (line in Coconut source)
        Right(Just(name.encode())) for name in names]  #1576 (line in Coconut source)
    assert all(  #1578 (line in Coconut source)
        (unIO(  #1579 (line in Coconut source)
            Redis.withConnect(server.info, lambda one: Redis.runRedis(one, Redis.dbsize))  #1580 (line in Coconut source)
        ).x > 0  #1581 (line in Coconut source)
        for server in cluster))  #1582 (line in Coconut source)
    checked(conn, [  #1584 (line in Coconut source)
        (Redis.mset([("{same}a", "1"), ("{same}b", "2")]), Redis.Ok()),  #1585 (line in Coconut source)
        (Redis.mget(["{same}a", "{same}b"]), [Just(b"1"), Just(b"2")]),  #1586 (line in Coconut source)
        (Redis.eval(int, "return redis.call('INCR', KEYS[1])", ["{same}a",], []), 2)])  #1587 (line in Coconut source)
    assert (  #1589 (line in Coconut source)
        (isinstance)(raised(lambda: run(conn, Redis.mget(["a", "b"]))), CrossSlotException))  #1590 (line in Coconut source)
    assert (isinstance)(raised(  #1592 (line in Coconut source)
        lambda: run(conn, Redis.sendRequest(bytes, ["UNHEARD", "of"]))),  #1593 (line in Coconut source)
        UnsupportedClusterCommandException)  #1594 (line in Coconut source)

    @do  #1596 (line in Coconut source)
    async def both() -> Redis.RedisTx[T.Any]:  #1597 (line in Coconut source)
        first = await Redis.incr("{same}a")  #1598 (line in Coconut source)
        second = await Redis.incr("{same}b")  #1599 (line in Coconut source)
        return pure(liftA2((_coconut_comma_op), first, second))  #1600 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Redis": lambda: Redis, "T": lambda: T})  #1596 (line in Coconut source)


    assert run(conn, Redis.multiExec(both())) == Redis.TxSuccess((3, 3))  #1602 (line in Coconut source)
    unIO(Redis.disconnect(conn))  #1603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cluster)  #1566 (line in Coconut source)


@needs_server  #1606 (line in Coconut source)
def test_moved_slot(cluster: T.Any) -> None:  #1607 (line in Coconut source)
    """A slot that's given to another node, while a connection remembers the old one."""  #1608 (line in Coconut source)
    conn = unIO(Redis.connectCluster(cluster[0].info))  #1609 (line in Coconut source)
    slot = Redis.keyToSlot(b"moving")  #1610 (line in Coconut source)
    old, new = cluster[slot // 5461], cluster[(slot // 5461 + 1) % 3]  #1611 (line in Coconut source)
    ask = lambda server, redis: unIO(  #1612 (line in Coconut source)
        Redis.withConnect(server.info, lambda one: Redis.runRedis(one, redis)))  #1613 (line in Coconut source)
    id_of = lambda server: ask(server, Redis.sendRequest(bytes, ["CLUSTER", "MYID"])).x  #1615 (line in Coconut source)
    checked(conn, [(Redis.set("moving", "1"), Redis.Ok()),])  #1616 (line in Coconut source)

    # while it moves, new keys are already at the new node
    assert ask(new, Redis.clusterSetSlotImporting(slot, id_of(old))) == Right(Redis.Ok())  #1619 (line in Coconut source)
    assert ask(old, Redis.clusterSetSlotMigrating(slot, id_of(new))) == Right(Redis.Ok())  #1620 (line in Coconut source)
    checked(conn, [  #1621 (line in Coconut source)
        (Redis.get("moving"), Just(b"1")),  #1622 (line in Coconut source)
        (Redis.set("{moving}new", "2"), Redis.Ok()),  #1623 (line in Coconut source)
        (Redis.get("{moving}new"), Just(b"2"))])  #1624 (line in Coconut source)
    assert (  #1626 (line in Coconut source)
        ask(old, Redis.migrate("127.0.0.1", str(new.port), "moving", 0, 1000))  #1627 (line in Coconut source)
        == Right(Redis.Ok()))  #1628 (line in Coconut source)
    checked(conn, [(Redis.get("moving"), Just(b"1")),])  #1630 (line in Coconut source)

    # and then the slot is
    each_told = [  #1633 (line in Coconut source)
        ask(server, Redis.clusterSetSlotNode(slot, id_of(new))) for server in (new, old)]  #1634 (line in Coconut source)
    assert each_told == [Right(Redis.Ok()),] * 2  #1636 (line in Coconut source)
    checked(conn, [  #1637 (line in Coconut source)
        (Redis.get("moving"), Just(b"1")),  #1638 (line in Coconut source)
        (Redis.incr("moving"), 2),  #1639 (line in Coconut source)
        (Redis.mget(["moving", "{moving}new"]), [Just(b"2"), Just(b"2")])])  #1640 (line in Coconut source)
    unIO(Redis.disconnect(conn))  #1642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_moved_slot)  #1606 (line in Coconut source)


@needs_server  #1645 (line in Coconut source)
def test_not_a_cluster(server: T.Any) -> None:  #1646 (line in Coconut source)
    assert (  #1647 (line in Coconut source)
        (isinstance)(  #1649 (line in Coconut source)
        raised(lambda: unIO(Redis.connectCluster(server.info))),  #1648 (line in Coconut source)
        Redis.ClusterConnectError))  #1649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_not_a_cluster)  #1645 (line in Coconut source)


@needs_server  #1653 (line in Coconut source)
def test_sentinel(tmp_path: T.Any) -> None:  #1654 (line in Coconut source)
    """A sentinel that makes the replica the master when the old one is gone."""  #1655 (line in Coconut source)
    with Server(tmp_path) as old, Server(  #1656 (line in Coconut source)
        tmp_path,  #1657 (line in Coconut source)
        "--replicaof",  #1658 (line in Coconut source)
        "127.0.0.1",  #1659 (line in Coconut source)
        str(old.port),  #1660 (line in Coconut source)
        "--dbfilename",  #1661 (line in Coconut source)
        "replica.rdb"  #1662 (line in Coconut source)
        ) as new:  #1663 (line in Coconut source)
        config = tmp_path / "sentinel.conf"  #1664 (line in Coconut source)
        config.write_text(f"""
            sentinel monitor main 127.0.0.1 {old.port} 1
            sentinel down-after-milliseconds main 300
            sentinel failover-timeout main 2000
        """)  #1669 (line in Coconut source)
        with Server(tmp_path, "--sentinel", config=str(config)) as sentinel:  #1670 (line in Coconut source)
            address = ("127.0.0.1", sentinel.port)  #1671 (line in Coconut source)
            nowhere = ("127.0.0.1", free_port())  #1672 (line in Coconut source)
            conn = unIO(  #1673 (line in Coconut source)
                Sentinel.connect(  #1674 (line in Coconut source)
                    Sentinel.SentinelConnectInfo([nowhere, address], "main")))  #1675 (line in Coconut source)
            says = lambda redis: unIO(Sentinel.runRedis(conn, redis))  #1678 (line in Coconut source)
            assert says(Redis.set("key", "value")) == Right(Redis.Ok())  #1679 (line in Coconut source)
            assert (isinstance)(raised(lambda: unIO(Sentinel.connect(  #1680 (line in Coconut source)
                Sentinel.SentinelConnectInfo([nowhere, address], "other")))),  #1681 (line in Coconut source)
                Sentinel.NoSentinels)  #1682 (line in Coconut source)
            _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Redis.Reply]  #1683 (line in Coconut source)
            known = lambda: unIO(Redis.withConnect(sentinel.info, lambda one: Redis.runRedis(  #1683 (line in Coconut source)
                one,  #1684 (line in Coconut source)
                Redis.sendRequest(_coconut.Annotated['_coconut.typing.Sequence[Redis.Reply]', _coconut_type_expr_1], ["SENTINEL", "replicas", "main"])  #1685 (line in Coconut source)
                ))).x  #1686 (line in Coconut source)
            deadline = time.monotonic() + 60  #1687 (line in Coconut source)
            while not known() and time.monotonic() < deadline:  #1688 (line in Coconut source)
                time.sleep(0.05)  #1689 (line in Coconut source)
            old.process.kill()  #1690 (line in Coconut source)
            set_again = lambda: raised(lambda: says(Redis.set("key", "again"))) is None and (  #1691 (line in Coconut source)
                says(Redis.set("key", "again")) == Right(Redis.Ok()))  #1692 (line in Coconut source)
            while not set_again() and time.monotonic() < deadline:  #1694 (line in Coconut source)
                time.sleep(0.1)  #1695 (line in Coconut source)
            assert says(Redis.get("key")) == Right(Just(b"again"))  #1696 (line in Coconut source)
            assert unIO(Redis.withConnect(  #1697 (line in Coconut source)
                new.info, lambda one: Redis.runRedis(one, Redis.get("key"))  #1698 (line in Coconut source)
                )) == Right(Just(b"again"))  #1699 (line in Coconut source)


# Commands that only newer servers have (or ones with modules), by what's sent to
# them, and how their replies are read:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sentinel)  #1653 (line in Coconut source)


class Pretended(_coconut.NamedTuple("Pretended", [("replies", '_coconut.typing.Sequence[Redis.Reply]'), ("sent", 'T.List[str]')])):  #1706 (line in Coconut source)
    """A connection to a server that always says the same."""  #1707 (line in Coconut source)
    __slots__ = ()  #1706 (line in Coconut source)
    _coconut_is_data = True  #1706 (line in Coconut source)
    __match_args__ = ('replies', 'sent')  #1706 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1706 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1706 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1706 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1706 (line in Coconut source)
    def __eq__(self, other):  #1706 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1706 (line in Coconut source)
    def __hash__(self):  #1706 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1706 (line in Coconut source)
    if not TYPE_CHECKING:  #1706 (line in Coconut source)
        replies: _coconut.typing.Sequence[Redis.Reply]  #1706 (line in Coconut source)
        sent: T.List[str]  #1706 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1706 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1706 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1706 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1706 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1706 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replies, sent,) = _coconut.data_field_getters(2)  #1706 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1706 (line in Coconut source)

    @property  #1708 (line in Coconut source)
    def hooks(self) -> Redis.Hooks:  #1709 (line in Coconut source)
        return Redis.defaultHooks  #1709 (line in Coconut source)


    def exchange(self, requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> T.List[Redis.Reply]:  #1711 (line in Coconut source)
        self.sent.extend((b" ".join(request).decode() for request in requests))  #1712 (line in Coconut source)
        return list(self.replies)  #1713 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replies', 'sent'))  #1713 (line in Coconut source)

def told(redis: T.Any, reply: Redis.Reply=Redis.Error(b"")) -> (_coconut.typing.Tuple[str, T.Any]):  #1716 (line in Coconut source)
    """What a command sends, and its result for a reply."""  #1717 (line in Coconut source)
    server = Pretended([reply,], [])  #1718 (line in Coconut source)
    result = unIO(runRedisInternal(T.cast(T.Any, server), redis))  #1719 (line in Coconut source)
    return (server.sent[0], result)  #1720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(told)  #1716 (line in Coconut source)


@_coconut_tco  #1723 (line in Coconut source)
def bulks(*args: T.Any) -> Redis.Reply:  #1723 (line in Coconut source)
    return _coconut_tail_call_of(Redis.MultiBulk)(Just([  #1723 (line in Coconut source)
        Redis.Integer(arg) if (isinstance)(arg, int)  #1724 (line in Coconut source)
        else Redis.Bulk(Just(arg.encode())) if (isinstance)(arg, str)  #1725 (line in Coconut source)
        else arg for arg in args]))  #1726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bulks)  #1723 (line in Coconut source)


def test_search_commands() -> None:  #1730 (line in Coconut source)
    fields = [  #1731 (line in Coconut source)
        Redis.FTCreateTextField(  #1732 (line in Coconut source)
            Redis.FTFieldName("title"),  #1733 (line in Coconut source)
            Redis.defaultFTTextFieldOpts._replace(ftTextFieldWeight=Just(5.0))),  #1734 (line in Coconut source)
        Redis.FTCreateTagField(  #1736 (line in Coconut source)
            Redis.FTFieldNameAs("$.tag", "tag"), Redis.defaultFTTagFieldOpts)]  #1737 (line in Coconut source)
    create = Redis.ftCreateOpts("idx", fields, Redis.defaultFTCreateOpts._replace(  #1740 (line in Coconut source)
        ftCreateOn=Just(Redis.FTOnHash()),  #1741 (line in Coconut source)
        ftCreatePrefixes=["doc:",],  #1742 (line in Coconut source)
        ftCreateStopwords=Just([])))  #1743 (line in Coconut source)
    assert told(create, Redis.SingleLine(b"OK")) == (  #1745 (line in Coconut source)
        "FT.CREATE idx ON HASH PREFIX 1 doc: STOPWORDS 0 SCHEMA title TEXT WEIGHT 5.0 $.tag AS tag TAG",  #1746 (line in Coconut source)
        Right(Redis.Ok()))  #1747 (line in Coconut source)
    search = Redis.ftSearchOpts("idx", "hello", Redis.defaultFTSearchOpts._replace(  #1749 (line in Coconut source)
        ftSearchReturnFields=[  #1750 (line in Coconut source)
            Redis.FTReturnFieldNamed("title"), Redis.FTReturnFieldAs("$.a", "b")],  #1751 (line in Coconut source)
        ftSearchLimit=Just((0, 10)),  #1753 (line in Coconut source)
        ftSearchParams=[("x", "1"), ("y", "2")]))  #1754 (line in Coconut source)
    assert told(search)[0] == (  #1756 (line in Coconut source)
        "FT.SEARCH idx hello RETURN 4 title $.a AS b LIMIT 0 10 PARAMS 4 x 1 y 2")  #1757 (line in Coconut source)
    aggregate = Redis.ftAggregateOpts("idx", "*", Redis.defaultFTAggregateOpts._replace(  #1759 (line in Coconut source)
        ftAggregateSortBy=Just(([  #1760 (line in Coconut source)
                Redis.FTSortProperty("@a", Just(Redis.Desc())),  #1762 (line in Coconut source)
                Redis.FTSortProperty("@b", nothing)],  #1763 (line in Coconut source)
            Just(5)))))  #1765 (line in Coconut source)
    assert told(aggregate)[0] == "FT.AGGREGATE idx * SORTBY 3 @a DESC @b MAX 5"  #1768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_search_commands)  #1730 (line in Coconut source)


def test_time_series_commands() -> None:  #1771 (line in Coconut source)
    opts = Redis.defaultTsRangeOpts._replace(tsRangeFilterByValue=Just((1.0, 2.0)))  #1772 (line in Coconut source)
    assert told(Redis.tsRangeOpts("key", "-", "+", opts))[0] == (  #1773 (line in Coconut source)
        "TS.RANGE key - + FILTER_BY_VALUE 1.0 2.0")  #1774 (line in Coconut source)
    assert (  #1776 (line in Coconut source)
        encode(Redis.TsAggregators([Redis.TsAggMin(), Redis.TsAggMax()])) == b"min,max")  #1777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time_series_commands)  #1771 (line in Coconut source)


def test_newer_commands() -> None:  #1781 (line in Coconut source)
    assert told(Redis.zrevrankWithScore("key", "x"), bulks(3, "2.5")) == (  #1782 (line in Coconut source)
        "ZREVRANK key x WITHSCORE", Right(Just((3, 2.5))))  #1783 (line in Coconut source)
    assert told(Redis.clusterSetSlotStable(7))[0] == "CLUSTER SETSLOT 7 STABLE"  #1785 (line in Coconut source)
    assert told(Redis.blpopFloat(["a", "b"], 0.5))[0] == "BLPOP a b 0.5"  #1786 (line in Coconut source)
    stats = Redis.clusterSlotStatsSlotsRange(0, 1)  #1787 (line in Coconut source)
    metrics = bulks(  #1788 (line in Coconut source)
        "key-count", 2, "cpu-usec", 5, "network-bytes-in", 6, "network-bytes-out", 7)  #1789 (line in Coconut source)
    asked, found = told(stats, bulks(bulks(0, metrics)))  #1791 (line in Coconut source)
    assert asked == "CLUSTER SLOT-STATS SLOTSRANGE 0 1", TYPE_CHECKING or _coconut_assert_msg('asked == "CLUSTER SLOT-STATS SLOTSRANGE 0 1"', 'asked', asked)  #1792 (line in Coconut source)
    assert "KeyCount=Just(x=2)" in repr(found) and (isinstance)(found, Right)  #1793 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newer_commands)  #1781 (line in Coconut source)
