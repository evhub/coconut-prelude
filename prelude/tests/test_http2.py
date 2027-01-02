#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x385c359c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_http2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of HTTP/2's servers and clients, after those of Haskell's http2."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import shutil  #3 (line in Coconut source)
import socket as _socket  #4 (line in Coconut source)
import subprocess  #5 (line in Coconut source)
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

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.foldable import traverse  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #17 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #17 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import registerDelay  #20 (line in Coconut source)
from prelude.Control.Exception import throwIO  #21 (line in Coconut source)
from prelude.Control.Exception import try_  #21 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #22 (line in Coconut source)
from prelude.Control.Monad.STM import check  #22 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #22 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #22 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #22 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #23 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #24 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #25 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #26 (line in Coconut source)
from prelude.Network.HPACK.HeaderBlock import decodeHeader  #27 (line in Coconut source)
from prelude.Network.HPACK.Table import newDynamicTableForDecoding  #28 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import getFieldValue  #29 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import toToken  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import Cancel  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import CompressionError  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ContinuationFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import EnhanceYourCalm  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FlowControlError  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameContinuation  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameData  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameHeaders  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePing  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePushPromise  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameRSTStream  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameSizeError  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import GoAwayFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import HeadersFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import InternalError  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import NoError  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PingFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import Priority  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PriorityFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ProtocolError  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PushPromiseFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RSTStreamFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsEnablePush  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsInitialWindowSize  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsMaxConcurrentStreams  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsTokenHeaderTableSize  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamClosed  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import WindowUpdateFrame  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import connectionPreface  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import testEndStream  #32 (line in Coconut source)
import prelude.Network.HTTP2.Client as C  #65 (line in Coconut source)
import prelude.Network.HTTP2.Client.Internal as CI  #66 (line in Coconut source)
import prelude.Network.HTTP2.Server as H  #67 (line in Coconut source)
import prelude.Network.HTTP2.Server.Internal as HI  #68 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPClient  #69 (line in Coconut source)
from prelude.tests.helpers import raised  #70 (line in Coconut source)
from prelude.tests.http2_helpers import END_HEADERS  #71 (line in Coconut source)
from prelude.tests.http2_helpers import END_STREAM  #71 (line in Coconut source)
from prelude.tests.http2_helpers import RECORDS  #71 (line in Coconut source)
from prelude.tests.http2_helpers import SETTINGS  #71 (line in Coconut source)
from prelude.tests.http2_helpers import SETTINGS_ACK  #71 (line in Coconut source)
from prelude.tests.http2_helpers import asking  #71 (line in Coconut source)
from prelude.tests.http2_helpers import block  #71 (line in Coconut source)
from prelude.tests.http2_helpers import connected  #71 (line in Coconut source)
from prelude.tests.http2_helpers import continuation  #71 (line in Coconut source)
from prelude.tests.http2_helpers import data  #71 (line in Coconut source)
from prelude.tests.http2_helpers import described  #71 (line in Coconut source)
from prelude.tests.http2_helpers import described_all  #71 (line in Coconut source)
from prelude.tests.http2_helpers import eventually  #71 (line in Coconut source)
from prelude.tests.http2_helpers import exchange  #71 (line in Coconut source)
from prelude.tests.http2_helpers import exchanged  #71 (line in Coconut source)
from prelude.tests.http2_helpers import fields  #71 (line in Coconut source)
from prelude.tests.http2_helpers import frame  #71 (line in Coconut source)
from prelude.tests.http2_helpers import frames_until  #71 (line in Coconut source)
from prelude.tests.http2_helpers import get  #71 (line in Coconut source)
from prelude.tests.http2_helpers import goodbye  #71 (line in Coconut source)
from prelude.tests.http2_helpers import headers  #71 (line in Coconut source)
from prelude.tests.http2_helpers import post  #71 (line in Coconut source)
from prelude.tests.http2_helpers import request_body  #71 (line in Coconut source)
from prelude.tests.http2_helpers import response_body  #71 (line in Coconut source)
from prelude.tests.http2_helpers import server  #71 (line in Coconut source)
from prelude.tests.http2_helpers import serving  #71 (line in Coconut source)
from prelude.tests.http2_helpers import status_and_body  #71 (line in Coconut source)
from prelude.tests.http2_helpers import status_of  #71 (line in Coconut source)
from prelude.tests.http2_helpers import text  #71 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def configured(**settings: T.Any) -> H.ServerConfig:  #104 (line in Coconut source)
    return _coconut_tail_call_of(H.defaultServerConfig._replace)(  #104 (line in Coconut source)
        settings=H.defaultSettings._replace(**settings))  #105 (line in Coconut source)


# Requests and responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configured)  #104 (line in Coconut source)


def test_curl(tmp_path):  #112 (line in Coconut source)
    if not shutil.which("curl") or b"HTTP2" not in subprocess.run(  #113 (line in Coconut source)
        ["curl", "--version"], capture_output=True  #114 (line in Coconut source)
        ).stdout:  #115 (line in Coconut source)
        pytest.skip("there's no curl that speaks HTTP/2")  #116 (line in Coconut source)
    with serving() as (port, _):  #117 (line in Coconut source)
        def curl(*args: str) -> bytes:  #118 (line in Coconut source)
            return subprocess.run([  #118 (line in Coconut source)
                    "curl",  #120 (line in Coconut source)
                    "-sS",  #121 (line in Coconut source)
                    "--noproxy",  #122 (line in Coconut source)
                    "*",  #123 (line in Coconut source)
                    "--http2-prior-knowledge",  #124 (line in Coconut source)
                    "-m",  #125 (line in Coconut source)
                    "20",  #126 (line in Coconut source)
                    *args],  #127 (line in Coconut source)
                capture_output=True  #129 (line in Coconut source)
                ).stdout  #130 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(curl, None, lambda: {"str": lambda: str, "bytes": lambda: bytes})  #118 (line in Coconut source)


        url = f"http://127.0.0.1:{port}"  #132 (line in Coconut source)
        upload = tmp_path / "upload"  #133 (line in Coconut source)
        upload.write_bytes(b"abc" * 50000)  #134 (line in Coconut source)
        assert curl(f"{url}/") == b"Hello!"  #135 (line in Coconut source)
        assert curl(f"{url}/echo", "--data-binary", f"@{upload}") == b"abc" * 50000  #136 (line in Coconut source)
        assert curl(f"{url}/stream") == b"first second"  #137 (line in Coconut source)
        assert curl(f"{url}/exact/300000") == b"a" * 300000  #138 (line in Coconut source)
        assert curl(f"{url}/count", "-d", "abcd") == b"4"  #139 (line in Coconut source)



def test_requests():  #142 (line in Coconut source)
    @do  #143 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #144 (line in Coconut source)
    async def client(send, aux) -> IO:  #144 (line in Coconut source)
        plain = await send(get(b"/"), status_and_body)  #145 (line in Coconut source)
        missing = await send(get(b"/missing"), status_and_body)  #146 (line in Coconut source)
        body = byteString(b"ab" * 200000)  #147 (line in Coconut source)
        echoed = await send(  #148 (line in Coconut source)
            C.requestBuilder(b"POST", b"/echo", [], body), status_and_body)  #149 (line in Coconut source)
        streamed = await send(C.requestStreaming(  #151 (line in Coconut source)
            b"POST", b"/echo", [], lambda write, flush:  #152 (line in Coconut source)
                ((seqM)((seqM)(write(byteString(b"one ")), flush), write(byteString(b"two")))))  #153 (line in Coconut source)
            , status_and_body)  #155 (line in Coconut source)
        room = await aux.auxPossibleClientStreams  #156 (line in Coconut source)
        return IO.__pure__((plain, missing, echoed, streamed, room))  #157 (line in Coconut source)


    with serving() as (port, ends):  #159 (line in Coconut source)
        assert asking(port, client) == (  #160 (line in Coconut source)
            (200, b"Hello!"),  #161 (line in Coconut source)
            (404, b""),  #162 (line in Coconut source)
            (200, b"ab" * 200000),  #163 (line in Coconut source)
            (200, b"one two"),  #164 (line in Coconut source)
            64)  #165 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #167 (line in Coconut source)



def test_many_at_once():  #170 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def client(send, aux) -> IO:  #171 (line in Coconut source)
        return _coconut_tail_call_of(mapConcurrently)(  #171 (line in Coconut source)
            lambda n: send(  #172 (line in Coconut source)
                C.requestBuilder(b"POST", b"/echo", [], byteString(b"%d " % n * 9000)),  #173 (line in Coconut source)
                response_body),  #174 (line in Coconut source)
            range(100))  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #171 (line in Coconut source)


    with serving() as (port, _):  #179 (line in Coconut source)
        assert list(asking(port, client)) == [b"%d " % n * 9000 for n in range(100)]  #180 (line in Coconut source)



def test_files(tmp_path):  #183 (line in Coconut source)
    path = tmp_path / "upload"  #184 (line in Coconut source)
    path.write_bytes(bytes(range(256)) * 1000)  #185 (line in Coconut source)

    @_coconut_tco  #187 (line in Coconut source)
    def client(send, aux) -> IO:  #187 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #187 (line in Coconut source)
            lambda spec: send(C.requestFile(b"POST", b"/echo", [], spec), response_body),  #188 (line in Coconut source)
            [C.FileSpec(str(path), 0, 256000), C.FileSpec(str(path), 100, 70000)])  #189 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #187 (line in Coconut source)


    with serving() as (port, _):  #192 (line in Coconut source)
        whole, part = asking(port, client)  #193 (line in Coconut source)
        assert whole == path.read_bytes()  #194 (line in Coconut source)
        assert part == path.read_bytes()[100:70100]  #195 (line in Coconut source)



def test_missing_file(tmp_path):  #198 (line in Coconut source)
    """What goes wrong before a request is sent doesn't keep others from it."""  #199 (line in Coconut source)

    @do  #201 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #202 (line in Coconut source)
    async def client(send, aux) -> IO:  #202 (line in Coconut source)
        missing = C.FileSpec(str(tmp_path / "missing"), 0, 10)  #203 (line in Coconut source)
        failed = await try_(  #204 (line in Coconut source)
            send(C.requestFile(b"POST", b"/echo", [], missing), response_body))  #205 (line in Coconut source)
        rest = await traverse(lambda _: send(get(b"/"), response_body), range(3))  #207 (line in Coconut source)
        return IO.__pure__((failed, list(rest)))  #208 (line in Coconut source)


    with serving() as (port, _):  #210 (line in Coconut source)
        failed, rest = asking(port, client)  #211 (line in Coconut source)
        assert (_coconut.isinstance)(failed.x, FileNotFoundError)  #212 (line in Coconut source)
        assert rest == [b"Hello!",] * 3  #213 (line in Coconut source)



def test_trailers():  #216 (line in Coconut source)
    @do  #217 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #218 (line in Coconut source)
    async def both(res) -> IO:  #218 (line in Coconut source)
        body = await response_body(res)  #219 (line in Coconut source)
        trailers = await C.getResponseTrailers(res)  #220 (line in Coconut source)
        return IO.__pure__((  #221 (line in Coconut source)
            len(body),  #222 (line in Coconut source)
            trailers.__bind__(lambda table: getFieldValue(toToken(b"x-end"), table[1]))))  #223 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def client(send, aux) -> IO:  #226 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #226 (line in Coconut source)
            lambda path: send(get(path), both),  #227 (line in Coconut source)
            [b"/trailers/10", b"/trailers/100000", b"/exact/10"])  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #226 (line in Coconut source)


    with serving() as (port, _):  #231 (line in Coconut source)
        assert list(asking(port, client)) == [  #232 (line in Coconut source)
            (10, Just(b"yes")), (100000, Just(b"yes")), (10, nothing)]  #233 (line in Coconut source)



def test_request_trailers():  #237 (line in Coconut source)
    got = unIO(newEmptyMVar)  #238 (line in Coconut source)

    @do  #240 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #241 (line in Coconut source)
    async def handler(req, aux, respond) -> IO:  #241 (line in Coconut source)
        await request_body(req)  #242 (line in Coconut source)
        trailers = await H.getRequestTrailers(req)  #243 (line in Coconut source)
        await putMVar(  #244 (line in Coconut source)
            got, trailers.__bind__(lambda t: getFieldValue(toToken(b"x-sum"), t[1])))  #245 (line in Coconut source)
        return respond(text(b""), [])  #247 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def maker(size: int, piece: T.Any) -> IO:  #249 (line in Coconut source)
        if (isinstance)(piece, Nothing):  #251 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(C.Trailers([(mk(b"x-sum"), str(size).encode()),]))  #250 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(C.NextTrailersMaker(_coconut_partial(maker, size + len(piece.x))))  #252 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maker, None, lambda: {"int": lambda: int, "T": lambda: T, "IO": lambda: IO})  #249 (line in Coconut source)


    req = C.setRequestTrailersMaker(  #255 (line in Coconut source)
        C.requestBuilder(b"POST", b"/", [], byteString(b"x" * 1234)), _coconut_partial(maker, 0))  #256 (line in Coconut source)
    with serving(handler) as (port, _):  #258 (line in Coconut source)
        asking(port, lambda send, aux: send(req, response_body))  #259 (line in Coconut source)
        assert unIO(takeMVar(got)) == Just(b"1234")  #260 (line in Coconut source)



def test_no_content():  #263 (line in Coconut source)
    """Responses that say how long the content would be that they don't have."""  #264 (line in Coconut source)

    @_coconut_tco  #266 (line in Coconut source)
    def empty(send, path, method=b"GET") -> IO:  #266 (line in Coconut source)
        return _coconut_tail_call_of(send)(  #266 (line in Coconut source)
            get(path, method), lambda res: response_body(res))  #267 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty, None, lambda: {"IO": lambda: IO})  #266 (line in Coconut source)


    @do  #270 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #271 (line in Coconut source)
    async def client(send, aux) -> IO:  #271 (line in Coconut source)
        bodies = [  #272 (line in Coconut source)
            await empty(send, b"/none"),  #273 (line in Coconut source)
            await empty(send, b"/", b"HEAD"),  #274 (line in Coconut source)
            await empty(send, b"/not-modified")]  #275 (line in Coconut source)
        failed = await try_(empty(send, b"/no-content"))  #277 (line in Coconut source)
        again = await empty(send, b"/")  #278 (line in Coconut source)
        return IO.__pure__((bodies, failed, again))  #279 (line in Coconut source)


    with serving() as (port, _):  #281 (line in Coconut source)
        bodies, failed, again = asking(port, client)  #282 (line in Coconut source)
        assert bodies == [b"", b"", b""]  #283 (line in Coconut source)
        assert failed.x == C.StreamErrorIsSent(  #284 (line in Coconut source)
            ProtocolError, 7, b"actual body length is not the same as content-length"  #285 (line in Coconut source)
            ) or failed == Right(b"hello")  #286 (line in Coconut source)
        assert again == b"Hello!", TYPE_CHECKING or _coconut_assert_msg('again == b"Hello!"', 'again', again)  #287 (line in Coconut source)



def test_early_hints():  #290 (line in Coconut source)
    hints = unIO(newIORef([]))  #291 (line in Coconut source)

    @_coconut_tco  #293 (line in Coconut source)
    def note(sid, table) -> IO:  #293 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(  #293 (line in Coconut source)
            hints, lambda before: [*before, getFieldValue(toToken(b"link"), table[1])])  #294 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"IO": lambda: IO})  #293 (line in Coconut source)


    with serving() as (port, _):  #297 (line in Coconut source)
        assert asking(  #298 (line in Coconut source)
            port,  #299 (line in Coconut source)
            lambda send, aux: send(get(b"/hints"), status_and_body),  #300 (line in Coconut source)
            change=_coconut.operator.methodcaller("_replace", confOnInformational=note)  #301 (line in Coconut source)
            ) == (200, b"styled")  #302 (line in Coconut source)
        assert unIO(readIORef(hints)) == [Just(b"</style.css>; rel=preload"),]  #303 (line in Coconut source)



def test_large_header():  #306 (line in Coconut source)
    """Headers and trailers that take several frames."""  #307 (line in Coconut source)
    value = bytes(range(33, 127)) * 400  #308 (line in Coconut source)

    @_coconut_tco  #310 (line in Coconut source)
    def maker(piece: T.Any) -> IO:  #310 (line in Coconut source)
        if (isinstance)(piece, Nothing):  #312 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(H.Trailers([(mk(b"x-big-trailer"), value),]))  #311 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(H.NextTrailersMaker(maker))  #313 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maker, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #310 (line in Coconut source)


    @_coconut_tco  #316 (line in Coconut source)
    def handler(req, aux, respond) -> IO:  #316 (line in Coconut source)
        return _coconut_tail_call_of(respond)(  #316 (line in Coconut source)
            H.setResponseTrailersMaker(  #317 (line in Coconut source)
                H.responseBuilder(ok200, [(mk(b"x-big"), value),], byteString(b"x")), maker), [])  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"IO": lambda: IO})  #316 (line in Coconut source)


    @do  #323 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #324 (line in Coconut source)
    async def both(res) -> IO:  #324 (line in Coconut source)
        await response_body(res)  #325 (line in Coconut source)
        trailers = await C.getResponseTrailers(res)  #326 (line in Coconut source)
        return IO.__pure__((  #327 (line in Coconut source)
            getFieldValue(toToken(b"x-big"), C.responseHeaders(res)[1]),  #328 (line in Coconut source)
            trailers.__bind__(lambda t: getFieldValue(toToken(b"x-big-trailer"), t[1]))))  #329 (line in Coconut source)


    with serving(handler) as (port, _):  #332 (line in Coconut source)
        assert list(asking(  #333 (line in Coconut source)
            port, lambda send, aux: traverse(lambda _: send(get(b"/"), both), range(2))  #334 (line in Coconut source)
            )) == [(Just(value), Just(value)),] * 2  #335 (line in Coconut source)



@pytest.mark.parametrize("limit, size, expected", [  #338 (line in Coconut source)
    (Just(65536), 65000, (200, 200)),  #339 (line in Coconut source)
    (Just(65536), 70000, b"Header is too big"),  #340 (line in Coconut source)
    (Just(110000), 100000, (200, 200)),  #341 (line in Coconut source)
    (Just(110000), 120000, b"Header is too big"),  #342 (line in Coconut source)
    (nothing, 65000, (200, 200)),  #343 (line in Coconut source)
    (Just(20000), 40000, (ProtocolError, 200))])  #344 (line in Coconut source)
def test_header_limits(limit, size, expected):  #346 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def status(send, *given) -> IO:  #347 (line in Coconut source)
        return _coconut_tail_call_of(send)(  #347 (line in Coconut source)
            get(b"/", b"GET", *given), lambda res: IO.__pure__(status_of(res)))  #348 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(status, None, lambda: {"IO": lambda: IO})  #347 (line in Coconut source)


    @do  #351 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #352 (line in Coconut source)
    async def client(send, aux) -> IO:  #352 (line in Coconut source)
        first = await try_(  #353 (line in Coconut source)
            status(send, (mk(b"x-large"), b"a" * size)), C.StreamErrorIsReceived)  #354 (line in Coconut source)
        second = await status(send)  #356 (line in Coconut source)
        return IO.__pure__(  #357 (line in Coconut source)
            (first.x if (isinstance)(first, Right) else first.x.code, second))  #358 (line in Coconut source)


    with serving(sconfig=configured(maxHeaderListSize=limit)) as (port, _):  #361 (line in Coconut source)
        result = unIO(try_(IO(lambda: asking(port, client)), C.HTTP2Error))  #362 (line in Coconut source)
        if (_coconut.isinstance)(expected, bytes):  #363 (line in Coconut source)
            assert (isinstance)(result.x, C.ConnectionErrorIsReceived)  #364 (line in Coconut source)
            assert (result.x.code, result.x.reason) == (EnhanceYourCalm, expected)  #365 (line in Coconut source)
        else:  #366 (line in Coconut source)
            assert result == Right(expected)  #367 (line in Coconut source)



def test_pushes():  #370 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    def read(res) -> IO:  #371 (line in Coconut source)
        return _coconut_tail_call_of(response_body(res).__fmap__)(lambda body: (  #371 (line in Coconut source)
            body, getFieldValue(toToken(b"x-push"), C.responseHeaders(res)[1])))  #372 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"IO": lambda: IO})  #371 (line in Coconut source)


    path = b"p" * 45000  #375 (line in Coconut source)

    @_coconut_tco  #377 (line in Coconut source)
    def client(send, aux) -> IO:  #377 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #377 (line in Coconut source)
            lambda path: send(get(path), read),  #378 (line in Coconut source)
            [b"/push/pushed", b"/pushed", b"/push/" + path, b"/" + path, b"/"])  #379 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #377 (line in Coconut source)


    with serving() as (port, _):  #382 (line in Coconut source)
        assert list(asking(port, client)) == [  #383 (line in Coconut source)
            (b"pushing", nothing),  #384 (line in Coconut source)
            (b"pushed", Just(b"yes")),  #385 (line in Coconut source)
            (b"pushing", nothing),  #386 (line in Coconut source)
            (b"pushed", Just(b"yes")),  #387 (line in Coconut source)
            (b"Hello!", nothing)]  #388 (line in Coconut source)



def test_push_frames():  #392 (line in Coconut source)
    """A promise comes before the response that it's for, in frames that aren't too large."""  #393 (line in Coconut source)
    with serving() as (port, _):  #394 (line in Coconut source)
        frames = exchanged(port, headers(1, *fields(b"/push-long/45000")), n=4)  #395 (line in Coconut source)
        kinds = [  #396 (line in Coconut source)
            (kind, header.streamId) for kind, header, _ in frames if header.streamId]  #397 (line in Coconut source)
        assert kinds[:3] == [  #399 (line in Coconut source)
            (FramePushPromise, 1), (FrameContinuation, 1), (FrameContinuation, 1)]  #400 (line in Coconut source)
        assert sorted(kinds[3:]) == [  #402 (line in Coconut source)
            (FrameData, 1), (FrameData, 2), (FrameHeaders, 1), (FrameHeaders, 2)]  #403 (line in Coconut source)
        assert all([header.payloadLength <= 16384 for _, header, _ in frames])  #405 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[T.Any]  #406 (line in Coconut source)
        first, *rest = T.cast(_coconut.Annotated['_coconut.typing.Sequence[T.Any]', _coconut_type_expr_0], [payload for _, _, payload in frames if (isinstance)(payload, (  #406 (line in Coconut source)
            PushPromiseFrame, ContinuationFrame))])  #407 (line in Coconut source)
        assert first.promised == 2, TYPE_CHECKING or _coconut_assert_msg('first.promised == 2', 'first.promised', first.promised)  #409 (line in Coconut source)
        decoded = unIO(newDynamicTableForDecoding(4096).__bind__(  #410 (line in Coconut source)
            lambda table: decodeHeader(  #411 (line in Coconut source)
                table, b"".join((payload.fragment for payload in (first, *rest))))))  #412 (line in Coconut source)
        assert dict(decoded)[mk(b":path")] == b"/" + b"y" * 45000  #415 (line in Coconut source)



@pytest.mark.parametrize("settings", [  #418 (line in Coconut source)
    [(SettingsMaxConcurrentStreams, 0),], [(SettingsEnablePush, 0),]])  #419 (line in Coconut source)
def test_no_room_for_pushes(settings):  #421 (line in Coconut source)
    with serving() as (port, _):  #422 (line in Coconut source)
        assert exchange(port, frame(SettingsFrame(settings)), headers(1, *fields(b"/push/x")), n=2) == [  #423 (line in Coconut source)
            "HEADERS 1", "DATA 1 7 END_STREAM"]  #424 (line in Coconut source)



def test_connect():  #428 (line in Coconut source)
    """A request without a path has nothing that could be pushed."""  #429 (line in Coconut source)

    @_coconut_tco  #431 (line in Coconut source)
    def handler(req, aux, respond) -> IO:  #431 (line in Coconut source)
        return _coconut_tail_call_of(respond)(  #431 (line in Coconut source)
            text(b"ok"), [H.pushPromise(b"/x", text(b""), 16),])  #432 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"IO": lambda: IO})  #431 (line in Coconut source)


    with serving(handler) as (port, _):  #435 (line in Coconut source)
        assert exchange(  #436 (line in Coconut source)
            port,  #437 (line in Coconut source)
            headers(1, (b":method", b"CONNECT"), (b":authority", b"127.0.0.1:443")),  #438 (line in Coconut source)
            n=2  #439 (line in Coconut source)
            ) == ["HEADERS 1", "DATA 1 2 END_STREAM"]  #440 (line in Coconut source)


# What's wrong with one stream only:



BAD_REQUESTS = [  #446 (line in Coconut source)
    fields()[:1],  #447 (line in Coconut source)
    fields()[1:],  #448 (line in Coconut source)
    (*fields(), (b"connection", b"close")),  #449 (line in Coconut source)
    (*fields(), (b"transfer-encoding", b"chunked")),  #450 (line in Coconut source)
    (*fields(), (b"keep-alive", b"5")),  #451 (line in Coconut source)
    (*fields(), (b"te", b"gzip")),  #452 (line in Coconut source)
    (*fields(), (b"host", b"elsewhere")),  #453 (line in Coconut source)
    (*fields(), (b"content-length", b"5")),  #454 (line in Coconut source)
    (*fields(), (b"content-length", b"0"), (b"content-length", b"1")),  #455 (line in Coconut source)
    (*fields(), (b"content-length", b"+0")),  #456 (line in Coconut source)
    (*fields(), (b"x-nul", b"a\0b")),  #457 (line in Coconut source)
    (*fields(), (b":status", b"200")),  #458 (line in Coconut source)
    (*fields(), (b"Upper", b"x")),  #459 (line in Coconut source)
    (*fields(b"")[:2], (b":path", b""), fields()[3]),  #460 (line in Coconut source)
    fields(b"/a b"),  #461 (line in Coconut source)
    ((b":method", b"CONNECT"),),  #462 (line in Coconut source)
    ((b":method", b"CONNECT"), (b":authority", b"a:443"), (b"host", b"b:443"))]  #463 (line in Coconut source)


@pytest.mark.parametrize("bad", BAD_REQUESTS, ids=range(len(BAD_REQUESTS)))  #467 (line in Coconut source)
def test_bad_requests(bad):  #468 (line in Coconut source)
    # (by hand, since our encoder makes names lowercase)
    given = b"".join(  #470 (line in Coconut source)
        (b"\0" + bytes([len(name),]) + name + bytes([len(value),]) + value  #471 (line in Coconut source)
        for name, value in bad))  #472 (line in Coconut source)
    request = frame(HeadersFrame(nothing, given), 1, END_STREAM | END_HEADERS)  #474 (line in Coconut source)
    with serving() as (port, _):  #475 (line in Coconut source)
        with connected(port, request, headers(3)) as sock:  #476 (line in Coconut source)
            assert set(described_all(  #477 (line in Coconut source)
                frames_until(sock, lambda f: described(f) == "DATA 3 6 END_STREAM")  #478 (line in Coconut source)
                )) == {"RST_STREAM 1 ProtocolError", "HEADERS 3", "DATA 3 6 END_STREAM"}  #479 (line in Coconut source)



def test_good_requests():  #482 (line in Coconut source)
    with serving() as (port, _):  #483 (line in Coconut source)
        assert exchange(port, headers(  #484 (line in Coconut source)
            1,  #485 (line in Coconut source)
            *fields(),  #486 (line in Coconut source)
            (b"te", b"trailers"),  #487 (line in Coconut source)
            (b"content-length", b"0"),  #488 (line in Coconut source)
            (b"content-length", b"0"),  #489 (line in Coconut source)
            (b"host", b"127.0.0.1")),  #490 (line in Coconut source)
            n=2) == ["HEADERS 1", "DATA 1 6 END_STREAM"]  #491 (line in Coconut source)



def test_bad_trailers():  #494 (line in Coconut source)
    trailers = frame(  #495 (line in Coconut source)
        HeadersFrame(nothing, block((b":path", b"/"))), 1, END_STREAM | END_HEADERS)  #496 (line in Coconut source)
    with serving() as (port, _):  #498 (line in Coconut source)
        assert "RST_STREAM 1 ProtocolError" in exchange(  #499 (line in Coconut source)
            port, post(1, b"/count"), trailers, n=1)  #500 (line in Coconut source)



def test_decompressed_size():  #504 (line in Coconut source)
    """Headers that only get large when they're decoded."""  #505 (line in Coconut source)
    fragment = (  #506 (line in Coconut source)
        block(*fields())  #507 (line in Coconut source)
        + b"\x40\x01x\x7f\xa1\x1e" + b"y" * 4000  #508 (line in Coconut source)
        + b"\xbe" * 1000)  #509 (line in Coconut source)
    with serving() as (port, _):  #511 (line in Coconut source)
        assert exchange(  #512 (line in Coconut source)
            port,  #513 (line in Coconut source)
            frame(HeadersFrame(nothing, fragment), 1, END_STREAM | END_HEADERS),  #514 (line in Coconut source)
            headers(3),  #515 (line in Coconut source)
            n=3  #516 (line in Coconut source)
            ) == ["RST_STREAM 1 ProtocolError", "HEADERS 3", "DATA 3 6 END_STREAM"]  #517 (line in Coconut source)



def recorded(port: int, *frames: bytes) -> T.Any:  #520 (line in Coconut source)
    """What a handler gets of the body of a request to /record."""  #521 (line in Coconut source)
    unIO(writeIORef(RECORDS, nothing))  #522 (line in Coconut source)
    with connected(port, *frames):  #523 (line in Coconut source)
        eventually(lambda: (isinstance)(unIO(readIORef(RECORDS)), Just))  #524 (line in Coconut source)
        return fromMaybeNone(unIO(readIORef(RECORDS)))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recorded)  #520 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def record(length: bytes) -> bytes:  #528 (line in Coconut source)
    return _coconut_tail_call_of(post)(1, b"/record", (b"content-length", length))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #528 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def trailer(sid: int=1) -> bytes:  #531 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #531 (line in Coconut source)
        HeadersFrame(nothing, block((b"x-end", b"yes"))), sid, END_STREAM | END_HEADERS)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailer)  #531 (line in Coconut source)


def test_content_length():  #536 (line in Coconut source)
    ten = b"0123456789"  #537 (line in Coconut source)
    with serving() as (port, _):  #538 (line in Coconut source)
        assert recorded(port, record(b"10"), data(1, ten, True)) == Right(10)  #539 (line in Coconut source)
        assert recorded(port, record(b"10"), data(1, ten), trailer()) == Right(10)  #540 (line in Coconut source)
        assert [  #541 (line in Coconut source)
            recorded(port, record(length), *frames).x.reason  #542 (line in Coconut source)
            for length, *frames in [  #543 (line in Coconut source)
                (b"100", data(1, ten, True)),  #544 (line in Coconut source)
                (b"5", data(1, ten), data(1, ten, True)),  #545 (line in Coconut source)
                (b"100", data(1, ten), trailer())]  #546 (line in Coconut source)
            ] == [b"actual body length is not the same as content-length",] * 3  #548 (line in Coconut source)



def padded(sid: int, body: bytes, padding: int, flags: int=0) -> bytes:  #551 (line in Coconut source)
    return ((len(body) + padding + 1).to_bytes(3, "big")  #552 (line in Coconut source)
        + bytes([0, flags | 8])  #553 (line in Coconut source)
        + sid.to_bytes(4, "big")  #554 (line in Coconut source)
        + bytes([padding,])  #555 (line in Coconut source)
        + body  #556 (line in Coconut source)
        + bytes(padding))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padded)  #551 (line in Coconut source)


def test_padding():  #561 (line in Coconut source)
    with serving() as (port, _):  #562 (line in Coconut source)
        assert exchange(port, post(1, b"/count", (b"content-length", b"4")), padded(  #563 (line in Coconut source)
            1, b"abcd", 100, END_STREAM)  #564 (line in Coconut source)
            , n=2) == ["HEADERS 1", "DATA 1 1 END_STREAM"]  #565 (line in Coconut source)



def test_windows_with_padding():  #568 (line in Coconut source)
    # padding is given back to both windows: here it's most of what comes
    with serving(sconfig=configured(initialWindowSize=1000)._replace(  #570 (line in Coconut source)
        connectionWindowSize=65535  #571 (line in Coconut source)
        )) as (port, _):  #572 (line in Coconut source)
        with connected(port, SETTINGS_ACK, post(1, b"/count")) as sock:  #573 (line in Coconut source)
            consume([_send_padded(sock, n) for n in range(400)])  #574 (line in Coconut source)
            sock.sendall(data(1, b"", True))  #575 (line in Coconut source)
            assert described_all(  #576 (line in Coconut source)
                frames_until(sock, lambda f: (((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := described(f)) else "" if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_0__ := described(f)) is None else __coconut_none_coalesce_0__)).startswith("DATA"))  #577 (line in Coconut source)
                ) == ["HEADERS 1", "DATA 1 3 END_STREAM"]  #578 (line in Coconut source)



def _send_padded(sock: _socket.socket, n: int) -> None:  #581 (line in Coconut source)
    sock.sendall(padded(1, b"x", 250))  #582 (line in Coconut source)
    if n % 2 == 1:  #583 (line in Coconut source)
        frames_until(sock, lambda f: f[0].number == 8 and f[1].streamId == 1)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_padded)  #581 (line in Coconut source)


def test_ignored_trailers():  #587 (line in Coconut source)
    """Trailers, whole or in pieces, on a stream that has been reset."""  #588 (line in Coconut source)
    fragment = b"\x40\x05x-sum\x04many"  #589 (line in Coconut source)
    whole = [frame(HeadersFrame(nothing, fragment), 1, END_STREAM | END_HEADERS),]  #590 (line in Coconut source)
    pieces = [  #591 (line in Coconut source)
        frame(HeadersFrame(nothing, fragment[:4]), 1, END_STREAM),  #592 (line in Coconut source)
        continuation(1, fragment[4:])]  #593 (line in Coconut source)
    # (the next request refers to the field in them, so they have to be decoded)
    referring = frame(  #596 (line in Coconut source)
        HeadersFrame(nothing, block(*fields()) + b"\xbe"), 3, END_STREAM | END_HEADERS)  #597 (line in Coconut source)
    with serving() as (port, _):  #599 (line in Coconut source)
        assert [  #600 (line in Coconut source)
            exchange(port, record(b"5"), data(1, b"too much"), *trailers, referring, n=3)  #601 (line in Coconut source)
            for trailers in (whole, pieces)  #602 (line in Coconut source)
            ] == [["RST_STREAM 1 ProtocolError", "HEADERS 3", "DATA 3 6 END_STREAM"],] * 2  #603 (line in Coconut source)



@pytest.mark.filterwarnings(  #606 (line in Coconut source)
    "ignore::pytest.PytestUnhandledThreadExceptionWarning")  # which says what the handler raised  #607 (line in Coconut source)
def test_failing_handlers():  #609 (line in Coconut source)
    with serving(sconfig=configured(maxConcurrentStreams=Just(1))) as (port, _):  #610 (line in Coconut source)
        assert exchange(port, headers(1, *fields(b"/throw")), n=1) == [  #611 (line in Coconut source)
            "RST_STREAM 1 InternalError",]  #612 (line in Coconut source)
        # its place is free again
        with connected(port, headers(1, *fields(b"/throw"))) as sock:  #615 (line in Coconut source)
            frames_until(sock, lambda f: f[0] == FrameRSTStream)  #616 (line in Coconut source)
            sock.sendall(headers(3))  #617 (line in Coconut source)
            assert described(frames_until(sock, lambda f: f[0] == FrameData)[-1]) == (  #618 (line in Coconut source)
                "DATA 3 6 END_STREAM")  #619 (line in Coconut source)
        assert exchange(port, headers(1, *fields(b"/throw-body")), n=1)[-1] == (  #621 (line in Coconut source)
            "RST_STREAM 1 InternalError")  #622 (line in Coconut source)



@pytest.mark.filterwarnings(  #626 (line in Coconut source)
    "ignore::pytest.PytestUnhandledThreadExceptionWarning")  # which says what the handler raised  #627 (line in Coconut source)
def test_failing_requests():  #629 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    def fail(write, flush) -> IO:  #630 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(write(byteString(b"x")), throwIO(  #630 (line in Coconut source)
            ValueError("no more")))  #631 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail, None, lambda: {"IO": lambda: IO})  #630 (line in Coconut source)


    @do  #634 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #635 (line in Coconut source)
    async def client(send, aux) -> IO:  #635 (line in Coconut source)
        failed = await try_(  #636 (line in Coconut source)
            send(C.requestStreaming(b"POST", b"/count", [], fail), response_body))  #637 (line in Coconut source)
        cancelled = await try_(send(C.requestStreamingIface(  #639 (line in Coconut source)
            b"POST", b"/count", [], lambda iface: iface.outBodyCancel(nothing))  #640 (line in Coconut source)
            , response_body))  #641 (line in Coconut source)
        reset = await try_(send(get(b"/throw"), response_body))  #642 (line in Coconut source)
        fine = await send(get(b"/"), response_body)  #643 (line in Coconut source)
        return IO.__pure__((failed, cancelled, reset, fine))  #644 (line in Coconut source)


    with serving() as (port, _):  #646 (line in Coconut source)
        failed, cancelled, reset, fine = asking(port, client)  #647 (line in Coconut source)
        assert (_coconut.isinstance)(failed.x, ValueError)  #648 (line in Coconut source)
        assert cancelled.x == C.StreamCancelled()  #649 (line in Coconut source)
        assert reset.x == C.StreamErrorIsReceived(InternalError, 5)  #650 (line in Coconut source)
        assert fine == b"Hello!", TYPE_CHECKING or _coconut_assert_msg('fine == b"Hello!"', 'fine', fine)  #651 (line in Coconut source)



def test_streaming_bodies():  #654 (line in Coconut source)
    """What can be done with a body, and when."""  #655 (line in Coconut source)
    kept = unIO(newEmptyMVar)  #656 (line in Coconut source)

    @do  #658 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #659 (line in Coconut source)
    async def body(iface) -> IO:  #659 (line in Coconut source)
        await iface.outBodyPush(byteString(b"abc"))  #660 (line in Coconut source)
        await iface.outBodyPushFinal(byteString(b"def"))  #661 (line in Coconut source)
        late = await try_(iface.outBodyPush(byteString(b"ghi")))  #662 (line in Coconut source)
        return putMVar(kept, (iface, late))  #663 (line in Coconut source)


    @do  #665 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #666 (line in Coconut source)
    async def client(send, aux) -> IO:  #666 (line in Coconut source)
        echoed = await send(  #667 (line in Coconut source)
            C.requestStreamingIface(b"POST", b"/echo", [], body), response_body)  #668 (line in Coconut source)
        iface, late = await takeMVar(kept)  #670 (line in Coconut source)
        unfinished = await newEmptyMVar  #671 (line in Coconut source)
        again = await send(  #672 (line in Coconut source)
            C.requestStreamingIface(b"POST", b"/echo", [], _coconut_partial(putMVar, unfinished)),  #673 (line in Coconut source)
            response_body)  #674 (line in Coconut source)
        later = await takeMVar(unfinished)  #676 (line in Coconut source)
        over = await try_(later.outBodyPush(byteString(b"more")))  #677 (line in Coconut source)
        return IO.__pure__((echoed, late.x, again, over.x))  #678 (line in Coconut source)


    with serving() as (port, _):  #680 (line in Coconut source)
        assert asking(port, client) == (  #681 (line in Coconut source)
            b"abcdef", C.StreamPushedFinal(), b"", C.StreamOutOfScope())  #682 (line in Coconut source)


# Windows:



def test_windows():  #689 (line in Coconut source)
    def asked(window: int, path: bytes) -> (_coconut.typing.Tuple[int, str]):  #690 (line in Coconut source)
        """How much came, and the last frame, at the end of the message or window."""  #691 (line in Coconut source)
        with serving() as (port, _):  #692 (line in Coconut source)
            with connected(  #693 (line in Coconut source)
                port,  #694 (line in Coconut source)
                frame(SettingsFrame([(SettingsInitialWindowSize, window),])),  #695 (line in Coconut source)
                headers(1, *fields(path))  #696 (line in Coconut source)
                ) as sock:  #697 (line in Coconut source)
                return got(sock, window, 0)  #698 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"int": lambda: int, "bytes": lambda: bytes, "_coconut": lambda: _coconut, "str": lambda: str})  #690 (line in Coconut source)


    @_coconut_tco  #700 (line in Coconut source)
    def got(sock: T.Any, window: int, before: int) -> (_coconut.typing.Tuple[int, str]):  #700 (line in Coconut source)
        while True:  #700 (line in Coconut source)
            new = next_about_streams(sock)  #701 (line in Coconut source)
            total = before + (len(new[2].body) if new[0] == FrameData else 0)  #702 (line in Coconut source)
            if testEndStream(new[1].flags):  #703 (line in Coconut source)
                return (total, "END_STREAM")  #704 (line in Coconut source)
            if total < window:  #705 (line in Coconut source)
                try:  #706 (line in Coconut source)
                    _coconut_tre_check_0 = got is _coconut_recursive_func_0  #706 (line in Coconut source)
                except _coconut.NameError:  #706 (line in Coconut source)
                    _coconut_tre_check_0 = False  #706 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #706 (line in Coconut source)
                    (sock, window, before,) = (sock, window, total,)  #706 (line in Coconut source)
                    continue  #706 (line in Coconut source)
                else:  #706 (line in Coconut source)
                    return _coconut_tail_call_of(got)(sock, window, total)  #706 (line in Coconut source)

            sock.settimeout(0.2)  #707 (line in Coconut source)
            last = frames_until(sock, lambda f: testEndStream(f[1].flags))  #708 (line in Coconut source)
            return (total, "END_STREAM" if last else "more")  #709 (line in Coconut source)
            return None  #700 (line in Coconut source)

    _coconut_recursive_func_0 = got  #700 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(got, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "str": lambda: str})  #700 (line in Coconut source)


    assert asked(1000, b"/exact/1000") == (1000, "END_STREAM")  #711 (line in Coconut source)
    assert asked(100000, b"/exact/65535") == (65535, "END_STREAM")  #712 (line in Coconut source)
    assert asked(1000, b"/trailers/1000") == (1000, "END_STREAM")  #713 (line in Coconut source)
    assert asked(1000, b"/exact/1001") == (1000, "more")  #714 (line in Coconut source)



def test_shut_window():  #717 (line in Coconut source)
    """Responses without a body go on while others wait for a window."""  #718 (line in Coconut source)
    with serving() as (port, _):  #719 (line in Coconut source)
        with connected(  #720 (line in Coconut source)
            port,  #721 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 1000000),])),  #722 (line in Coconut source)
            headers(1, *fields(b"/endless"))  #723 (line in Coconut source)
            ) as sock:  #724 (line in Coconut source)
            _take(sock, 65535)  #725 (line in Coconut source)
            sock.sendall(headers(3, *fields(b"/none")))  #726 (line in Coconut source)
            assert described(next_about_streams(sock)) == "HEADERS 3 END_STREAM"  #727 (line in Coconut source)
            sock.sendall(frame(WindowUpdateFrame(5)))  #728 (line in Coconut source)
            assert described(next_about_streams(sock)) == "DATA 1 5"  #729 (line in Coconut source)



@_coconut_tco  #732 (line in Coconut source)
def _take(sock: _socket.socket, n: int) -> None:  #732 (line in Coconut source)
    """Receives so much DATA."""  #733 (line in Coconut source)
    if n > 0:  #734 (line in Coconut source)
        _, _, payload = frames_until(sock, lambda f: f[0] == FrameData)[-1]  #735 (line in Coconut source)
        return _coconut_tail_call_of(_take)(sock, n - len(payload.body))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #732 (line in Coconut source)


def next_about_streams(sock: _socket.socket) -> T.Any:  #739 (line in Coconut source)
    return frames_until(  #739 (line in Coconut source)
        sock, lambda f: f[1].streamId != 0  #740 (line in Coconut source)
        )[-1]  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_about_streams)  #739 (line in Coconut source)


def test_settings_change_windows():  #744 (line in Coconut source)
    with serving() as (port, _):  #745 (line in Coconut source)
        frames = exchanged(  #746 (line in Coconut source)
            port,  #747 (line in Coconut source)
            headers(1, *fields(b"/endless")),  #748 (line in Coconut source)
            frame(WindowUpdateFrame(2**31 - 65536), 1),  #749 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 2**31 - 1),])))  #750 (line in Coconut source)
        assert goodbye(frames)[0] == FlowControlError  #752 (line in Coconut source)



def test_flow_control():  #755 (line in Coconut source)
    """A server only takes as much as it said it would."""  #756 (line in Coconut source)
    body = b"a" * 5000  #757 (line in Coconut source)
    with serving(sconfig=configured(initialWindowSize=1000)) as (port, _):  #758 (line in Coconut source)
        # (until the client knows, it may send as much as HTTP/2 allows by default)
        assert recorded(port, record(b"5000"), data(1, body, True)) == Right(5000)  #760 (line in Coconut source)
        frames = exchanged(  #761 (line in Coconut source)
            port, SETTINGS_ACK, post(1, b"/slow/500"), data(1, body, True))  #762 (line in Coconut source)
        assert goodbye(frames) == (EnhanceYourCalm, b"exceeds stream flow-control limit")  #764 (line in Coconut source)



def test_connection_flow_control():  #767 (line in Coconut source)
    with serving(sconfig=H.defaultServerConfig._replace(connectionWindowSize=65535)) as (  #768 (line in Coconut source)
        port,  #769 (line in Coconut source)
        _,):  #770 (line in Coconut source)
        frames = exchanged(  #772 (line in Coconut source)
            port,  #773 (line in Coconut source)
            post(1, b"/slow/500"),  #774 (line in Coconut source)
            *[data(1, b"a" * 16384) for _ in range(5)])  #775 (line in Coconut source)
        assert goodbye(frames) == (  #777 (line in Coconut source)
            EnhanceYourCalm,  #778 (line in Coconut source)
            b"exceeds connection flow-control limit")  #779 (line in Coconut source)



def test_unread_body():  #783 (line in Coconut source)
    """What handlers don't read doesn't fill the connection's window."""  #784 (line in Coconut source)
    with serving(sconfig=H.defaultServerConfig._replace(connectionWindowSize=65535)) as (  #785 (line in Coconut source)
        port,  #786 (line in Coconut source)
        _,):  #787 (line in Coconut source)
        @do  #789 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #790 (line in Coconut source)
        async def client(send, aux) -> IO:  #790 (line in Coconut source)
            body = byteString(b"u" * 100000)  #791 (line in Coconut source)
            unread = await send(  #792 (line in Coconut source)
                C.requestBuilder(b"POST", b"/unread", [], body), response_body)  #793 (line in Coconut source)
            counted = await send(  #795 (line in Coconut source)
                C.requestBuilder(b"POST", b"/count", [], body), response_body)  #796 (line in Coconut source)
            return IO.__pure__((unread, counted))  #798 (line in Coconut source)


        assert asking(port, client) == (b"never mind", b"100000")  #800 (line in Coconut source)



def test_abandoned_responses():  #803 (line in Coconut source)
    """Responses that aren't read to the end give their streams and windows back."""  #804 (line in Coconut source)
    done = ValueError("done with it")  #805 (line in Coconut source)

    @do  #807 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO})  #808 (line in Coconut source)
    async def some_of(n: int, res) -> IO:  #808 (line in Coconut source)
        await C.getResponseBodyChunk(res)  #809 (line in Coconut source)
        return throwIO(done) if n % 2 else IO.__pure__(())  #810 (line in Coconut source)


    @do  #812 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #813 (line in Coconut source)
    async def client(send, aux) -> IO:  #813 (line in Coconut source)
        results = await traverse(  #814 (line in Coconut source)
            lambda n: try_(send(get(b"/endless"), _coconut_partial(some_of, n)), ValueError), range(70))  #815 (line in Coconut source)
        last = await send(get(b"/"), response_body)  #817 (line in Coconut source)
        return IO.__pure__((results, last))  #818 (line in Coconut source)


    with serving(sconfig=configured(rstRateLimit=1000)) as (port, _):  #820 (line in Coconut source)
        results, last = asking(port, client)  #821 (line in Coconut source)
        assert [(isinstance)(result, Left) for result in results] == [False, True] * 35  #822 (line in Coconut source)
        assert last == b"Hello!", TYPE_CHECKING or _coconut_assert_msg('last == b"Hello!"', 'last', last)  #823 (line in Coconut source)


# Streams:



def test_concurrency():  #829 (line in Coconut source)
    with serving(sconfig=configured(maxConcurrentStreams=Just(1))) as (port, _):  #830 (line in Coconut source)
        assert [d for d in exchange(  #831 (line in Coconut source)
            port,  #832 (line in Coconut source)
            headers(1, *fields(b"/slow/300")),  #833 (line in Coconut source)
            frame(RSTStreamFrame(Cancel), 1),  #834 (line in Coconut source)
            headers(3, *fields(b"/slow/300")),  #835 (line in Coconut source)
            headers(5),  #836 (line in Coconut source)
            n=1  #837 (line in Coconut source)
            ) if d.startswith(("RST", "GOAWAY"))] == ["RST_STREAM 5 RefusedStream",]  #838 (line in Coconut source)



def test_waiting_for_a_stream():  #841 (line in Coconut source)
    """Requests wait until the server takes them."""  #842 (line in Coconut source)
    with serving(sconfig=configured(maxConcurrentStreams=Just(2))) as (port, _):  #843 (line in Coconut source)
        # (the first tells the client how many the server takes)
        @_coconut_tco  #845 (line in Coconut source)
        def client(  #845 (line in Coconut source)
            send,  #846 (line in Coconut source)
            aux  #847 (line in Coconut source)
            ) -> IO:  #848 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(send(get(b"/"), response_body), mapConcurrently(  #848 (line in Coconut source)
                lambda _: send(get(b"/slow/10"), response_body), range(20)))  #849 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None,  #845 (line in Coconut source)
            lambda: {"IO": lambda: IO})  #848 (line in Coconut source)


        assert list(asking(port, client)) == [b"slow",] * 20  #852 (line in Coconut source)



def test_idle_and_closed_streams():  #855 (line in Coconut source)
    with serving() as (port, _):  #856 (line in Coconut source)
        assert exchange(port, frame(PriorityFrame(Priority(False, 3, 16)), 5), headers(1), n=2) == [  #857 (line in Coconut source)
            "HEADERS 1", "DATA 1 6 END_STREAM"]  #858 (line in Coconut source)
        assert goodbye(exchanged(port, data(1, b"x")))[0] == ProtocolError  #860 (line in Coconut source)
        assert goodbye(exchanged(port, headers(2)))[0] == ProtocolError  #861 (line in Coconut source)
        assert (  #862 (line in Coconut source)
            goodbye(exchanged(port, frame(WindowUpdateFrame(1), 1)))[0] == ProtocolError)  #863 (line in Coconut source)
        assert goodbye(exchanged(port, headers(3), headers(1)))[0] == ProtocolError  #865 (line in Coconut source)
        # (the header's own stream is half closed until it's answered)
        assert goodbye(exchanged(  #867 (line in Coconut source)
            port, headers(1, *fields(b"/slow/200")), headers(1)  #868 (line in Coconut source)
            ))[0] == StreamClosed  #869 (line in Coconut source)
        with connected(port, headers(1)) as sock:  #870 (line in Coconut source)
            frames_until(sock, lambda f: f[0] == FrameData)  #871 (line in Coconut source)
            sock.sendall(headers(1))  #872 (line in Coconut source)
            assert goodbye(frames_until(sock, const(False)))[0] == ProtocolError  #873 (line in Coconut source)



def test_field_blocks():  #876 (line in Coconut source)
    fragment = block(*fields())  #877 (line in Coconut source)
    intruders = [  #878 (line in Coconut source)
        frame(PingFrame(b"12345678")),  #879 (line in Coconut source)
        headers(3),  #880 (line in Coconut source)
        data(1, b""),  #881 (line in Coconut source)
        SETTINGS,  #882 (line in Coconut source)
        continuation(3, b""),  #883 (line in Coconut source)
        b"\0\0\0\xfa\0\0\0\0\1"]  #884 (line in Coconut source)
    opened = frame(HeadersFrame(nothing, fragment[:5]), 1, END_STREAM)  #886 (line in Coconut source)
    with serving() as (port, _):  #887 (line in Coconut source)
        assert [  #888 (line in Coconut source)
            (goodbye(frames), FramePing in [kind for kind, _, _ in frames])  #889 (line in Coconut source)
            for frames in [  #890 (line in Coconut source)
                exchanged(port, opened, intruder, continuation(1, fragment[5:]))  #891 (line in Coconut source)
                for intruder in intruders]  #892 (line in Coconut source)
            ] == [((ProtocolError, b"continuation frame must follow"), False),] * len(intruders)  #894 (line in Coconut source)
        assert exchange(port, opened, continuation(1, fragment[5:]), n=2) == [  #895 (line in Coconut source)
            "HEADERS 1", "DATA 1 6 END_STREAM"]  #896 (line in Coconut source)
        assert exchange(  #898 (line in Coconut source)
            port,  #899 (line in Coconut source)
            frame(HeadersFrame(nothing, b""), 1, END_STREAM),  #900 (line in Coconut source)
            continuation(1, fragment),  #901 (line in Coconut source)
            n=2  #902 (line in Coconut source)
            ) == ["HEADERS 1", "DATA 1 6 END_STREAM"]  #903 (line in Coconut source)



def test_unknown_frames():  #906 (line in Coconut source)
    def unknown(size: int, sid: int) -> bytes:  #907 (line in Coconut source)
        return (size.to_bytes(3, "big") + b"\xfa\xff" + sid.to_bytes(4, "big") + bytes(size))  #908 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(unknown, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #907 (line in Coconut source)


    with serving() as (port, _):  #911 (line in Coconut source)
        assert exchange(port, unknown(5, 0), unknown(5, 2), unknown(16384, 3), headers(1), n=2) == [  #912 (line in Coconut source)
            "HEADERS 1", "DATA 1 6 END_STREAM"]  #913 (line in Coconut source)
        assert goodbye(exchanged(port, unknown(16385, 2)))[0] == FrameSizeError  #915 (line in Coconut source)



def test_header_tables():  #918 (line in Coconut source)
    insert = b"\x82\x86\x84\x41\x09127.0.0.1"  #919 (line in Coconut source)
    refer = b"\x82\x86\x84\xbe"  #920 (line in Coconut source)

    @_coconut_tco  #922 (line in Coconut source)
    def asked(sid: int, fragment: bytes) -> bytes:  #922 (line in Coconut source)
        return _coconut_tail_call_of(frame)(  #922 (line in Coconut source)
            HeadersFrame(nothing, fragment), sid, END_STREAM | END_HEADERS)  #923 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #922 (line in Coconut source)


    with serving(sconfig=configured(headerTableSize=0)) as (port, _):  #926 (line in Coconut source)
        assert sorted([d for d in exchange(  #927 (line in Coconut source)
            port,  #928 (line in Coconut source)
            asked(1, insert),  #929 (line in Coconut source)
            asked(3, refer),  #930 (line in Coconut source)
            SETTINGS_ACK,  #931 (line in Coconut source)
            asked(5, b"\x20" + insert),  #932 (line in Coconut source)
            n=6  #933 (line in Coconut source)
            ) if d.startswith("H")]) == ["HEADERS 1", "HEADERS 3", "HEADERS 5"]  #934 (line in Coconut source)
        assert goodbye(  #935 (line in Coconut source)
            exchanged(port, SETTINGS_ACK, asked(1, b"\x3f\xe1\x1f" + insert))  #936 (line in Coconut source)
            )[0] == CompressionError  #937 (line in Coconut source)



def test_last_settings():  #940 (line in Coconut source)
    """The client's table is as large as the last of its settings says."""  #941 (line in Coconut source)
    with serving() as (port, _):  #942 (line in Coconut source)
        frames = exchanged(port, frame(SettingsFrame([  #943 (line in Coconut source)
            (SettingsTokenHeaderTableSize, 4096), (SettingsTokenHeaderTableSize, 0)]))  #944 (line in Coconut source)
            , headers(1), n=2)  #945 (line in Coconut source)
        assert [  #946 (line in Coconut source)
            payload.fragment[:1] for kind, _, payload in frames if kind == FrameHeaders  #947 (line in Coconut source)
            ] == [b"\x20",]  #948 (line in Coconut source)


# Attacks:



def test_attacks():  #954 (line in Coconut source)
    ping = frame(PingFrame(b"attacked"))  #955 (line in Coconut source)
    empty = frame(HeadersFrame(nothing, b""), 1)  #956 (line in Coconut source)
    with serving() as (port, _):  #957 (line in Coconut source)
        assert goodbye(exchanged(port, *[SETTINGS,] * 20)) == (  #958 (line in Coconut source)
            EnhanceYourCalm, b"too many settings")  #959 (line in Coconut source)
        assert goodbye(exchanged(port, *[ping,] * 30)) == (  #961 (line in Coconut source)
            EnhanceYourCalm,  #962 (line in Coconut source)
            b"too many ping")  #963 (line in Coconut source)
        assert goodbye(exchanged(port, empty, *[continuation(1, b"", False),] * 30)) == (  #965 (line in Coconut source)
            EnhanceYourCalm, b"too many empty continuation")  #966 (line in Coconut source)
        assert goodbye(exchanged(port, empty, *[continuation(1, b"x", False),] * 30)) == (  #968 (line in Coconut source)
            EnhanceYourCalm, b"Header is too fragmented")  #969 (line in Coconut source)
        assert goodbye(exchanged(port, post(1, b"/count"), *[data(1, b""),] * 30)) == (  #971 (line in Coconut source)
            EnhanceYourCalm, b"too many empty data")  #972 (line in Coconut source)



@pytest.mark.parametrize("rate, burst, n, expected", [  #976 (line in Coconut source)
    (33, 100, 64, None),  #977 (line in Coconut source)
    (33, 100, 2000, (EnhanceYourCalm, b"too many rst_stream")),  #978 (line in Coconut source)
    (4, 4, 10, (EnhanceYourCalm, b"too many rst_stream")),  #979 (line in Coconut source)
    (1000, 100, 200, None)])  #980 (line in Coconut source)
def test_rapid_reset(rate, burst, n, expected):  #982 (line in Coconut source)
    resets = [  #983 (line in Coconut source)
        post(sid, b"/count") + frame(RSTStreamFrame(Cancel), sid)  #984 (line in Coconut source)
        for sid in range(1, 2 * n, 2)]  #985 (line in Coconut source)
    with serving(sconfig=configured(rstRateLimit=rate, rstBurstLimit=burst)) as (  #987 (line in Coconut source)
        port,  #988 (line in Coconut source)
        _,):  #989 (line in Coconut source)
        with connected(port, *resets, headers(2 * n + 1)) as sock:  #991 (line in Coconut source)
            # (until that's answered, if the server is still there)
            assert (  #993 (line in Coconut source)
                goodbye(frames_until(sock, lambda f: f[1].streamId == 2 * n + 1)) == expected)  #994 (line in Coconut source)



def test_made_you_reset():  #998 (line in Coconut source)
    """Making a server reset streams is as bad as resetting them."""  #999 (line in Coconut source)
    wrong = [  #1000 (line in Coconut source)
        post(sid, b"/count") + frame(WindowUpdateFrame(2**31 - 1), sid)  #1001 (line in Coconut source)
        for sid in range(1, 40, 2)]  #1002 (line in Coconut source)
    with serving(sconfig=configured(rstRateLimit=4, rstBurstLimit=4)) as (port, _):  #1004 (line in Coconut source)
        assert goodbye(exchanged(port, *wrong)) == (  #1005 (line in Coconut source)
            EnhanceYourCalm,  #1006 (line in Coconut source)
            b"too many stream errors")  #1007 (line in Coconut source)



def test_unread_flood():  #1011 (line in Coconut source)
    """A client that reads nothing of what it causes isn't read any more either."""  #1012 (line in Coconut source)
    sconfig = configured(pingRateLimit=10**9)  #1013 (line in Coconut source)
    pings = frame(PingFrame(b"flooding")) * 1000  #1014 (line in Coconut source)
    with serving(sconfig=sconfig) as (port, _):  #1015 (line in Coconut source)
        with connected(port) as sock:  #1016 (line in Coconut source)
            sock.settimeout(0.5)  #1017 (line in Coconut source)

            @_coconut_tco  #1019 (line in Coconut source)
            def flood(n: int) -> int:  #1019 (line in Coconut source)
                while True:  #1019 (line in Coconut source)
                    try:  #1020 (line in Coconut source)
                        sock.sendall(pings)  #1021 (line in Coconut source)
                    except _socket.timeout:  # (which is a TimeoutError from 3.10)  #1022 (line in Coconut source)
                        return n  #1023 (line in Coconut source)
                    if n > 5000:  #1024 (line in Coconut source)
                        return n  #1024 (line in Coconut source)
                    try:  #1024 (line in Coconut source)
                        _coconut_tre_check_0 = flood is _coconut_recursive_func_1  #1024 (line in Coconut source)
                    except _coconut.NameError:  #1024 (line in Coconut source)
                        _coconut_tre_check_0 = False  #1024 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #1024 (line in Coconut source)
                        (n,) = (n + 1,)  #1024 (line in Coconut source)
                        continue  #1024 (line in Coconut source)
                    else:  #1024 (line in Coconut source)
                        return _coconut_tail_call_of(flood)(n + 1)  #1024 (line in Coconut source)
                    return None  #1019 (line in Coconut source)

            _coconut_recursive_func_1 = flood  #1019 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(flood, None, lambda: {"int": lambda: int})  #1019 (line in Coconut source)


            assert flood(0) < 5000  #1026 (line in Coconut source)


# Endings:



def test_lasting_goodbye():  #1032 (line in Coconut source)
    """A GOAWAY says which requests were taken."""  #1033 (line in Coconut source)
    with serving() as (port, _):  #1034 (line in Coconut source)
        frames = exchanged(  #1035 (line in Coconut source)
            port,  #1036 (line in Coconut source)
            headers(1, *fields(b"/slow/300")),  #1037 (line in Coconut source)
            headers(3, *fields(b"/slow/300")),  #1038 (line in Coconut source)
            headers(2))  #1039 (line in Coconut source)
        assert frames[-1][2] == GoAwayFrame(3, ProtocolError, b"stream id should be odd")  #1041 (line in Coconut source)



def test_handlers_are_told():  #1044 (line in Coconut source)
    def asked(wait: T.Any) -> T.Any:  #1045 (line in Coconut source)
        told = unIO(newEmptyMVar)  #1046 (line in Coconut source)

        @_coconut_tco  #1048 (line in Coconut source)
        def handler(req, aux, respond) -> IO:  #1048 (line in Coconut source)
            return _coconut_tail_call_of(wait(req, respond).__bind__)(_coconut_partial(  #1048 (line in Coconut source)
                putMVar, told))  #1049 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"IO": lambda: IO})  #1048 (line in Coconut source)


        with serving(handler) as (port, _):  #1052 (line in Coconut source)
            connected(port, post(1, b"/")).close()  #1053 (line in Coconut source)
            return unIO(takeMVar(told))  #1054 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"T": lambda: T})  #1045 (line in Coconut source)


    assert asked(lambda req, respond: try_(request_body(req))).x == C.ConnectionIsClosed()  #1056 (line in Coconut source)



def test_reset_handlers():  #1059 (line in Coconut source)
    """A handler whose stream was reset isn't left waiting."""  #1060 (line in Coconut source)
    told = unIO(newEmptyMVar)  #1061 (line in Coconut source)

    @do  #1063 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1064 (line in Coconut source)
    async def handler(req, aux, respond) -> IO:  #1064 (line in Coconut source)
        await threadDelay(200000)  #1065 (line in Coconut source)
        result = await try_(respond(text(b"late"), []))  #1066 (line in Coconut source)
        return putMVar(told, result)  #1067 (line in Coconut source)


    with serving(handler) as (port, _):  #1069 (line in Coconut source)
        with connected(port, headers(1), frame(RSTStreamFrame(Cancel), 1)):  #1070 (line in Coconut source)
            assert unIO(takeMVar(told)).x == C.StreamErrorIsReceived(Cancel, 1)  #1071 (line in Coconut source)



def test_goodbye_from_the_client():  #1074 (line in Coconut source)
    with serving() as (port, ends):  #1075 (line in Coconut source)
        assert exchange(  #1076 (line in Coconut source)
            port, headers(1, *fields(b"/slow/200")), frame(GoAwayFrame(0, NoError, b""))  #1077 (line in Coconut source)
            ) == ["HEADERS 1", "DATA 1 4 END_STREAM", "GOAWAY 1 NoError"]  #1078 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1079 (line in Coconut source)



def test_graceful_shutdown():  #1082 (line in Coconut source)
    """What was asked for before the server goes away for good is answered."""  #1083 (line in Coconut source)
    shutdown = unIO(newTVarIO(False))  #1084 (line in Coconut source)

    @_coconut_tco  #1086 (line in Coconut source)
    def run(config) -> IO:  #1086 (line in Coconut source)
        return _coconut_tail_call_of(H.runGracefully)(  #1086 (line in Coconut source)
            H.defaultServerConfig, config, server, readTVar(shutdown).__bind__(check))  #1087 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1086 (line in Coconut source)


    with serving(run=run) as (port, ends):  #1090 (line in Coconut source)
        with connected(port, headers(1, *fields(b"/slow/600"))) as sock:  #1091 (line in Coconut source)
            time.sleep(0.2)  #1092 (line in Coconut source)
            unIO(atomically(writeTVar(shutdown, True)))  #1093 (line in Coconut source)
            going = frames_until(sock, lambda f: f[0] == FramePing)  #1094 (line in Coconut source)
            assert described_all(going) == ["GOAWAY 2147483647 NoError",]  #1095 (line in Coconut source)
            sock.sendall(headers(3, *fields(b"/slow/600")) + frame(  #1096 (line in Coconut source)
                PingFrame(going[-1][2].opaque), 0, 1))  #1097 (line in Coconut source)
            assert described(frames_until(sock, lambda f: described(f) is not None)[-1]) == (  #1099 (line in Coconut source)
                "GOAWAY 3 NoError")  #1100 (line in Coconut source)
            sock.sendall(headers(5))  #1102 (line in Coconut source)
            assert described_all(frames_until(sock, const(False))) == [  #1103 (line in Coconut source)
                "RST_STREAM 5 RefusedStream",  #1104 (line in Coconut source)
                "HEADERS 1",  #1105 (line in Coconut source)
                "DATA 1 4 END_STREAM",  #1106 (line in Coconut source)
                "HEADERS 3",  #1107 (line in Coconut source)
                "DATA 3 4 END_STREAM",  #1108 (line in Coconut source)
                "GOAWAY 3 NoError"]  #1109 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1111 (line in Coconut source)
        # one that hasn't even begun ends at once
        with _socket.create_connection(("127.0.0.1", port), 5) as late:  #1113 (line in Coconut source)
            assert late.recv(100) == b""  #1114 (line in Coconut source)



def test_draining_has_a_limit():  #1117 (line in Coconut source)
    shutdown = unIO(newTVarIO(False))  #1118 (line in Coconut source)
    sconfig = H.defaultServerConfig._replace(drainTimeout=500000)  #1119 (line in Coconut source)

    @_coconut_tco  #1121 (line in Coconut source)
    def run(config) -> IO:  #1121 (line in Coconut source)
        return _coconut_tail_call_of(H.runGracefully)(  #1121 (line in Coconut source)
            sconfig, config, server, readTVar(shutdown).__bind__(check))  #1122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1121 (line in Coconut source)


    with serving(run=run) as (port, ends):  #1125 (line in Coconut source)
        with connected(  #1126 (line in Coconut source)
            port,  #1127 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 2**31 - 1),])),  #1128 (line in Coconut source)
            frame(WindowUpdateFrame(2**31 - 65536)),  #1129 (line in Coconut source)
            headers(1, *fields(b"/endless"))):  #1130 (line in Coconut source)
            time.sleep(0.2)  #1132 (line in Coconut source)
            unIO(atomically(writeTVar(shutdown, True)))  #1133 (line in Coconut source)
            assert eventually(lambda: ends)[0].x == C.ConnectionIsTimeout()  #1134 (line in Coconut source)



def test_reads_that_cannot_give_up():  #1137 (line in Coconut source)
    """Configurations whose functions don't stop by themselves."""  #1138 (line in Coconut source)

    @_coconut_tco  #1140 (line in Coconut source)
    def simple(config) -> T.Any:  #1140 (line in Coconut source)
        return _coconut_tail_call_of(config._replace)(  #1140 (line in Coconut source)
            confReadNWith=nothing, confSendAllWith=nothing)  #1141 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(simple, None, lambda: {"T": lambda: T})  #1140 (line in Coconut source)


    with serving(timeout=300000, change=simple) as (port, ends):  #1144 (line in Coconut source)
        assert asking(  #1145 (line in Coconut source)
            port,  #1146 (line in Coconut source)
            lambda send, aux: send(get(b"/exact/100000"), response_body),  #1147 (line in Coconut source)
            change=simple  #1148 (line in Coconut source)
            ) == b"a" * 100000  #1149 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1150 (line in Coconut source)
        with _socket.create_connection(("127.0.0.1", port), 5):  #1151 (line in Coconut source)
            assert (  #1152 (line in Coconut source)
                eventually(lambda: len(ends) > 1) and ends[1].x == C.ConnectionIsTimeout())  #1153 (line in Coconut source)


# Clients' connections:



def test_requests_after_the_end():  #1160 (line in Coconut source)
    kept = unIO(newEmptyMVar)  #1161 (line in Coconut source)
    with serving() as (port, _):  #1162 (line in Coconut source)
        asking(port, lambda send, aux: putMVar(kept, send))  #1163 (line in Coconut source)
        send = unIO(takeMVar(kept))  #1164 (line in Coconut source)
        assert (  #1165 (line in Coconut source)
            raised(lambda: unIO(send(get(b"/"), response_body))) == C.ConnectionIsClosed())  #1166 (line in Coconut source)



def answering(  #1170 (line in Coconut source)
    respond: _coconut.typing.Callable[[_socket.socket], T.Any],  #1171 (line in Coconut source)
    client: T.Any,  #1172 (line in Coconut source)
    cconfig: T.Any=C.defaultClientConfig  #1173 (line in Coconut source)
    ) -> T.Any:  #1174 (line in Coconut source)
    """What a client gets from a server that sends any frames it likes."""  #1175 (line in Coconut source)
    listener = _socket.create_server(("127.0.0.1", 0))  #1176 (line in Coconut source)

    def serve() -> None:  #1178 (line in Coconut source)
        sock, _ = listener.accept()  #1179 (line in Coconut source)
        with sock:  #1180 (line in Coconut source)
            sock.settimeout(10)  #1181 (line in Coconut source)
            assert (  #1182 (line in Coconut source)
                sock.recv(len(connectionPreface), _socket.MSG_WAITALL)  #1183 (line in Coconut source)
                == connectionPreface)  #1184 (line in Coconut source)
            sock.sendall(SETTINGS)  #1186 (line in Coconut source)
            respond(sock)  #1187 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #1178 (line in Coconut source)


    thread = threading.Thread(target=serve, daemon=True)  #1189 (line in Coconut source)
    thread.start()  #1190 (line in Coconut source)
    try:  #1191 (line in Coconut source)
        return unIO(try_(IO(lambda: asking(listener.getsockname()[1], client, cconfig))))  #1192 (line in Coconut source)
    finally:  #1193 (line in Coconut source)
        listener.close()  #1194 (line in Coconut source)
        thread.join(10)  #1195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answering)  #1170 (line in Coconut source)


def until_request(sock: _socket.socket, sid: int) -> None:  #1198 (line in Coconut source)
    frames_until(sock, lambda f: f[0] == FrameHeaders and f[1].streamId == sid)  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(until_request)  #1198 (line in Coconut source)


OK = block((b":status", b"200"))  #1202 (line in Coconut source)


@_coconut_tco  #1205 (line in Coconut source)
def answer(  #1205 (line in Coconut source)
    sid: int,  #1206 (line in Coconut source)
    fragment: bytes=OK,  #1207 (line in Coconut source)
    flags: int=END_STREAM | END_HEADERS  #1208 (line in Coconut source)
    ) -> bytes:  #1209 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #1209 (line in Coconut source)
        HeadersFrame(nothing, fragment), sid, flags)  #1210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer)  #1205 (line in Coconut source)


@_coconut_tco  #1214 (line in Coconut source)
def status(send: T.Any, path: bytes=b"/") -> IO:  #1214 (line in Coconut source)
    return _coconut_tail_call_of(send)(  #1214 (line in Coconut source)
        get(path), lambda res: IO.__pure__(status_of(res)))  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #1214 (line in Coconut source)


@pytest.mark.parametrize("bad", [  #1219 (line in Coconut source)
    b"\x00\x01a\x01b",  #1220 (line in Coconut source)
    b"\x08\x05200\r\n",  #1221 (line in Coconut source)
    b"\x88\x84",  #1222 (line in Coconut source)
    b"\x88\x00\x11transfer-encoding\x07chunked"])  #1223 (line in Coconut source)
def test_bad_responses(bad):  #1225 (line in Coconut source)
    def respond(sock) -> None:  #1226 (line in Coconut source)
        until_request(sock, 1)  #1227 (line in Coconut source)
        sock.sendall(answer(1, bad))  #1228 (line in Coconut source)
        until_request(sock, 3)  #1229 (line in Coconut source)
        sock.sendall(answer(3))  #1230 (line in Coconut source)
        frames_until(sock, const(False))  #1231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1226 (line in Coconut source)


    @do  #1233 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1234 (line in Coconut source)
    async def client(send, aux) -> IO:  #1234 (line in Coconut source)
        failed = await try_(status(send))  #1235 (line in Coconut source)
        fine = await status(send)  #1236 (line in Coconut source)
        return IO.__pure__((failed.x, fine))  #1237 (line in Coconut source)


    assert answering(respond, client) == Right((  #1239 (line in Coconut source)
        C.StreamErrorIsSent(ProtocolError, 1, b"illegal header"), 200))  #1240 (line in Coconut source)



@_coconut_tco  #1244 (line in Coconut source)
def promise(path: bytes, sid: int, parent: int=1) -> bytes:  #1244 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #1244 (line in Coconut source)
        PushPromiseFrame(sid, block(  #1245 (line in Coconut source)
            (b":method", b"GET"),  #1246 (line in Coconut source)
            (b":scheme", b"http"),  #1247 (line in Coconut source)
            (b":path", path),  #1248 (line in Coconut source)
            (b":authority", b"localhost"))),  #1249 (line in Coconut source)
        parent,  #1251 (line in Coconut source)
        END_HEADERS)  #1252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(promise)  #1244 (line in Coconut source)


def test_promises():  #1256 (line in Coconut source)
    def split(sock) -> None:  #1257 (line in Coconut source)
        fragment = promise(b"/", 2)[9 + 4:]  #1258 (line in Coconut source)
        until_request(sock, 1)  #1259 (line in Coconut source)
        sock.sendall(  #1260 (line in Coconut source)
            frame(PushPromiseFrame(2, b""), 1)  #1261 (line in Coconut source)
            + continuation(1, fragment[:3], False)  #1262 (line in Coconut source)
            + continuation(1, fragment[3:])  #1263 (line in Coconut source)
            + answer(1))  #1264 (line in Coconut source)
        frames_until(sock, const(False))  #1266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #1257 (line in Coconut source)


    def within(sock) -> None:  #1268 (line in Coconut source)
        until_request(sock, 1)  #1269 (line in Coconut source)
        sock.sendall(answer(1, flags=0) + promise(b"/", 2) + continuation(1, b""))  #1270 (line in Coconut source)
        frames_until(sock, const(False))  #1271 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1268 (line in Coconut source)


    assert answering(split, lambda send, aux: status(send, b"/x")) == Right(200)  #1273 (line in Coconut source)
    failed = answering(within, lambda send, aux: status(send))  #1274 (line in Coconut source)
    assert (failed.x.code, failed.x.reason) == (  #1275 (line in Coconut source)
        ProtocolError,  #1276 (line in Coconut source)
        b"continuation frame must follow")  #1277 (line in Coconut source)



def test_unwanted_promises():  #1281 (line in Coconut source)
    """A client refuses what it can't use, and forgets what nobody asks for."""  #1282 (line in Coconut source)
    sent = []  #1283 (line in Coconut source)

    def respond(sock) -> None:  #1285 (line in Coconut source)
        until_request(sock, 1)  #1286 (line in Coconut source)
        elsewhere = promise(b"/", 2).replace(b"localhost", b"otherhost")  #1287 (line in Coconut source)
        sock.sendall(  #1288 (line in Coconut source)
            elsewhere  #1289 (line in Coconut source)
            + promise(b"/a", 4)  #1290 (line in Coconut source)
            + promise(b"/b", 6)  #1291 (line in Coconut source)
            + promise(b"/c", 8)  #1292 (line in Coconut source)
            + answer(1))  #1293 (line in Coconut source)
        sent.extend(described_all(frames_until(sock, const(False))))  # NOQA (to look at later)  #1295 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1285 (line in Coconut source)


    cconfig = C.defaultClientConfig._replace(cacheLimit=2)  #1297 (line in Coconut source)
    assert answering(respond, lambda send, aux:  #1298 (line in Coconut source)
        ((bind)(status(send, b"/x"), (lambda code: (seqM)(threadDelay(100000), IO.__pure__(code)))))  #1299 (line in Coconut source)
        , cconfig) == Right(200)  #1300 (line in Coconut source)
    assert sent[:2] == ["RST_STREAM 2 RefusedStream", "RST_STREAM 4 Cancel"]  #1301 (line in Coconut source)



@_coconut_tco  #1304 (line in Coconut source)
def deadline(microseconds: int) -> IO:  #1304 (line in Coconut source)
    return _coconut_tail_call_of(registerDelay(microseconds).__fmap__)(  #1304 (line in Coconut source)
        lambda late: readTVar(late).__bind__(check))  #1305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deadline)  #1304 (line in Coconut source)


def test_giving_up():  #1309 (line in Coconut source)
    @do  #1310 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1311 (line in Coconut source)
    async def client(send, aux) -> IO:  #1311 (line in Coconut source)
        soon = await deadline(200000)  #1312 (line in Coconut source)
        waiting = await C.sendRequestWith(send, get(b"/slow/5000"), response_body, soon)  #1313 (line in Coconut source)
        body = C.requestStreaming(b"POST", b"/echo", [], lambda write, flush:  #1314 (line in Coconut source)
            ((seqM)((seqM)(write(byteString(b"some")), flush), threadDelay(5000000))))  #1315 (line in Coconut source)
        later = await deadline(200000)  #1317 (line in Coconut source)
        reading = await C.sendRequestWith(send, body, response_body, later)  #1318 (line in Coconut source)
        never = await deadline(20000000)  #1319 (line in Coconut source)
        fine = await C.sendRequestWith(send, get(b"/"), response_body, never)  #1320 (line in Coconut source)
        return IO.__pure__((waiting, reading, fine))  #1321 (line in Coconut source)


    with serving() as (port, _):  #1323 (line in Coconut source)
        waiting, reading, fine = asking(port, client)  #1324 (line in Coconut source)
        assert (waiting, reading, fine) == (Left(()), Left(()), Right(b"Hello!"))  #1325 (line in Coconut source)
        giveUp = unIO(deadline(200000))  #1326 (line in Coconut source)
        assert unIO(runTCPClient("127.0.0.1", str(port), lambda s: C.allocSimpleConfig(s, 1).__bind__(  #1327 (line in Coconut source)
            lambda config: C.runWith(  #1328 (line in Coconut source)
                C.defaultClientConfig,  #1329 (line in Coconut source)
                config,  #1330 (line in Coconut source)
                lambda send, aux: send(get(b"/slow/5000"), response_body),  #1331 (line in Coconut source)
                giveUp)  #1332 (line in Coconut source)
            ))) == Left(())  #1334 (line in Coconut source)



def test_servers_that_go_away():  #1337 (line in Coconut source)
    """Requests that won't be answered fail, and the others don't."""  #1338 (line in Coconut source)

    def respond(sock) -> None:  #1340 (line in Coconut source)
        until_request(sock, 3)  #1341 (line in Coconut source)
        sock.sendall(frame(GoAwayFrame(1, NoError, b"")))  #1342 (line in Coconut source)
        time.sleep(0.1)  #1343 (line in Coconut source)
        sock.sendall(answer(1, flags=END_HEADERS) + data(1, b"hello", True))  #1344 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1340 (line in Coconut source)


    @do  #1346 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1347 (line in Coconut source)
    async def client(send, aux) -> IO:  #1347 (line in Coconut source)
        first = await newEmptyMVar  #1348 (line in Coconut source)
        await forkIO((bind)(try_(send(get(b"/"), response_body)), _coconut_partial(putMVar, first)))  #1349 (line in Coconut source)
        await threadDelay(50000)  #1350 (line in Coconut source)
        second = await try_(send(get(b"/"), response_body))  #1351 (line in Coconut source)
        third = await try_(send(get(b"/"), response_body))  #1352 (line in Coconut source)
        answered = await takeMVar(first)  #1353 (line in Coconut source)
        return IO.__pure__((answered, second.x, third.x))  #1354 (line in Coconut source)


    assert answering(respond, client) == Right((  #1356 (line in Coconut source)
        Right(b"hello"), C.RequestIsUnprocessed(Just(3)), C.RequestIsUnprocessed(nothing)))  #1357 (line in Coconut source)



def test_lost_connections():  #1361 (line in Coconut source)
    def reset(sock) -> None:  #1362 (line in Coconut source)
        import struct  #1363 (line in Coconut source)
        until_request(sock, 1)  #1364 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_LINGER, struct.pack("ii", 1, 0))  #1365 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #1362 (line in Coconut source)


    def leave(sock) -> None:  #1367 (line in Coconut source)
        until_request(sock, 1)  #1368 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(leave)  #1367 (line in Coconut source)


    def complain(sock) -> None:  #1370 (line in Coconut source)
        until_request(sock, 1)  #1371 (line in Coconut source)
        sock.sendall(frame(GoAwayFrame(0, EnhanceYourCalm, b"too much")))  #1372 (line in Coconut source)
        time.sleep(0.2)  #1373 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(complain)  #1370 (line in Coconut source)


    @_coconut_tco  #1375 (line in Coconut source)
    def client(send, aux) -> IO:  #1375 (line in Coconut source)
        return _coconut_tail_call_of(status)(send)  #1375 (line in Coconut source)
    # (which it is depends on whether everything was read before)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #1375 (line in Coconut source)


    assert answering(leave, client).x in (C.ConnectionIsClosed(), C.ConnectionIsReset())  #1377 (line in Coconut source)
    assert answering(complain, client).x == C.ConnectionErrorIsReceived(  #1378 (line in Coconut source)
        EnhanceYourCalm, 0, b"too much")  #1379 (line in Coconut source)
    assert answering(reset, client).x == C.ConnectionIsReset()  #1381 (line in Coconut source)



def test_incomplete_requests():  #1384 (line in Coconut source)
    with serving() as (port, _):  #1385 (line in Coconut source)
        def asked(**config: T.Any) -> T.Any:  #1386 (line in Coconut source)
            return unIO(try_(IO(lambda: asking(  #1386 (line in Coconut source)
                port, lambda send, aux: status(send), C.defaultClientConfig._replace(**config)  #1387 (line in Coconut source)
                )))).x  #1388 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"T": lambda: T})  #1386 (line in Coconut source)


        assert asked(scheme=b"") == C.StreamErrorIsReceived(ProtocolError, 1)  #1390 (line in Coconut source)
        assert asked(authority="") == C.StreamErrorIsReceived(ProtocolError, 1)  #1391 (line in Coconut source)
        assert asked(authority="::1") == 200  #1392 (line in Coconut source)


# Time:



def test_slow_connections():  #1398 (line in Coconut source)
    with serving(timeout=400000) as (port, ends):  #1399 (line in Coconut source)
        # half a preface
        with _socket.create_connection(("127.0.0.1", port), 5) as sock:  #1401 (line in Coconut source)
            sock.sendall(connectionPreface[:8])  #1402 (line in Coconut source)
            assert sock.recv(100) == b""  #1403 (line in Coconut source)
        assert ends[0].x == C.ConnectionIsTimeout()  #1404 (line in Coconut source)
        # nothing to do
        frames1 = exchanged(port)  #1406 (line in Coconut source)
        assert goodbye(frames1) == (NoError, b"no error")  #1407 (line in Coconut source)
        assert eventually(lambda: len(ends) == 2) and ends[1] == Right(())  #1408 (line in Coconut source)
        # a body that doesn't come
        frames2 = exchanged(port, post(1, b"/count"), data(1, b"abc"))  #1410 (line in Coconut source)
        assert goodbye(frames2) == (NoError, b"timeout")  #1411 (line in Coconut source)
        # a window that stays shut
        frames3 = exchanged(port, headers(1, *fields(b"/endless")))  #1413 (line in Coconut source)
        assert goodbye(frames3) == (NoError, b"timeout")  #1414 (line in Coconut source)



def test_slow_applications():  #1417 (line in Coconut source)
    """A handler takes as long as it likes, if the other side is still there."""  #1418 (line in Coconut source)
    with serving(timeout=300000) as (port, _):  #1419 (line in Coconut source)
        assert (  #1420 (line in Coconut source)
            asking(port, lambda send, aux: send(get(b"/slow/1000"), response_body))  #1421 (line in Coconut source)
            == b"slow")  #1422 (line in Coconut source)
        # but this client doesn't answer
        frames = exchanged(port, headers(1, *fields(b"/slow/1500")))  #1425 (line in Coconut source)
        assert FramePing in [kind for kind, _, _ in frames]  #1426 (line in Coconut source)
        assert goodbye(frames) == (NoError, b"timeout")  #1427 (line in Coconut source)



def test_writes_nobody_reads():  #1430 (line in Coconut source)
    with serving(timeout=400000) as (port, ends):  #1431 (line in Coconut source)
        with connected(  #1432 (line in Coconut source)
            port,  #1433 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 2**31 - 1),])),  #1434 (line in Coconut source)
            frame(WindowUpdateFrame(2**31 - 65536)),  #1435 (line in Coconut source)
            headers(1, *fields(b"/endless"))):  #1436 (line in Coconut source)
            assert eventually(lambda: ends)[0].x == C.ConnectionIsTimeout()  #1438 (line in Coconut source)


# Programs that deal with the connection themselves:



def test_server_programs():  #1444 (line in Coconut source)
    """A server that answers two requests in the other order, and then is done."""  #1445 (line in Coconut source)

    @_coconut_tco  #1447 (line in Coconut source)
    def action(io) -> IO:  #1447 (line in Coconut source)
        @do  #1448 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1449 (line in Coconut source)
        async def main() -> IO:  #1449 (line in Coconut source)
            first, req = await io.sioReadRequest  #1450 (line in Coconut source)
            second, _ = await io.sioReadRequest  #1451 (line in Coconut source)
            await io.sioWriteResponse(second, text(b"second"))  #1452 (line in Coconut source)
            body = await request_body(req)  #1453 (line in Coconut source)
            return io.sioWriteResponse(first, text(b"first " + body))  #1454 (line in Coconut source)


        return _coconut_tail_call_of(IO.__pure__)(main())  #1456 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"IO": lambda: IO})  #1447 (line in Coconut source)


    @_coconut_tco  #1458 (line in Coconut source)
    def run(config) -> IO:  #1458 (line in Coconut source)
        return _coconut_tail_call_of(HI.runIO)(H.defaultServerConfig, config, action)  #1458 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1458 (line in Coconut source)


    with serving(run=run) as (port, ends):  #1459 (line in Coconut source)
        assert exchange(  #1460 (line in Coconut source)
            port, post(1, b"/"), headers(3), data(1, b"body", True)  #1461 (line in Coconut source)
            ) == [  #1462 (line in Coconut source)
            "HEADERS 3",  #1463 (line in Coconut source)
            "DATA 3 6 END_STREAM",  #1464 (line in Coconut source)
            "HEADERS 1",  #1465 (line in Coconut source)
            "DATA 1 10 END_STREAM",  #1466 (line in Coconut source)
            "GOAWAY 3 NoError"]  #1467 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1469 (line in Coconut source)



def test_server_programs_end():  #1472 (line in Coconut source)
    ended = unIO(newEmptyMVar)  #1473 (line in Coconut source)
    @_coconut_tco  #1474 (line in Coconut source)
    def reading(io) -> IO:  #1474 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)((bind)(try_(io.sioReadRequest), _coconut_partial(putMVar, ended)))  #1474 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reading, None, lambda: {"IO": lambda: IO})  #1474 (line in Coconut source)


    @_coconut_tco  #1475 (line in Coconut source)
    def failing(io) -> IO:  #1475 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(throwIO(ValueError("as it is")))  #1475 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"IO": lambda: IO})  #1475 (line in Coconut source)


    @_coconut_tco  #1476 (line in Coconut source)
    def refusing(io) -> IO:  #1476 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)((seqM)(io.sioDone, threadDelay(300000)))  #1476 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(refusing, None, lambda: {"IO": lambda: IO})  #1476 (line in Coconut source)


    @_coconut_tco  #1477 (line in Coconut source)
    def run(action, config) -> IO:  #1477 (line in Coconut source)
        return _coconut_tail_call_of(HI.runIO)(H.defaultServerConfig, config, action)  #1477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1477 (line in Coconut source)


    with serving(run=_coconut_partial(run, reading)) as (port, _):  #1478 (line in Coconut source)
        connected(port).close()  #1479 (line in Coconut source)
        assert unIO(takeMVar(ended)).x == C.ConnectionIsClosed()  #1480 (line in Coconut source)
    with serving(run=_coconut_partial(run, failing)) as (failing_port, ends):  #1481 (line in Coconut source)
        assert goodbye(exchanged(failing_port)) == (InternalError, b"application failed")  #1482 (line in Coconut source)
        assert (_coconut.isinstance)(eventually(lambda: ends)[0].x, ValueError)  #1483 (line in Coconut source)
    with serving(run=_coconut_partial(run, refusing)) as (refusing_port, _):  #1484 (line in Coconut source)
        with connected(refusing_port) as sock:  #1485 (line in Coconut source)
            time.sleep(0.1)  #1486 (line in Coconut source)
            sock.sendall(headers(1))  #1487 (line in Coconut source)
            assert described_all(frames_until(sock, const(False))) == [  #1488 (line in Coconut source)
                "RST_STREAM 1 RefusedStream", "GOAWAY 1 NoError"]  #1489 (line in Coconut source)



def test_client_programs():  #1493 (line in Coconut source)
    @_coconut_tco  #1494 (line in Coconut source)
    def action(io) -> IO:  #1494 (line in Coconut source)
        @do  #1495 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1496 (line in Coconut source)
        async def main() -> IO:  #1496 (line in Coconut source)
            await io.cioWriteBytes(b"\0\0\3\xfa\0\0\0\0\0abc")  #1497 (line in Coconut source)
            one, first = await io.cioWriteRequest(get(b"/slow/100"))  #1498 (line in Coconut source)
            three, second = await io.cioWriteRequest(  #1499 (line in Coconut source)
                C.requestBuilder(b"POST", b"/echo", [], byteString(b"z" * 300000)))  #1500 (line in Coconut source)
            b = await io.cioReadResponse(second).__bind__(response_body)  #1502 (line in Coconut source)
            a = await io.cioReadResponse(first).__bind__(response_body)  #1503 (line in Coconut source)
            return IO.__pure__((one, three, a, len(b)))  #1504 (line in Coconut source)


        return _coconut_tail_call_of(IO.__pure__)(main())  #1506 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"IO": lambda: IO})  #1494 (line in Coconut source)


    with serving() as (port, _):  #1508 (line in Coconut source)
        assert unIO(runTCPClient("127.0.0.1", str(port), lambda s: C.allocSimpleConfig(s, 1).__bind__(  #1509 (line in Coconut source)
            lambda config: CI.runIO(C.defaultClientConfig, config, action)  #1510 (line in Coconut source)
            ))) == (1, 3, b"slow", 300000)  #1511 (line in Coconut source)
