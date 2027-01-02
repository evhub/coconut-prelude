#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc08e675e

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
from prelude.tests.http2_helpers import exactly  #71 (line in Coconut source)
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


@_coconut_tco  #105 (line in Coconut source)
def configured(**settings: T.Any) -> H.ServerConfig:  #105 (line in Coconut source)
    return _coconut_tail_call_of(H.defaultServerConfig._replace)(  #105 (line in Coconut source)
        settings=H.defaultSettings._replace(**settings))  #106 (line in Coconut source)


# Requests and responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configured)  #105 (line in Coconut source)


def test_curl(tmp_path):  #113 (line in Coconut source)
    if not shutil.which("curl") or b"HTTP2" not in subprocess.run(  #114 (line in Coconut source)
        ["curl", "--version"], capture_output=True  #115 (line in Coconut source)
        ).stdout:  #116 (line in Coconut source)
        pytest.skip("there's no curl that speaks HTTP/2")  #117 (line in Coconut source)
    with serving() as (port, _):  #118 (line in Coconut source)
        def curl(*args: str) -> bytes:  #119 (line in Coconut source)
            return subprocess.run([  #119 (line in Coconut source)
                    "curl",  #121 (line in Coconut source)
                    "-sS",  #122 (line in Coconut source)
                    "--noproxy",  #123 (line in Coconut source)
                    "*",  #124 (line in Coconut source)
                    "--http2-prior-knowledge",  #125 (line in Coconut source)
                    "-m",  #126 (line in Coconut source)
                    "20",  #127 (line in Coconut source)
                    *args],  #128 (line in Coconut source)
                capture_output=True  #130 (line in Coconut source)
                ).stdout  #131 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(curl, None, lambda: {"str": lambda: str, "bytes": lambda: bytes})  #119 (line in Coconut source)


        url = f"http://127.0.0.1:{port}"  #133 (line in Coconut source)
        upload = tmp_path / "upload"  #134 (line in Coconut source)
        upload.write_bytes(b"abc" * 50000)  #135 (line in Coconut source)
        assert curl(f"{url}/") == b"Hello!"  #136 (line in Coconut source)
        assert curl(f"{url}/echo", "--data-binary", f"@{upload}") == b"abc" * 50000  #137 (line in Coconut source)
        assert curl(f"{url}/stream") == b"first second"  #138 (line in Coconut source)
        assert curl(f"{url}/exact/300000") == b"a" * 300000  #139 (line in Coconut source)
        assert curl(f"{url}/count", "-d", "abcd") == b"4"  #140 (line in Coconut source)



def test_requests():  #143 (line in Coconut source)
    @do  #144 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #145 (line in Coconut source)
    async def client(send, aux) -> IO:  #145 (line in Coconut source)
        plain = await send(get(b"/"), status_and_body)  #146 (line in Coconut source)
        missing = await send(get(b"/missing"), status_and_body)  #147 (line in Coconut source)
        body = byteString(b"ab" * 200000)  #148 (line in Coconut source)
        echoed = await send(  #149 (line in Coconut source)
            C.requestBuilder(b"POST", b"/echo", [], body), status_and_body)  #150 (line in Coconut source)
        streamed = await send(C.requestStreaming(  #152 (line in Coconut source)
            b"POST", b"/echo", [], lambda write, flush:  #153 (line in Coconut source)
                ((seqM)((seqM)(write(byteString(b"one ")), flush), write(byteString(b"two")))))  #154 (line in Coconut source)
            , status_and_body)  #156 (line in Coconut source)
        room = await aux.auxPossibleClientStreams  #157 (line in Coconut source)
        return IO.__pure__((plain, missing, echoed, streamed, room))  #158 (line in Coconut source)


    with serving() as (port, ends):  #160 (line in Coconut source)
        assert asking(port, client) == (  #161 (line in Coconut source)
            (200, b"Hello!"),  #162 (line in Coconut source)
            (404, b""),  #163 (line in Coconut source)
            (200, b"ab" * 200000),  #164 (line in Coconut source)
            (200, b"one two"),  #165 (line in Coconut source)
            64)  #166 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #168 (line in Coconut source)



def test_many_at_once():  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def client(send, aux) -> IO:  #172 (line in Coconut source)
        return _coconut_tail_call_of(mapConcurrently)(  #172 (line in Coconut source)
            lambda n: send(  #173 (line in Coconut source)
                C.requestBuilder(b"POST", b"/echo", [], byteString(b"%d " % n * 9000)),  #174 (line in Coconut source)
                response_body),  #175 (line in Coconut source)
            range(100))  #177 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #172 (line in Coconut source)


    with serving() as (port, _):  #180 (line in Coconut source)
        assert list(asking(port, client)) == [b"%d " % n * 9000 for n in range(100)]  #181 (line in Coconut source)



def test_files(tmp_path):  #184 (line in Coconut source)
    path = tmp_path / "upload"  #185 (line in Coconut source)
    path.write_bytes(bytes(range(256)) * 1000)  #186 (line in Coconut source)

    @_coconut_tco  #188 (line in Coconut source)
    def client(send, aux) -> IO:  #188 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #188 (line in Coconut source)
            lambda spec: send(C.requestFile(b"POST", b"/echo", [], spec), response_body),  #189 (line in Coconut source)
            [C.FileSpec(str(path), 0, 256000), C.FileSpec(str(path), 100, 70000)])  #190 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #188 (line in Coconut source)


    with serving() as (port, _):  #193 (line in Coconut source)
        whole, part = asking(port, client)  #194 (line in Coconut source)
        assert whole == path.read_bytes()  #195 (line in Coconut source)
        assert part == path.read_bytes()[100:70100]  #196 (line in Coconut source)



def test_missing_file(tmp_path):  #199 (line in Coconut source)
    """What goes wrong before a request is sent doesn't keep others from it."""  #200 (line in Coconut source)

    @do  #202 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #203 (line in Coconut source)
    async def client(send, aux) -> IO:  #203 (line in Coconut source)
        missing = C.FileSpec(str(tmp_path / "missing"), 0, 10)  #204 (line in Coconut source)
        failed = await try_(  #205 (line in Coconut source)
            send(C.requestFile(b"POST", b"/echo", [], missing), response_body))  #206 (line in Coconut source)
        rest = await traverse(lambda _: send(get(b"/"), response_body), range(3))  #208 (line in Coconut source)
        return IO.__pure__((failed, list(rest)))  #209 (line in Coconut source)


    with serving() as (port, _):  #211 (line in Coconut source)
        failed, rest = asking(port, client)  #212 (line in Coconut source)
        assert (_coconut.isinstance)(failed.x, FileNotFoundError)  #213 (line in Coconut source)
        assert rest == [b"Hello!",] * 3  #214 (line in Coconut source)



def test_trailers():  #217 (line in Coconut source)
    @do  #218 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #219 (line in Coconut source)
    async def both(res) -> IO:  #219 (line in Coconut source)
        body = await response_body(res)  #220 (line in Coconut source)
        trailers = await C.getResponseTrailers(res)  #221 (line in Coconut source)
        return IO.__pure__((  #222 (line in Coconut source)
            len(body),  #223 (line in Coconut source)
            trailers.__bind__(lambda table: getFieldValue(toToken(b"x-end"), table[1]))))  #224 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def client(send, aux) -> IO:  #227 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #227 (line in Coconut source)
            lambda path: send(get(path), both),  #228 (line in Coconut source)
            [b"/trailers/10", b"/trailers/100000", b"/exact/10"])  #229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #227 (line in Coconut source)


    with serving() as (port, _):  #232 (line in Coconut source)
        assert list(asking(port, client)) == [  #233 (line in Coconut source)
            (10, Just(b"yes")), (100000, Just(b"yes")), (10, nothing)]  #234 (line in Coconut source)



def test_request_trailers():  #238 (line in Coconut source)
    got = unIO(newEmptyMVar)  #239 (line in Coconut source)

    @do  #241 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #242 (line in Coconut source)
    async def handler(req, aux, respond) -> IO:  #242 (line in Coconut source)
        await request_body(req)  #243 (line in Coconut source)
        trailers = await H.getRequestTrailers(req)  #244 (line in Coconut source)
        await putMVar(  #245 (line in Coconut source)
            got, trailers.__bind__(lambda t: getFieldValue(toToken(b"x-sum"), t[1])))  #246 (line in Coconut source)
        return respond(text(b""), [])  #248 (line in Coconut source)


    @_coconut_tco  #250 (line in Coconut source)
    def maker(size: int, piece: T.Any) -> IO:  #250 (line in Coconut source)
        if (isinstance)(piece, Nothing):  #252 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(C.Trailers([(mk(b"x-sum"), str(size).encode()),]))  #251 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(C.NextTrailersMaker(_coconut_partial(maker, size + len(piece.x))))  #253 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maker, None, lambda: {"int": lambda: int, "T": lambda: T, "IO": lambda: IO})  #250 (line in Coconut source)


    req = C.setRequestTrailersMaker(  #256 (line in Coconut source)
        C.requestBuilder(b"POST", b"/", [], byteString(b"x" * 1234)), _coconut_partial(maker, 0))  #257 (line in Coconut source)
    with serving(handler) as (port, _):  #259 (line in Coconut source)
        asking(port, lambda send, aux: send(req, response_body))  #260 (line in Coconut source)
        assert unIO(takeMVar(got)) == Just(b"1234")  #261 (line in Coconut source)



def test_no_content():  #264 (line in Coconut source)
    """Responses that say how long the content would be that they don't have."""  #265 (line in Coconut source)

    @_coconut_tco  #267 (line in Coconut source)
    def empty(send, path, method=b"GET") -> IO:  #267 (line in Coconut source)
        return _coconut_tail_call_of(send)(  #267 (line in Coconut source)
            get(path, method), lambda res: response_body(res))  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty, None, lambda: {"IO": lambda: IO})  #267 (line in Coconut source)


    @do  #271 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #272 (line in Coconut source)
    async def client(send, aux) -> IO:  #272 (line in Coconut source)
        bodies = [  #273 (line in Coconut source)
            await empty(send, b"/none"),  #274 (line in Coconut source)
            await empty(send, b"/", b"HEAD"),  #275 (line in Coconut source)
            await empty(send, b"/not-modified")]  #276 (line in Coconut source)
        failed = await try_(empty(send, b"/no-content"))  #278 (line in Coconut source)
        again = await empty(send, b"/")  #279 (line in Coconut source)
        return IO.__pure__((bodies, failed, again))  #280 (line in Coconut source)


    with serving() as (port, _):  #282 (line in Coconut source)
        bodies, failed, again = asking(port, client)  #283 (line in Coconut source)
        assert bodies == [b"", b"", b""]  #284 (line in Coconut source)
        assert failed.x == C.StreamErrorIsSent(  #285 (line in Coconut source)
            ProtocolError, 7, b"actual body length is not the same as content-length"  #286 (line in Coconut source)
            ) or failed == Right(b"hello")  #287 (line in Coconut source)
        assert again == b"Hello!", TYPE_CHECKING or _coconut_assert_msg('again == b"Hello!"', 'again', again)  #288 (line in Coconut source)



def test_early_hints():  #291 (line in Coconut source)
    hints = unIO(newIORef([]))  #292 (line in Coconut source)

    @_coconut_tco  #294 (line in Coconut source)
    def note(sid, table) -> IO:  #294 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(  #294 (line in Coconut source)
            hints, lambda before: [*before, getFieldValue(toToken(b"link"), table[1])])  #295 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"IO": lambda: IO})  #294 (line in Coconut source)


    with serving() as (port, _):  #298 (line in Coconut source)
        assert asking(  #299 (line in Coconut source)
            port,  #300 (line in Coconut source)
            lambda send, aux: send(get(b"/hints"), status_and_body),  #301 (line in Coconut source)
            change=_coconut.operator.methodcaller("_replace", confOnInformational=note)  #302 (line in Coconut source)
            ) == (200, b"styled")  #303 (line in Coconut source)
        assert unIO(readIORef(hints)) == [Just(b"</style.css>; rel=preload"),]  #304 (line in Coconut source)



def test_large_header():  #307 (line in Coconut source)
    """Headers and trailers that take several frames."""  #308 (line in Coconut source)
    value = bytes(range(33, 127)) * 400  #309 (line in Coconut source)

    @_coconut_tco  #311 (line in Coconut source)
    def maker(piece: T.Any) -> IO:  #311 (line in Coconut source)
        if (isinstance)(piece, Nothing):  #313 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(H.Trailers([(mk(b"x-big-trailer"), value),]))  #312 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(H.NextTrailersMaker(maker))  #314 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maker, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #311 (line in Coconut source)


    @_coconut_tco  #317 (line in Coconut source)
    def handler(req, aux, respond) -> IO:  #317 (line in Coconut source)
        return _coconut_tail_call_of(respond)(  #317 (line in Coconut source)
            H.setResponseTrailersMaker(  #318 (line in Coconut source)
                H.responseBuilder(ok200, [(mk(b"x-big"), value),], byteString(b"x")), maker), [])  #319 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"IO": lambda: IO})  #317 (line in Coconut source)


    @do  #324 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #325 (line in Coconut source)
    async def both(res) -> IO:  #325 (line in Coconut source)
        await response_body(res)  #326 (line in Coconut source)
        trailers = await C.getResponseTrailers(res)  #327 (line in Coconut source)
        return IO.__pure__((  #328 (line in Coconut source)
            getFieldValue(toToken(b"x-big"), C.responseHeaders(res)[1]),  #329 (line in Coconut source)
            trailers.__bind__(lambda t: getFieldValue(toToken(b"x-big-trailer"), t[1]))))  #330 (line in Coconut source)


    with serving(handler) as (port, _):  #333 (line in Coconut source)
        assert list(asking(  #334 (line in Coconut source)
            port, lambda send, aux: traverse(lambda _: send(get(b"/"), both), range(2))  #335 (line in Coconut source)
            )) == [(Just(value), Just(value)),] * 2  #336 (line in Coconut source)



@pytest.mark.parametrize("limit, size, expected", [  #339 (line in Coconut source)
    (Just(65536), 65000, (200, 200)),  #340 (line in Coconut source)
    (Just(65536), 70000, b"Header is too big"),  #341 (line in Coconut source)
    (Just(110000), 100000, (200, 200)),  #342 (line in Coconut source)
    (Just(110000), 120000, b"Header is too big"),  #343 (line in Coconut source)
    (nothing, 65000, (200, 200)),  #344 (line in Coconut source)
    (Just(20000), 40000, (ProtocolError, 200))])  #345 (line in Coconut source)
def test_header_limits(limit, size, expected):  #347 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    def status(send, *given) -> IO:  #348 (line in Coconut source)
        return _coconut_tail_call_of(send)(  #348 (line in Coconut source)
            get(b"/", b"GET", *given), lambda res: IO.__pure__(status_of(res)))  #349 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(status, None, lambda: {"IO": lambda: IO})  #348 (line in Coconut source)


    @do  #352 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #353 (line in Coconut source)
    async def client(send, aux) -> IO:  #353 (line in Coconut source)
        first = await try_(  #354 (line in Coconut source)
            status(send, (mk(b"x-large"), b"a" * size)), C.StreamErrorIsReceived)  #355 (line in Coconut source)
        second = await status(send)  #357 (line in Coconut source)
        return IO.__pure__(  #358 (line in Coconut source)
            (first.x if (isinstance)(first, Right) else first.x.code, second))  #359 (line in Coconut source)


    with serving(sconfig=configured(maxHeaderListSize=limit)) as (port, _):  #362 (line in Coconut source)
        result = unIO(try_(IO(lambda: asking(port, client)), C.HTTP2Error))  #363 (line in Coconut source)
        if (_coconut.isinstance)(expected, bytes):  #364 (line in Coconut source)
            assert (isinstance)(result.x, C.ConnectionErrorIsReceived)  #365 (line in Coconut source)
            assert (result.x.code, result.x.reason) == (EnhanceYourCalm, expected)  #366 (line in Coconut source)
        else:  #367 (line in Coconut source)
            assert result == Right(expected)  #368 (line in Coconut source)



def test_pushes():  #371 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def read(res) -> IO:  #372 (line in Coconut source)
        return _coconut_tail_call_of(response_body(res).__fmap__)(lambda body: (  #372 (line in Coconut source)
            body, getFieldValue(toToken(b"x-push"), C.responseHeaders(res)[1])))  #373 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"IO": lambda: IO})  #372 (line in Coconut source)


    path = b"p" * 45000  #376 (line in Coconut source)

    @_coconut_tco  #378 (line in Coconut source)
    def client(send, aux) -> IO:  #378 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #378 (line in Coconut source)
            lambda path: send(get(path), read),  #379 (line in Coconut source)
            [b"/push/pushed", b"/pushed", b"/push/" + path, b"/" + path, b"/"])  #380 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #378 (line in Coconut source)


    with serving() as (port, _):  #383 (line in Coconut source)
        assert list(asking(port, client)) == [  #384 (line in Coconut source)
            (b"pushing", nothing),  #385 (line in Coconut source)
            (b"pushed", Just(b"yes")),  #386 (line in Coconut source)
            (b"pushing", nothing),  #387 (line in Coconut source)
            (b"pushed", Just(b"yes")),  #388 (line in Coconut source)
            (b"Hello!", nothing)]  #389 (line in Coconut source)



def test_push_frames():  #393 (line in Coconut source)
    """A promise comes before the response that it's for, in frames that aren't too large."""  #394 (line in Coconut source)
    with serving() as (port, _):  #395 (line in Coconut source)
        frames = exchanged(port, headers(1, *fields(b"/push-long/45000")), n=4)  #396 (line in Coconut source)
        kinds = [  #397 (line in Coconut source)
            (kind, header.streamId) for kind, header, _ in frames if header.streamId]  #398 (line in Coconut source)
        assert kinds[:3] == [  #400 (line in Coconut source)
            (FramePushPromise, 1), (FrameContinuation, 1), (FrameContinuation, 1)]  #401 (line in Coconut source)
        assert sorted(kinds[3:]) == [  #403 (line in Coconut source)
            (FrameData, 1), (FrameData, 2), (FrameHeaders, 1), (FrameHeaders, 2)]  #404 (line in Coconut source)
        assert all([header.payloadLength <= 16384 for _, header, _ in frames])  #406 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[T.Any]  #407 (line in Coconut source)
        first, *rest = T.cast(_coconut.Annotated['_coconut.typing.Sequence[T.Any]', _coconut_type_expr_0], [payload for _, _, payload in frames if (isinstance)(payload, (  #407 (line in Coconut source)
            PushPromiseFrame, ContinuationFrame))])  #408 (line in Coconut source)
        assert first.promised == 2, TYPE_CHECKING or _coconut_assert_msg('first.promised == 2', 'first.promised', first.promised)  #410 (line in Coconut source)
        decoded = unIO(newDynamicTableForDecoding(4096).__bind__(  #411 (line in Coconut source)
            lambda table: decodeHeader(  #412 (line in Coconut source)
                table, b"".join((payload.fragment for payload in (first, *rest))))))  #413 (line in Coconut source)
        assert dict(decoded)[mk(b":path")] == b"/" + b"y" * 45000  #416 (line in Coconut source)



@pytest.mark.parametrize("settings", [  #419 (line in Coconut source)
    [(SettingsMaxConcurrentStreams, 0),], [(SettingsEnablePush, 0),]])  #420 (line in Coconut source)
def test_no_room_for_pushes(settings):  #422 (line in Coconut source)
    with serving() as (port, _):  #423 (line in Coconut source)
        assert exchange(port, frame(SettingsFrame(settings)), headers(1, *fields(b"/push/x")), n=2) == [  #424 (line in Coconut source)
            "HEADERS 1", "DATA 1 7 END_STREAM"]  #425 (line in Coconut source)



def test_connect():  #429 (line in Coconut source)
    """A request without a path has nothing that could be pushed."""  #430 (line in Coconut source)

    @_coconut_tco  #432 (line in Coconut source)
    def handler(req, aux, respond) -> IO:  #432 (line in Coconut source)
        return _coconut_tail_call_of(respond)(  #432 (line in Coconut source)
            text(b"ok"), [H.pushPromise(b"/x", text(b""), 16),])  #433 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"IO": lambda: IO})  #432 (line in Coconut source)


    with serving(handler) as (port, _):  #436 (line in Coconut source)
        assert exchange(  #437 (line in Coconut source)
            port,  #438 (line in Coconut source)
            headers(1, (b":method", b"CONNECT"), (b":authority", b"127.0.0.1:443")),  #439 (line in Coconut source)
            n=2  #440 (line in Coconut source)
            ) == ["HEADERS 1", "DATA 1 2 END_STREAM"]  #441 (line in Coconut source)


# What's wrong with one stream only:



BAD_REQUESTS = [  #447 (line in Coconut source)
    fields()[:1],  #448 (line in Coconut source)
    fields()[1:],  #449 (line in Coconut source)
    (*fields(), (b"connection", b"close")),  #450 (line in Coconut source)
    (*fields(), (b"transfer-encoding", b"chunked")),  #451 (line in Coconut source)
    (*fields(), (b"keep-alive", b"5")),  #452 (line in Coconut source)
    (*fields(), (b"te", b"gzip")),  #453 (line in Coconut source)
    (*fields(), (b"host", b"elsewhere")),  #454 (line in Coconut source)
    (*fields(), (b"content-length", b"5")),  #455 (line in Coconut source)
    (*fields(), (b"content-length", b"0"), (b"content-length", b"1")),  #456 (line in Coconut source)
    (*fields(), (b"content-length", b"+0")),  #457 (line in Coconut source)
    (*fields(), (b"x-nul", b"a\0b")),  #458 (line in Coconut source)
    (*fields(), (b":status", b"200")),  #459 (line in Coconut source)
    (*fields(), (b"Upper", b"x")),  #460 (line in Coconut source)
    (*fields(b"")[:2], (b":path", b""), fields()[3]),  #461 (line in Coconut source)
    fields(b"/a b"),  #462 (line in Coconut source)
    ((b":method", b"CONNECT"),),  #463 (line in Coconut source)
    ((b":method", b"CONNECT"), (b":authority", b"a:443"), (b"host", b"b:443"))]  #464 (line in Coconut source)


@pytest.mark.parametrize("bad", BAD_REQUESTS, ids=range(len(BAD_REQUESTS)))  #468 (line in Coconut source)
def test_bad_requests(bad):  #469 (line in Coconut source)
    # (by hand, since our encoder makes names lowercase)
    given = b"".join(  #471 (line in Coconut source)
        (b"\0" + bytes([len(name),]) + name + bytes([len(value),]) + value  #472 (line in Coconut source)
        for name, value in bad))  #473 (line in Coconut source)
    request = frame(HeadersFrame(nothing, given), 1, END_STREAM | END_HEADERS)  #475 (line in Coconut source)
    with serving() as (port, _):  #476 (line in Coconut source)
        with connected(port, request, headers(3)) as sock:  #477 (line in Coconut source)
            assert set(described_all(  #478 (line in Coconut source)
                frames_until(sock, lambda f: described(f) == "DATA 3 6 END_STREAM")  #479 (line in Coconut source)
                )) == {"RST_STREAM 1 ProtocolError", "HEADERS 3", "DATA 3 6 END_STREAM"}  #480 (line in Coconut source)



def test_good_requests():  #483 (line in Coconut source)
    with serving() as (port, _):  #484 (line in Coconut source)
        assert exchange(port, headers(  #485 (line in Coconut source)
            1,  #486 (line in Coconut source)
            *fields(),  #487 (line in Coconut source)
            (b"te", b"trailers"),  #488 (line in Coconut source)
            (b"content-length", b"0"),  #489 (line in Coconut source)
            (b"content-length", b"0"),  #490 (line in Coconut source)
            (b"host", b"127.0.0.1")),  #491 (line in Coconut source)
            n=2) == ["HEADERS 1", "DATA 1 6 END_STREAM"]  #492 (line in Coconut source)



def test_bad_trailers():  #495 (line in Coconut source)
    trailers = frame(  #496 (line in Coconut source)
        HeadersFrame(nothing, block((b":path", b"/"))), 1, END_STREAM | END_HEADERS)  #497 (line in Coconut source)
    with serving() as (port, _):  #499 (line in Coconut source)
        assert "RST_STREAM 1 ProtocolError" in exchange(  #500 (line in Coconut source)
            port, post(1, b"/count"), trailers, n=1)  #501 (line in Coconut source)



def test_decompressed_size():  #505 (line in Coconut source)
    """Headers that only get large when they're decoded."""  #506 (line in Coconut source)
    fragment = (  #507 (line in Coconut source)
        block(*fields())  #508 (line in Coconut source)
        + b"\x40\x01x\x7f\xa1\x1e" + b"y" * 4000  #509 (line in Coconut source)
        + b"\xbe" * 1000)  #510 (line in Coconut source)
    with serving() as (port, _):  #512 (line in Coconut source)
        assert exchange(  #513 (line in Coconut source)
            port,  #514 (line in Coconut source)
            frame(HeadersFrame(nothing, fragment), 1, END_STREAM | END_HEADERS),  #515 (line in Coconut source)
            headers(3),  #516 (line in Coconut source)
            n=3  #517 (line in Coconut source)
            ) == ["RST_STREAM 1 ProtocolError", "HEADERS 3", "DATA 3 6 END_STREAM"]  #518 (line in Coconut source)



def recorded(port: int, *frames: bytes) -> T.Any:  #521 (line in Coconut source)
    """What a handler gets of the body of a request to /record."""  #522 (line in Coconut source)
    unIO(writeIORef(RECORDS, nothing))  #523 (line in Coconut source)
    with connected(port, *frames):  #524 (line in Coconut source)
        eventually(lambda: (isinstance)(unIO(readIORef(RECORDS)), Just))  #525 (line in Coconut source)
        return fromMaybeNone(unIO(readIORef(RECORDS)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recorded)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def record(length: bytes) -> bytes:  #529 (line in Coconut source)
    return _coconut_tail_call_of(post)(1, b"/record", (b"content-length", length))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #529 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def trailer(sid: int=1) -> bytes:  #532 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #532 (line in Coconut source)
        HeadersFrame(nothing, block((b"x-end", b"yes"))), sid, END_STREAM | END_HEADERS)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailer)  #532 (line in Coconut source)


def test_content_length():  #537 (line in Coconut source)
    ten = b"0123456789"  #538 (line in Coconut source)
    with serving() as (port, _):  #539 (line in Coconut source)
        assert recorded(port, record(b"10"), data(1, ten, True)) == Right(10)  #540 (line in Coconut source)
        assert recorded(port, record(b"10"), data(1, ten), trailer()) == Right(10)  #541 (line in Coconut source)
        assert [  #542 (line in Coconut source)
            recorded(port, record(length), *frames).x.reason  #543 (line in Coconut source)
            for length, *frames in [  #544 (line in Coconut source)
                (b"100", data(1, ten, True)),  #545 (line in Coconut source)
                (b"5", data(1, ten), data(1, ten, True)),  #546 (line in Coconut source)
                (b"100", data(1, ten), trailer())]  #547 (line in Coconut source)
            ] == [b"actual body length is not the same as content-length",] * 3  #549 (line in Coconut source)



def padded(sid: int, body: bytes, padding: int, flags: int=0) -> bytes:  #552 (line in Coconut source)
    return ((len(body) + padding + 1).to_bytes(3, "big")  #553 (line in Coconut source)
        + bytes([0, flags | 8])  #554 (line in Coconut source)
        + sid.to_bytes(4, "big")  #555 (line in Coconut source)
        + bytes([padding,])  #556 (line in Coconut source)
        + body  #557 (line in Coconut source)
        + bytes(padding))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padded)  #552 (line in Coconut source)


def test_padding():  #562 (line in Coconut source)
    with serving() as (port, _):  #563 (line in Coconut source)
        assert exchange(port, post(1, b"/count", (b"content-length", b"4")), padded(  #564 (line in Coconut source)
            1, b"abcd", 100, END_STREAM)  #565 (line in Coconut source)
            , n=2) == ["HEADERS 1", "DATA 1 1 END_STREAM"]  #566 (line in Coconut source)



def test_windows_with_padding():  #569 (line in Coconut source)
    # padding is given back to both windows: here it's most of what comes
    with serving(sconfig=configured(initialWindowSize=1000)._replace(  #571 (line in Coconut source)
        connectionWindowSize=65535  #572 (line in Coconut source)
        )) as (port, _):  #573 (line in Coconut source)
        with connected(port, SETTINGS_ACK, post(1, b"/count")) as sock:  #574 (line in Coconut source)
            consume([_send_padded(sock, n) for n in range(400)])  #575 (line in Coconut source)
            sock.sendall(data(1, b"", True))  #576 (line in Coconut source)
            assert described_all(  #577 (line in Coconut source)
                frames_until(sock, lambda f: (((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := described(f)) else "" if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_0__ := described(f)) is None else __coconut_none_coalesce_0__)).startswith("DATA"))  #578 (line in Coconut source)
                ) == ["HEADERS 1", "DATA 1 3 END_STREAM"]  #579 (line in Coconut source)



def _send_padded(sock: _socket.socket, n: int) -> None:  #582 (line in Coconut source)
    sock.sendall(padded(1, b"x", 250))  #583 (line in Coconut source)
    if n % 2 == 1:  #584 (line in Coconut source)
        frames_until(sock, lambda f: f[0].number == 8 and f[1].streamId == 1)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_padded)  #582 (line in Coconut source)


def test_ignored_trailers():  #588 (line in Coconut source)
    """Trailers, whole or in pieces, on a stream that has been reset."""  #589 (line in Coconut source)
    fragment = b"\x40\x05x-sum\x04many"  #590 (line in Coconut source)
    whole = [frame(HeadersFrame(nothing, fragment), 1, END_STREAM | END_HEADERS),]  #591 (line in Coconut source)
    pieces = [  #592 (line in Coconut source)
        frame(HeadersFrame(nothing, fragment[:4]), 1, END_STREAM),  #593 (line in Coconut source)
        continuation(1, fragment[4:])]  #594 (line in Coconut source)
    # (the next request refers to the field in them, so they have to be decoded)
    referring = frame(  #597 (line in Coconut source)
        HeadersFrame(nothing, block(*fields()) + b"\xbe"), 3, END_STREAM | END_HEADERS)  #598 (line in Coconut source)
    with serving() as (port, _):  #600 (line in Coconut source)
        assert [  #601 (line in Coconut source)
            exchange(port, record(b"5"), data(1, b"too much"), *trailers, referring, n=3)  #602 (line in Coconut source)
            for trailers in (whole, pieces)  #603 (line in Coconut source)
            ] == [["RST_STREAM 1 ProtocolError", "HEADERS 3", "DATA 3 6 END_STREAM"],] * 2  #604 (line in Coconut source)



@pytest.mark.filterwarnings(  #607 (line in Coconut source)
    "ignore::pytest.PytestUnhandledThreadExceptionWarning")  # which says what the handler raised  #608 (line in Coconut source)
def test_failing_handlers():  #610 (line in Coconut source)
    with serving(sconfig=configured(maxConcurrentStreams=Just(1))) as (port, _):  #611 (line in Coconut source)
        assert exchange(port, headers(1, *fields(b"/throw")), n=1) == [  #612 (line in Coconut source)
            "RST_STREAM 1 InternalError",]  #613 (line in Coconut source)
        # its place is free again
        with connected(port, headers(1, *fields(b"/throw"))) as sock:  #616 (line in Coconut source)
            frames_until(sock, lambda f: f[0] == FrameRSTStream)  #617 (line in Coconut source)
            sock.sendall(headers(3))  #618 (line in Coconut source)
            assert described(frames_until(sock, lambda f: f[0] == FrameData)[-1]) == (  #619 (line in Coconut source)
                "DATA 3 6 END_STREAM")  #620 (line in Coconut source)
        assert exchange(port, headers(1, *fields(b"/throw-body")), n=1)[-1] == (  #622 (line in Coconut source)
            "RST_STREAM 1 InternalError")  #623 (line in Coconut source)



@pytest.mark.filterwarnings(  #627 (line in Coconut source)
    "ignore::pytest.PytestUnhandledThreadExceptionWarning")  # which says what the handler raised  #628 (line in Coconut source)
def test_failing_requests():  #630 (line in Coconut source)
    @_coconut_tco  #631 (line in Coconut source)
    def fail(write, flush) -> IO:  #631 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(write(byteString(b"x")), throwIO(  #631 (line in Coconut source)
            ValueError("no more")))  #632 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail, None, lambda: {"IO": lambda: IO})  #631 (line in Coconut source)


    @do  #635 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #636 (line in Coconut source)
    async def client(send, aux) -> IO:  #636 (line in Coconut source)
        failed = await try_(  #637 (line in Coconut source)
            send(C.requestStreaming(b"POST", b"/count", [], fail), response_body))  #638 (line in Coconut source)
        cancelled = await try_(send(C.requestStreamingIface(  #640 (line in Coconut source)
            b"POST", b"/count", [], lambda iface: iface.outBodyCancel(nothing))  #641 (line in Coconut source)
            , response_body))  #642 (line in Coconut source)
        reset = await try_(send(get(b"/throw"), response_body))  #643 (line in Coconut source)
        fine = await send(get(b"/"), response_body)  #644 (line in Coconut source)
        return IO.__pure__((failed, cancelled, reset, fine))  #645 (line in Coconut source)


    with serving() as (port, _):  #647 (line in Coconut source)
        failed, cancelled, reset, fine = asking(port, client)  #648 (line in Coconut source)
        assert (_coconut.isinstance)(failed.x, ValueError)  #649 (line in Coconut source)
        assert cancelled.x == C.StreamCancelled()  #650 (line in Coconut source)
        assert reset.x == C.StreamErrorIsReceived(InternalError, 5)  #651 (line in Coconut source)
        assert fine == b"Hello!", TYPE_CHECKING or _coconut_assert_msg('fine == b"Hello!"', 'fine', fine)  #652 (line in Coconut source)



def test_streaming_bodies():  #655 (line in Coconut source)
    """What can be done with a body, and when."""  #656 (line in Coconut source)
    kept = unIO(newEmptyMVar)  #657 (line in Coconut source)

    @do  #659 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #660 (line in Coconut source)
    async def body(iface) -> IO:  #660 (line in Coconut source)
        await iface.outBodyPush(byteString(b"abc"))  #661 (line in Coconut source)
        await iface.outBodyPushFinal(byteString(b"def"))  #662 (line in Coconut source)
        late = await try_(iface.outBodyPush(byteString(b"ghi")))  #663 (line in Coconut source)
        return putMVar(kept, (iface, late))  #664 (line in Coconut source)


    @do  #666 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #667 (line in Coconut source)
    async def client(send, aux) -> IO:  #667 (line in Coconut source)
        echoed = await send(  #668 (line in Coconut source)
            C.requestStreamingIface(b"POST", b"/echo", [], body), response_body)  #669 (line in Coconut source)
        iface, late = await takeMVar(kept)  #671 (line in Coconut source)
        unfinished = await newEmptyMVar  #672 (line in Coconut source)
        again = await send(  #673 (line in Coconut source)
            C.requestStreamingIface(b"POST", b"/echo", [], _coconut_partial(putMVar, unfinished)),  #674 (line in Coconut source)
            response_body)  #675 (line in Coconut source)
        later = await takeMVar(unfinished)  #677 (line in Coconut source)
        over = await try_(later.outBodyPush(byteString(b"more")))  #678 (line in Coconut source)
        return IO.__pure__((echoed, late.x, again, over.x))  #679 (line in Coconut source)


    with serving() as (port, _):  #681 (line in Coconut source)
        assert asking(port, client) == (  #682 (line in Coconut source)
            b"abcdef", C.StreamPushedFinal(), b"", C.StreamOutOfScope())  #683 (line in Coconut source)


# Windows:



def test_windows():  #690 (line in Coconut source)
    def asked(window: int, path: bytes) -> (_coconut.typing.Tuple[int, str]):  #691 (line in Coconut source)
        """How much came, and the last frame, at the end of the message or window."""  #692 (line in Coconut source)
        with serving() as (port, _):  #693 (line in Coconut source)
            with connected(  #694 (line in Coconut source)
                port,  #695 (line in Coconut source)
                frame(SettingsFrame([(SettingsInitialWindowSize, window),])),  #696 (line in Coconut source)
                headers(1, *fields(path))  #697 (line in Coconut source)
                ) as sock:  #698 (line in Coconut source)
                return got(sock, window, 0)  #699 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"int": lambda: int, "bytes": lambda: bytes, "_coconut": lambda: _coconut, "str": lambda: str})  #691 (line in Coconut source)


    @_coconut_tco  #701 (line in Coconut source)
    def got(sock: T.Any, window: int, before: int) -> (_coconut.typing.Tuple[int, str]):  #701 (line in Coconut source)
        while True:  #701 (line in Coconut source)
            new = next_about_streams(sock)  #702 (line in Coconut source)
            total = before + (len(new[2].body) if new[0] == FrameData else 0)  #703 (line in Coconut source)
            if testEndStream(new[1].flags):  #704 (line in Coconut source)
                return (total, "END_STREAM")  #705 (line in Coconut source)
            if total < window:  #706 (line in Coconut source)
                try:  #707 (line in Coconut source)
                    _coconut_tre_check_0 = got is _coconut_recursive_func_0  #707 (line in Coconut source)
                except _coconut.NameError:  #707 (line in Coconut source)
                    _coconut_tre_check_0 = False  #707 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #707 (line in Coconut source)
                    (sock, window, before,) = (sock, window, total,)  #707 (line in Coconut source)
                    continue  #707 (line in Coconut source)
                else:  #707 (line in Coconut source)
                    return _coconut_tail_call_of(got)(sock, window, total)  #707 (line in Coconut source)

            sock.settimeout(0.2)  #708 (line in Coconut source)
            last = frames_until(sock, lambda f: testEndStream(f[1].flags))  #709 (line in Coconut source)
            return (total, "END_STREAM" if last else "more")  #710 (line in Coconut source)
            return None  #701 (line in Coconut source)

    _coconut_recursive_func_0 = got  #701 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(got, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "str": lambda: str})  #701 (line in Coconut source)


    assert asked(1000, b"/exact/1000") == (1000, "END_STREAM")  #712 (line in Coconut source)
    assert asked(100000, b"/exact/65535") == (65535, "END_STREAM")  #713 (line in Coconut source)
    assert asked(1000, b"/trailers/1000") == (1000, "END_STREAM")  #714 (line in Coconut source)
    assert asked(1000, b"/exact/1001") == (1000, "more")  #715 (line in Coconut source)



def test_shut_window():  #718 (line in Coconut source)
    """Responses without a body go on while others wait for a window."""  #719 (line in Coconut source)
    with serving() as (port, _):  #720 (line in Coconut source)
        with connected(  #721 (line in Coconut source)
            port,  #722 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 1000000),])),  #723 (line in Coconut source)
            headers(1, *fields(b"/endless"))  #724 (line in Coconut source)
            ) as sock:  #725 (line in Coconut source)
            _take(sock, 65535)  #726 (line in Coconut source)
            sock.sendall(headers(3, *fields(b"/none")))  #727 (line in Coconut source)
            assert described(next_about_streams(sock)) == "HEADERS 3 END_STREAM"  #728 (line in Coconut source)
            sock.sendall(frame(WindowUpdateFrame(5)))  #729 (line in Coconut source)
            assert described(next_about_streams(sock)) == "DATA 1 5"  #730 (line in Coconut source)



@_coconut_tco  #733 (line in Coconut source)
def _take(sock: _socket.socket, n: int) -> None:  #733 (line in Coconut source)
    """Receives so much DATA."""  #734 (line in Coconut source)
    if n > 0:  #735 (line in Coconut source)
        _, _, payload = frames_until(sock, lambda f: f[0] == FrameData)[-1]  #736 (line in Coconut source)
        return _coconut_tail_call_of(_take)(sock, n - len(payload.body))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #733 (line in Coconut source)


def next_about_streams(sock: _socket.socket) -> T.Any:  #740 (line in Coconut source)
    return frames_until(  #740 (line in Coconut source)
        sock, lambda f: f[1].streamId != 0  #741 (line in Coconut source)
        )[-1]  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_about_streams)  #740 (line in Coconut source)


def test_settings_change_windows():  #745 (line in Coconut source)
    with serving() as (port, _):  #746 (line in Coconut source)
        frames = exchanged(  #747 (line in Coconut source)
            port,  #748 (line in Coconut source)
            headers(1, *fields(b"/endless")),  #749 (line in Coconut source)
            frame(WindowUpdateFrame(2**31 - 65536), 1),  #750 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 2**31 - 1),])))  #751 (line in Coconut source)
        assert goodbye(frames)[0] == FlowControlError  #753 (line in Coconut source)



def test_flow_control():  #756 (line in Coconut source)
    """A server only takes as much as it said it would."""  #757 (line in Coconut source)
    body = b"a" * 5000  #758 (line in Coconut source)
    with serving(sconfig=configured(initialWindowSize=1000)) as (port, _):  #759 (line in Coconut source)
        # (until the client knows, it may send as much as HTTP/2 allows by default)
        assert recorded(port, record(b"5000"), data(1, body, True)) == Right(5000)  #761 (line in Coconut source)
        frames = exchanged(  #762 (line in Coconut source)
            port, SETTINGS_ACK, post(1, b"/slow/500"), data(1, body, True))  #763 (line in Coconut source)
        assert goodbye(frames) == (EnhanceYourCalm, b"exceeds stream flow-control limit")  #765 (line in Coconut source)



def test_connection_flow_control():  #768 (line in Coconut source)
    with serving(sconfig=H.defaultServerConfig._replace(connectionWindowSize=65535)) as (  #769 (line in Coconut source)
        port,  #770 (line in Coconut source)
        _,):  #771 (line in Coconut source)
        frames = exchanged(  #773 (line in Coconut source)
            port,  #774 (line in Coconut source)
            post(1, b"/slow/500"),  #775 (line in Coconut source)
            *[data(1, b"a" * 16384) for _ in range(5)])  #776 (line in Coconut source)
        assert goodbye(frames) == (  #778 (line in Coconut source)
            EnhanceYourCalm,  #779 (line in Coconut source)
            b"exceeds connection flow-control limit")  #780 (line in Coconut source)



def test_unread_body():  #784 (line in Coconut source)
    """What handlers don't read doesn't fill the connection's window."""  #785 (line in Coconut source)
    with serving(sconfig=H.defaultServerConfig._replace(connectionWindowSize=65535)) as (  #786 (line in Coconut source)
        port,  #787 (line in Coconut source)
        _,):  #788 (line in Coconut source)
        @do  #790 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #791 (line in Coconut source)
        async def client(send, aux) -> IO:  #791 (line in Coconut source)
            body = byteString(b"u" * 100000)  #792 (line in Coconut source)
            unread = await send(  #793 (line in Coconut source)
                C.requestBuilder(b"POST", b"/unread", [], body), response_body)  #794 (line in Coconut source)
            counted = await send(  #796 (line in Coconut source)
                C.requestBuilder(b"POST", b"/count", [], body), response_body)  #797 (line in Coconut source)
            return IO.__pure__((unread, counted))  #799 (line in Coconut source)


        assert asking(port, client) == (b"never mind", b"100000")  #801 (line in Coconut source)



def test_abandoned_responses():  #804 (line in Coconut source)
    """Responses that aren't read to the end give their streams and windows back."""  #805 (line in Coconut source)
    done = ValueError("done with it")  #806 (line in Coconut source)

    @do  #808 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO})  #809 (line in Coconut source)
    async def some_of(n: int, res) -> IO:  #809 (line in Coconut source)
        await C.getResponseBodyChunk(res)  #810 (line in Coconut source)
        return throwIO(done) if n % 2 else IO.__pure__(())  #811 (line in Coconut source)


    @do  #813 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #814 (line in Coconut source)
    async def client(send, aux) -> IO:  #814 (line in Coconut source)
        results = await traverse(  #815 (line in Coconut source)
            lambda n: try_(send(get(b"/endless"), _coconut_partial(some_of, n)), ValueError), range(70))  #816 (line in Coconut source)
        last = await send(get(b"/"), response_body)  #818 (line in Coconut source)
        return IO.__pure__((results, last))  #819 (line in Coconut source)


    with serving(sconfig=configured(rstRateLimit=1000)) as (port, _):  #821 (line in Coconut source)
        results, last = asking(port, client)  #822 (line in Coconut source)
        assert [(isinstance)(result, Left) for result in results] == [False, True] * 35  #823 (line in Coconut source)
        assert last == b"Hello!", TYPE_CHECKING or _coconut_assert_msg('last == b"Hello!"', 'last', last)  #824 (line in Coconut source)


# Streams:



def test_concurrency():  #830 (line in Coconut source)
    with serving(sconfig=configured(maxConcurrentStreams=Just(1))) as (port, _):  #831 (line in Coconut source)
        assert [d for d in exchange(  #832 (line in Coconut source)
            port,  #833 (line in Coconut source)
            headers(1, *fields(b"/slow/300")),  #834 (line in Coconut source)
            frame(RSTStreamFrame(Cancel), 1),  #835 (line in Coconut source)
            headers(3, *fields(b"/slow/300")),  #836 (line in Coconut source)
            headers(5),  #837 (line in Coconut source)
            n=1  #838 (line in Coconut source)
            ) if d.startswith(("RST", "GOAWAY"))] == ["RST_STREAM 5 RefusedStream",]  #839 (line in Coconut source)



def test_waiting_for_a_stream():  #842 (line in Coconut source)
    """Requests wait until the server takes them."""  #843 (line in Coconut source)
    with serving(sconfig=configured(maxConcurrentStreams=Just(2))) as (port, _):  #844 (line in Coconut source)
        # (the first tells the client how many the server takes)
        @_coconut_tco  #846 (line in Coconut source)
        def client(  #846 (line in Coconut source)
            send,  #847 (line in Coconut source)
            aux  #848 (line in Coconut source)
            ) -> IO:  #849 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(send(get(b"/"), response_body), mapConcurrently(  #849 (line in Coconut source)
                lambda _: send(get(b"/slow/10"), response_body), range(20)))  #850 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None,  #846 (line in Coconut source)
            lambda: {"IO": lambda: IO})  #849 (line in Coconut source)


        assert list(asking(port, client)) == [b"slow",] * 20  #853 (line in Coconut source)



def test_idle_and_closed_streams():  #856 (line in Coconut source)
    with serving() as (port, _):  #857 (line in Coconut source)
        assert exchange(port, frame(PriorityFrame(Priority(False, 3, 16)), 5), headers(1), n=2) == [  #858 (line in Coconut source)
            "HEADERS 1", "DATA 1 6 END_STREAM"]  #859 (line in Coconut source)
        assert goodbye(exchanged(port, data(1, b"x")))[0] == ProtocolError  #861 (line in Coconut source)
        assert goodbye(exchanged(port, headers(2)))[0] == ProtocolError  #862 (line in Coconut source)
        assert (  #863 (line in Coconut source)
            goodbye(exchanged(port, frame(WindowUpdateFrame(1), 1)))[0] == ProtocolError)  #864 (line in Coconut source)
        assert goodbye(exchanged(port, headers(3), headers(1)))[0] == ProtocolError  #866 (line in Coconut source)
        # (the header's own stream is half closed until it's answered)
        assert goodbye(exchanged(  #868 (line in Coconut source)
            port, headers(1, *fields(b"/slow/200")), headers(1)  #869 (line in Coconut source)
            ))[0] == StreamClosed  #870 (line in Coconut source)
        with connected(port, headers(1)) as sock:  #871 (line in Coconut source)
            frames_until(sock, lambda f: f[0] == FrameData)  #872 (line in Coconut source)
            sock.sendall(headers(1))  #873 (line in Coconut source)
            assert goodbye(frames_until(sock, const(False)))[0] == ProtocolError  #874 (line in Coconut source)



def test_field_blocks():  #877 (line in Coconut source)
    fragment = block(*fields())  #878 (line in Coconut source)
    intruders = [  #879 (line in Coconut source)
        frame(PingFrame(b"12345678")),  #880 (line in Coconut source)
        headers(3),  #881 (line in Coconut source)
        data(1, b""),  #882 (line in Coconut source)
        SETTINGS,  #883 (line in Coconut source)
        continuation(3, b""),  #884 (line in Coconut source)
        b"\0\0\0\xfa\0\0\0\0\1"]  #885 (line in Coconut source)
    opened = frame(HeadersFrame(nothing, fragment[:5]), 1, END_STREAM)  #887 (line in Coconut source)
    with serving() as (port, _):  #888 (line in Coconut source)
        assert [  #889 (line in Coconut source)
            (goodbye(frames), FramePing in [kind for kind, _, _ in frames])  #890 (line in Coconut source)
            for frames in [  #891 (line in Coconut source)
                exchanged(port, opened, intruder, continuation(1, fragment[5:]))  #892 (line in Coconut source)
                for intruder in intruders]  #893 (line in Coconut source)
            ] == [((ProtocolError, b"continuation frame must follow"), False),] * len(intruders)  #895 (line in Coconut source)
        assert exchange(port, opened, continuation(1, fragment[5:]), n=2) == [  #896 (line in Coconut source)
            "HEADERS 1", "DATA 1 6 END_STREAM"]  #897 (line in Coconut source)
        assert exchange(  #899 (line in Coconut source)
            port,  #900 (line in Coconut source)
            frame(HeadersFrame(nothing, b""), 1, END_STREAM),  #901 (line in Coconut source)
            continuation(1, fragment),  #902 (line in Coconut source)
            n=2  #903 (line in Coconut source)
            ) == ["HEADERS 1", "DATA 1 6 END_STREAM"]  #904 (line in Coconut source)



def test_unknown_frames():  #907 (line in Coconut source)
    def unknown(size: int, sid: int) -> bytes:  #908 (line in Coconut source)
        return (size.to_bytes(3, "big") + b"\xfa\xff" + sid.to_bytes(4, "big") + bytes(size))  #909 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(unknown, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #908 (line in Coconut source)


    with serving() as (port, _):  #912 (line in Coconut source)
        assert exchange(port, unknown(5, 0), unknown(5, 2), unknown(16384, 3), headers(1), n=2) == [  #913 (line in Coconut source)
            "HEADERS 1", "DATA 1 6 END_STREAM"]  #914 (line in Coconut source)
        assert goodbye(exchanged(port, unknown(16385, 2)))[0] == FrameSizeError  #916 (line in Coconut source)



def test_header_tables():  #919 (line in Coconut source)
    insert = b"\x82\x86\x84\x41\x09127.0.0.1"  #920 (line in Coconut source)
    refer = b"\x82\x86\x84\xbe"  #921 (line in Coconut source)

    @_coconut_tco  #923 (line in Coconut source)
    def asked(sid: int, fragment: bytes) -> bytes:  #923 (line in Coconut source)
        return _coconut_tail_call_of(frame)(  #923 (line in Coconut source)
            HeadersFrame(nothing, fragment), sid, END_STREAM | END_HEADERS)  #924 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #923 (line in Coconut source)


    with serving(sconfig=configured(headerTableSize=0)) as (port, _):  #927 (line in Coconut source)
        assert sorted([d for d in exchange(  #928 (line in Coconut source)
            port,  #929 (line in Coconut source)
            asked(1, insert),  #930 (line in Coconut source)
            asked(3, refer),  #931 (line in Coconut source)
            SETTINGS_ACK,  #932 (line in Coconut source)
            asked(5, b"\x20" + insert),  #933 (line in Coconut source)
            n=6  #934 (line in Coconut source)
            ) if d.startswith("H")]) == ["HEADERS 1", "HEADERS 3", "HEADERS 5"]  #935 (line in Coconut source)
        assert goodbye(  #936 (line in Coconut source)
            exchanged(port, SETTINGS_ACK, asked(1, b"\x3f\xe1\x1f" + insert))  #937 (line in Coconut source)
            )[0] == CompressionError  #938 (line in Coconut source)



def test_last_settings():  #941 (line in Coconut source)
    """The client's table is as large as the last of its settings says."""  #942 (line in Coconut source)
    with serving() as (port, _):  #943 (line in Coconut source)
        frames = exchanged(port, frame(SettingsFrame([  #944 (line in Coconut source)
            (SettingsTokenHeaderTableSize, 4096), (SettingsTokenHeaderTableSize, 0)]))  #945 (line in Coconut source)
            , headers(1), n=2)  #946 (line in Coconut source)
        assert [  #947 (line in Coconut source)
            payload.fragment[:1] for kind, _, payload in frames if kind == FrameHeaders  #948 (line in Coconut source)
            ] == [b"\x20",]  #949 (line in Coconut source)


# Attacks:



def test_attacks():  #955 (line in Coconut source)
    ping = frame(PingFrame(b"attacked"))  #956 (line in Coconut source)
    empty = frame(HeadersFrame(nothing, b""), 1)  #957 (line in Coconut source)
    with serving() as (port, _):  #958 (line in Coconut source)
        assert goodbye(exchanged(port, *[SETTINGS,] * 20)) == (  #959 (line in Coconut source)
            EnhanceYourCalm, b"too many settings")  #960 (line in Coconut source)
        assert goodbye(exchanged(port, *[ping,] * 30)) == (  #962 (line in Coconut source)
            EnhanceYourCalm,  #963 (line in Coconut source)
            b"too many ping")  #964 (line in Coconut source)
        assert goodbye(exchanged(port, empty, *[continuation(1, b"", False),] * 30)) == (  #966 (line in Coconut source)
            EnhanceYourCalm, b"too many empty continuation")  #967 (line in Coconut source)
        assert goodbye(exchanged(port, empty, *[continuation(1, b"x", False),] * 30)) == (  #969 (line in Coconut source)
            EnhanceYourCalm, b"Header is too fragmented")  #970 (line in Coconut source)
        assert goodbye(exchanged(port, post(1, b"/count"), *[data(1, b""),] * 30)) == (  #972 (line in Coconut source)
            EnhanceYourCalm, b"too many empty data")  #973 (line in Coconut source)



@pytest.mark.parametrize("rate, burst, n, expected", [  #977 (line in Coconut source)
    (33, 100, 64, None),  #978 (line in Coconut source)
    (33, 100, 2000, (EnhanceYourCalm, b"too many rst_stream")),  #979 (line in Coconut source)
    (4, 4, 10, (EnhanceYourCalm, b"too many rst_stream")),  #980 (line in Coconut source)
    (1000, 100, 200, None)])  #981 (line in Coconut source)
def test_rapid_reset(rate, burst, n, expected):  #983 (line in Coconut source)
    resets = [  #984 (line in Coconut source)
        post(sid, b"/count") + frame(RSTStreamFrame(Cancel), sid)  #985 (line in Coconut source)
        for sid in range(1, 2 * n, 2)]  #986 (line in Coconut source)
    with serving(sconfig=configured(rstRateLimit=rate, rstBurstLimit=burst)) as (  #988 (line in Coconut source)
        port,  #989 (line in Coconut source)
        _,):  #990 (line in Coconut source)
        with connected(port, *resets, headers(2 * n + 1)) as sock:  #992 (line in Coconut source)
            # (until that's answered, if the server is still there)
            assert (  #994 (line in Coconut source)
                goodbye(frames_until(sock, lambda f: f[1].streamId == 2 * n + 1)) == expected)  #995 (line in Coconut source)



def test_made_you_reset():  #999 (line in Coconut source)
    """Making a server reset streams is as bad as resetting them."""  #1000 (line in Coconut source)
    wrong = [  #1001 (line in Coconut source)
        post(sid, b"/count") + frame(WindowUpdateFrame(2**31 - 1), sid)  #1002 (line in Coconut source)
        for sid in range(1, 40, 2)]  #1003 (line in Coconut source)
    with serving(sconfig=configured(rstRateLimit=4, rstBurstLimit=4)) as (port, _):  #1005 (line in Coconut source)
        assert goodbye(exchanged(port, *wrong)) == (  #1006 (line in Coconut source)
            EnhanceYourCalm,  #1007 (line in Coconut source)
            b"too many stream errors")  #1008 (line in Coconut source)



def test_unread_flood():  #1012 (line in Coconut source)
    """A client that reads nothing of what it causes isn't read any more either."""  #1013 (line in Coconut source)
    sconfig = configured(pingRateLimit=10**9)  #1014 (line in Coconut source)
    pings = frame(PingFrame(b"flooding")) * 1000  #1015 (line in Coconut source)
    with serving(sconfig=sconfig) as (port, _):  #1016 (line in Coconut source)
        with connected(port) as sock:  #1017 (line in Coconut source)
            sock.settimeout(0.5)  #1018 (line in Coconut source)

            @_coconut_tco  #1020 (line in Coconut source)
            def flood(n: int) -> int:  #1020 (line in Coconut source)
                while True:  #1020 (line in Coconut source)
                    try:  #1021 (line in Coconut source)
                        sock.sendall(pings)  #1022 (line in Coconut source)
                    except _socket.timeout:  # (which is a TimeoutError from 3.10)  #1023 (line in Coconut source)
                        return n  #1024 (line in Coconut source)
                    if n > 5000:  #1025 (line in Coconut source)
                        return n  #1025 (line in Coconut source)
                    try:  #1025 (line in Coconut source)
                        _coconut_tre_check_0 = flood is _coconut_recursive_func_1  #1025 (line in Coconut source)
                    except _coconut.NameError:  #1025 (line in Coconut source)
                        _coconut_tre_check_0 = False  #1025 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #1025 (line in Coconut source)
                        (n,) = (n + 1,)  #1025 (line in Coconut source)
                        continue  #1025 (line in Coconut source)
                    else:  #1025 (line in Coconut source)
                        return _coconut_tail_call_of(flood)(n + 1)  #1025 (line in Coconut source)
                    return None  #1020 (line in Coconut source)

            _coconut_recursive_func_1 = flood  #1020 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(flood, None, lambda: {"int": lambda: int})  #1020 (line in Coconut source)


            assert flood(0) < 5000  #1027 (line in Coconut source)


# Endings:



def test_lasting_goodbye():  #1033 (line in Coconut source)
    """A GOAWAY says which requests were taken."""  #1034 (line in Coconut source)
    with serving() as (port, _):  #1035 (line in Coconut source)
        frames = exchanged(  #1036 (line in Coconut source)
            port,  #1037 (line in Coconut source)
            headers(1, *fields(b"/slow/300")),  #1038 (line in Coconut source)
            headers(3, *fields(b"/slow/300")),  #1039 (line in Coconut source)
            headers(2))  #1040 (line in Coconut source)
        assert frames[-1][2] == GoAwayFrame(3, ProtocolError, b"stream id should be odd")  #1042 (line in Coconut source)



def test_handlers_are_told():  #1045 (line in Coconut source)
    def asked(wait: T.Any) -> T.Any:  #1046 (line in Coconut source)
        told = unIO(newEmptyMVar)  #1047 (line in Coconut source)

        @_coconut_tco  #1049 (line in Coconut source)
        def handler(req, aux, respond) -> IO:  #1049 (line in Coconut source)
            return _coconut_tail_call_of(wait(req, respond).__bind__)(_coconut_partial(  #1049 (line in Coconut source)
                putMVar, told))  #1050 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"IO": lambda: IO})  #1049 (line in Coconut source)


        with serving(handler) as (port, _):  #1053 (line in Coconut source)
            connected(port, post(1, b"/")).close()  #1054 (line in Coconut source)
            return unIO(takeMVar(told))  #1055 (line in Coconut source)

    # (closing a socket with something to read in it is a reset on Windows)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"T": lambda: T})  #1046 (line in Coconut source)


    assert asked(lambda req, respond: try_(request_body(req))).x in (  #1058 (line in Coconut source)
        C.ConnectionIsClosed(), C.ConnectionIsReset())  #1059 (line in Coconut source)



def test_reset_handlers():  #1063 (line in Coconut source)
    """A handler whose stream was reset isn't left waiting."""  #1064 (line in Coconut source)
    told = unIO(newEmptyMVar)  #1065 (line in Coconut source)

    @do  #1067 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1068 (line in Coconut source)
    async def handler(req, aux, respond) -> IO:  #1068 (line in Coconut source)
        await threadDelay(200000)  #1069 (line in Coconut source)
        result = await try_(respond(text(b"late"), []))  #1070 (line in Coconut source)
        return putMVar(told, result)  #1071 (line in Coconut source)


    with serving(handler) as (port, _):  #1073 (line in Coconut source)
        with connected(port, headers(1), frame(RSTStreamFrame(Cancel), 1)):  #1074 (line in Coconut source)
            assert unIO(takeMVar(told)).x == C.StreamErrorIsReceived(Cancel, 1)  #1075 (line in Coconut source)



def test_goodbye_from_the_client():  #1078 (line in Coconut source)
    with serving() as (port, ends):  #1079 (line in Coconut source)
        assert exchange(  #1080 (line in Coconut source)
            port, headers(1, *fields(b"/slow/200")), frame(GoAwayFrame(0, NoError, b""))  #1081 (line in Coconut source)
            ) == ["HEADERS 1", "DATA 1 4 END_STREAM", "GOAWAY 1 NoError"]  #1082 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1083 (line in Coconut source)



def test_graceful_shutdown():  #1086 (line in Coconut source)
    """What was asked for before the server goes away for good is answered."""  #1087 (line in Coconut source)
    shutdown = unIO(newTVarIO(False))  #1088 (line in Coconut source)

    @_coconut_tco  #1090 (line in Coconut source)
    def run(config) -> IO:  #1090 (line in Coconut source)
        return _coconut_tail_call_of(H.runGracefully)(  #1090 (line in Coconut source)
            H.defaultServerConfig, config, server, readTVar(shutdown).__bind__(check))  #1091 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1090 (line in Coconut source)


    with serving(run=run) as (port, ends):  #1094 (line in Coconut source)
        with connected(port, headers(1, *fields(b"/slow/600"))) as sock:  #1095 (line in Coconut source)
            time.sleep(0.2)  #1096 (line in Coconut source)
            unIO(atomically(writeTVar(shutdown, True)))  #1097 (line in Coconut source)
            going = frames_until(sock, lambda f: f[0] == FramePing)  #1098 (line in Coconut source)
            assert described_all(going) == ["GOAWAY 2147483647 NoError",]  #1099 (line in Coconut source)
            sock.sendall(headers(3, *fields(b"/slow/600")) + frame(  #1100 (line in Coconut source)
                PingFrame(going[-1][2].opaque), 0, 1))  #1101 (line in Coconut source)
            assert described(frames_until(sock, lambda f: described(f) is not None)[-1]) == (  #1103 (line in Coconut source)
                "GOAWAY 3 NoError")  #1104 (line in Coconut source)
            sock.sendall(headers(5))  #1106 (line in Coconut source)
            assert described_all(frames_until(sock, const(False))) == [  #1107 (line in Coconut source)
                "RST_STREAM 5 RefusedStream",  #1108 (line in Coconut source)
                "HEADERS 1",  #1109 (line in Coconut source)
                "DATA 1 4 END_STREAM",  #1110 (line in Coconut source)
                "HEADERS 3",  #1111 (line in Coconut source)
                "DATA 3 4 END_STREAM",  #1112 (line in Coconut source)
                "GOAWAY 3 NoError"]  #1113 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1115 (line in Coconut source)
        # one that hasn't even begun ends at once
        with _socket.create_connection(("127.0.0.1", port), 5) as late:  #1117 (line in Coconut source)
            assert late.recv(100) == b""  #1118 (line in Coconut source)



def test_draining_has_a_limit():  #1121 (line in Coconut source)
    shutdown = unIO(newTVarIO(False))  #1122 (line in Coconut source)
    sconfig = H.defaultServerConfig._replace(drainTimeout=500000)  #1123 (line in Coconut source)

    @_coconut_tco  #1125 (line in Coconut source)
    def run(config) -> IO:  #1125 (line in Coconut source)
        return _coconut_tail_call_of(H.runGracefully)(  #1125 (line in Coconut source)
            sconfig, config, server, readTVar(shutdown).__bind__(check))  #1126 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1125 (line in Coconut source)


    with serving(run=run) as (port, ends):  #1129 (line in Coconut source)
        with connected(  #1130 (line in Coconut source)
            port,  #1131 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 2**31 - 1),])),  #1132 (line in Coconut source)
            frame(WindowUpdateFrame(2**31 - 65536)),  #1133 (line in Coconut source)
            headers(1, *fields(b"/endless"))):  #1134 (line in Coconut source)
            time.sleep(0.2)  #1136 (line in Coconut source)
            unIO(atomically(writeTVar(shutdown, True)))  #1137 (line in Coconut source)
            assert eventually(lambda: ends)[0].x == C.ConnectionIsTimeout()  #1138 (line in Coconut source)



def test_reads_that_cannot_give_up():  #1141 (line in Coconut source)
    """Configurations whose functions don't stop by themselves."""  #1142 (line in Coconut source)

    @_coconut_tco  #1144 (line in Coconut source)
    def simple(config) -> T.Any:  #1144 (line in Coconut source)
        return _coconut_tail_call_of(config._replace)(  #1144 (line in Coconut source)
            confReadNWith=nothing, confSendAllWith=nothing)  #1145 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(simple, None, lambda: {"T": lambda: T})  #1144 (line in Coconut source)


    with serving(timeout=300000, change=simple) as (port, ends):  #1148 (line in Coconut source)
        assert asking(  #1149 (line in Coconut source)
            port,  #1150 (line in Coconut source)
            lambda send, aux: send(get(b"/exact/100000"), response_body),  #1151 (line in Coconut source)
            change=simple  #1152 (line in Coconut source)
            ) == b"a" * 100000  #1153 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1154 (line in Coconut source)
        with _socket.create_connection(("127.0.0.1", port), 5):  #1155 (line in Coconut source)
            assert (  #1156 (line in Coconut source)
                eventually(lambda: len(ends) > 1) and ends[1].x == C.ConnectionIsTimeout())  #1157 (line in Coconut source)


# Clients' connections:



def test_requests_after_the_end():  #1164 (line in Coconut source)
    kept = unIO(newEmptyMVar)  #1165 (line in Coconut source)
    with serving() as (port, _):  #1166 (line in Coconut source)
        asking(port, lambda send, aux: putMVar(kept, send))  #1167 (line in Coconut source)
        send = unIO(takeMVar(kept))  #1168 (line in Coconut source)
        assert (  #1169 (line in Coconut source)
            raised(lambda: unIO(send(get(b"/"), response_body))) == C.ConnectionIsClosed())  #1170 (line in Coconut source)



def answering(  #1174 (line in Coconut source)
    respond: _coconut.typing.Callable[[_socket.socket], T.Any],  #1175 (line in Coconut source)
    client: T.Any,  #1176 (line in Coconut source)
    cconfig: T.Any=C.defaultClientConfig  #1177 (line in Coconut source)
    ) -> T.Any:  #1178 (line in Coconut source)
    """What a client gets from a server that sends any frames it likes."""  #1179 (line in Coconut source)
    listener = _socket.create_server(("127.0.0.1", 0))  #1180 (line in Coconut source)

    def serve() -> None:  #1182 (line in Coconut source)
        sock, _ = listener.accept()  #1183 (line in Coconut source)
        with sock:  #1184 (line in Coconut source)
            sock.settimeout(10)  #1185 (line in Coconut source)
            assert exactly(sock, len(connectionPreface)) == connectionPreface  #1186 (line in Coconut source)
            sock.sendall(SETTINGS)  #1187 (line in Coconut source)
            respond(sock)  #1188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #1182 (line in Coconut source)


    thread = threading.Thread(target=serve, daemon=True)  #1190 (line in Coconut source)
    thread.start()  #1191 (line in Coconut source)
    try:  #1192 (line in Coconut source)
        return unIO(try_(IO(lambda: asking(listener.getsockname()[1], client, cconfig))))  #1193 (line in Coconut source)
    finally:  #1194 (line in Coconut source)
        listener.close()  #1195 (line in Coconut source)
        thread.join(10)  #1196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answering)  #1174 (line in Coconut source)


def until_request(sock: _socket.socket, sid: int) -> None:  #1199 (line in Coconut source)
    frames_until(sock, lambda f: f[0] == FrameHeaders and f[1].streamId == sid)  #1200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(until_request)  #1199 (line in Coconut source)


OK = block((b":status", b"200"))  #1203 (line in Coconut source)


@_coconut_tco  #1206 (line in Coconut source)
def answer(  #1206 (line in Coconut source)
    sid: int,  #1207 (line in Coconut source)
    fragment: bytes=OK,  #1208 (line in Coconut source)
    flags: int=END_STREAM | END_HEADERS  #1209 (line in Coconut source)
    ) -> bytes:  #1210 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #1210 (line in Coconut source)
        HeadersFrame(nothing, fragment), sid, flags)  #1211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer)  #1206 (line in Coconut source)


@_coconut_tco  #1215 (line in Coconut source)
def status(send: T.Any, path: bytes=b"/") -> IO:  #1215 (line in Coconut source)
    return _coconut_tail_call_of(send)(  #1215 (line in Coconut source)
        get(path), lambda res: IO.__pure__(status_of(res)))  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #1215 (line in Coconut source)


@pytest.mark.parametrize("bad", [  #1220 (line in Coconut source)
    b"\x00\x01a\x01b",  #1221 (line in Coconut source)
    b"\x08\x05200\r\n",  #1222 (line in Coconut source)
    b"\x88\x84",  #1223 (line in Coconut source)
    b"\x88\x00\x11transfer-encoding\x07chunked"])  #1224 (line in Coconut source)
def test_bad_responses(bad):  #1226 (line in Coconut source)
    def respond(sock) -> None:  #1227 (line in Coconut source)
        until_request(sock, 1)  #1228 (line in Coconut source)
        sock.sendall(answer(1, bad))  #1229 (line in Coconut source)
        until_request(sock, 3)  #1230 (line in Coconut source)
        sock.sendall(answer(3))  #1231 (line in Coconut source)
        frames_until(sock, const(False))  #1232 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1227 (line in Coconut source)


    @do  #1234 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1235 (line in Coconut source)
    async def client(send, aux) -> IO:  #1235 (line in Coconut source)
        failed = await try_(status(send))  #1236 (line in Coconut source)
        fine = await status(send)  #1237 (line in Coconut source)
        return IO.__pure__((failed.x, fine))  #1238 (line in Coconut source)


    assert answering(respond, client) == Right((  #1240 (line in Coconut source)
        C.StreamErrorIsSent(ProtocolError, 1, b"illegal header"), 200))  #1241 (line in Coconut source)



@_coconut_tco  #1245 (line in Coconut source)
def promise(path: bytes, sid: int, parent: int=1) -> bytes:  #1245 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #1245 (line in Coconut source)
        PushPromiseFrame(sid, block(  #1246 (line in Coconut source)
            (b":method", b"GET"),  #1247 (line in Coconut source)
            (b":scheme", b"http"),  #1248 (line in Coconut source)
            (b":path", path),  #1249 (line in Coconut source)
            (b":authority", b"localhost"))),  #1250 (line in Coconut source)
        parent,  #1252 (line in Coconut source)
        END_HEADERS)  #1253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(promise)  #1245 (line in Coconut source)


def test_promises():  #1257 (line in Coconut source)
    def split(sock) -> None:  #1258 (line in Coconut source)
        fragment = promise(b"/", 2)[9 + 4:]  #1259 (line in Coconut source)
        until_request(sock, 1)  #1260 (line in Coconut source)
        sock.sendall(  #1261 (line in Coconut source)
            frame(PushPromiseFrame(2, b""), 1)  #1262 (line in Coconut source)
            + continuation(1, fragment[:3], False)  #1263 (line in Coconut source)
            + continuation(1, fragment[3:])  #1264 (line in Coconut source)
            + answer(1))  #1265 (line in Coconut source)
        frames_until(sock, const(False))  #1267 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #1258 (line in Coconut source)


    def within(sock) -> None:  #1269 (line in Coconut source)
        until_request(sock, 1)  #1270 (line in Coconut source)
        sock.sendall(answer(1, flags=0) + promise(b"/", 2) + continuation(1, b""))  #1271 (line in Coconut source)
        frames_until(sock, const(False))  #1272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1269 (line in Coconut source)


    assert answering(split, lambda send, aux: status(send, b"/x")) == Right(200)  #1274 (line in Coconut source)
    failed = answering(within, lambda send, aux: status(send))  #1275 (line in Coconut source)
    assert (failed.x.code, failed.x.reason) == (  #1276 (line in Coconut source)
        ProtocolError,  #1277 (line in Coconut source)
        b"continuation frame must follow")  #1278 (line in Coconut source)



def test_unwanted_promises():  #1282 (line in Coconut source)
    """A client refuses what it can't use, and forgets what nobody asks for."""  #1283 (line in Coconut source)
    sent = []  #1284 (line in Coconut source)

    def respond(sock) -> None:  #1286 (line in Coconut source)
        until_request(sock, 1)  #1287 (line in Coconut source)
        elsewhere = promise(b"/", 2).replace(b"localhost", b"otherhost")  #1288 (line in Coconut source)
        sock.sendall(  #1289 (line in Coconut source)
            elsewhere  #1290 (line in Coconut source)
            + promise(b"/a", 4)  #1291 (line in Coconut source)
            + promise(b"/b", 6)  #1292 (line in Coconut source)
            + promise(b"/c", 8)  #1293 (line in Coconut source)
            + answer(1))  #1294 (line in Coconut source)
        sent.extend(described_all(frames_until(sock, const(False))))  # NOQA (to look at later)  #1296 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1286 (line in Coconut source)


    cconfig = C.defaultClientConfig._replace(cacheLimit=2)  #1298 (line in Coconut source)
    assert answering(respond, lambda send, aux:  #1299 (line in Coconut source)
        ((bind)(status(send, b"/x"), (lambda code: (seqM)(threadDelay(100000), IO.__pure__(code)))))  #1300 (line in Coconut source)
        , cconfig) == Right(200)  #1301 (line in Coconut source)
    assert sent[:2] == ["RST_STREAM 2 RefusedStream", "RST_STREAM 4 Cancel"]  #1302 (line in Coconut source)



@_coconut_tco  #1305 (line in Coconut source)
def deadline(microseconds: int) -> IO:  #1305 (line in Coconut source)
    return _coconut_tail_call_of(registerDelay(microseconds).__fmap__)(  #1305 (line in Coconut source)
        lambda late: readTVar(late).__bind__(check))  #1306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deadline)  #1305 (line in Coconut source)


def test_giving_up():  #1310 (line in Coconut source)
    @do  #1311 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1312 (line in Coconut source)
    async def client(send, aux) -> IO:  #1312 (line in Coconut source)
        soon = await deadline(200000)  #1313 (line in Coconut source)
        waiting = await C.sendRequestWith(send, get(b"/slow/5000"), response_body, soon)  #1314 (line in Coconut source)
        body = C.requestStreaming(b"POST", b"/echo", [], lambda write, flush:  #1315 (line in Coconut source)
            ((seqM)((seqM)(write(byteString(b"some")), flush), threadDelay(5000000))))  #1316 (line in Coconut source)
        later = await deadline(200000)  #1318 (line in Coconut source)
        reading = await C.sendRequestWith(send, body, response_body, later)  #1319 (line in Coconut source)
        never = await deadline(20000000)  #1320 (line in Coconut source)
        fine = await C.sendRequestWith(send, get(b"/"), response_body, never)  #1321 (line in Coconut source)
        return IO.__pure__((waiting, reading, fine))  #1322 (line in Coconut source)


    with serving() as (port, _):  #1324 (line in Coconut source)
        waiting, reading, fine = asking(port, client)  #1325 (line in Coconut source)
        assert (waiting, reading, fine) == (Left(()), Left(()), Right(b"Hello!"))  #1326 (line in Coconut source)
        giveUp = unIO(deadline(200000))  #1327 (line in Coconut source)
        assert unIO(runTCPClient("127.0.0.1", str(port), lambda s: C.allocSimpleConfig(s, 1).__bind__(  #1328 (line in Coconut source)
            lambda config: C.runWith(  #1329 (line in Coconut source)
                C.defaultClientConfig,  #1330 (line in Coconut source)
                config,  #1331 (line in Coconut source)
                lambda send, aux: send(get(b"/slow/5000"), response_body),  #1332 (line in Coconut source)
                giveUp)  #1333 (line in Coconut source)
            ))) == Left(())  #1335 (line in Coconut source)



def test_servers_that_go_away():  #1338 (line in Coconut source)
    """Requests that won't be answered fail, and the others don't."""  #1339 (line in Coconut source)

    def respond(sock) -> None:  #1341 (line in Coconut source)
        until_request(sock, 3)  #1342 (line in Coconut source)
        sock.sendall(frame(GoAwayFrame(1, NoError, b"")))  #1343 (line in Coconut source)
        time.sleep(0.1)  #1344 (line in Coconut source)
        sock.sendall(answer(1, flags=END_HEADERS) + data(1, b"hello", True))  #1345 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1341 (line in Coconut source)


    @do  #1347 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1348 (line in Coconut source)
    async def client(send, aux) -> IO:  #1348 (line in Coconut source)
        first = await newEmptyMVar  #1349 (line in Coconut source)
        await forkIO((bind)(try_(send(get(b"/"), response_body)), _coconut_partial(putMVar, first)))  #1350 (line in Coconut source)
        await threadDelay(50000)  #1351 (line in Coconut source)
        second = await try_(send(get(b"/"), response_body))  #1352 (line in Coconut source)
        third = await try_(send(get(b"/"), response_body))  #1353 (line in Coconut source)
        answered = await takeMVar(first)  #1354 (line in Coconut source)
        return IO.__pure__((answered, second.x, third.x))  #1355 (line in Coconut source)


    assert answering(respond, client) == Right((  #1357 (line in Coconut source)
        Right(b"hello"), C.RequestIsUnprocessed(Just(3)), C.RequestIsUnprocessed(nothing)))  #1358 (line in Coconut source)



def test_lost_connections():  #1362 (line in Coconut source)
    def reset(sock) -> None:  #1363 (line in Coconut source)
        import struct  #1364 (line in Coconut source)
        until_request(sock, 1)  #1365 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_LINGER, struct.pack("ii", 1, 0))  #1366 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #1363 (line in Coconut source)


    def leave(sock) -> None:  #1368 (line in Coconut source)
        until_request(sock, 1)  #1369 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(leave)  #1368 (line in Coconut source)


    def complain(sock) -> None:  #1371 (line in Coconut source)
        until_request(sock, 1)  #1372 (line in Coconut source)
        sock.sendall(frame(GoAwayFrame(0, EnhanceYourCalm, b"too much")))  #1373 (line in Coconut source)
        time.sleep(0.2)  #1374 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(complain)  #1371 (line in Coconut source)


    @_coconut_tco  #1376 (line in Coconut source)
    def client(send, aux) -> IO:  #1376 (line in Coconut source)
        return _coconut_tail_call_of(status)(send)  #1376 (line in Coconut source)
    # (which it is depends on whether everything was read before)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO})  #1376 (line in Coconut source)


    assert answering(leave, client).x in (C.ConnectionIsClosed(), C.ConnectionIsReset())  #1378 (line in Coconut source)
    assert answering(complain, client).x == C.ConnectionErrorIsReceived(  #1379 (line in Coconut source)
        EnhanceYourCalm, 0, b"too much")  #1380 (line in Coconut source)
    assert answering(reset, client).x == C.ConnectionIsReset()  #1382 (line in Coconut source)



def test_incomplete_requests():  #1385 (line in Coconut source)
    with serving() as (port, _):  #1386 (line in Coconut source)
        def asked(**config: T.Any) -> T.Any:  #1387 (line in Coconut source)
            return unIO(try_(IO(lambda: asking(  #1387 (line in Coconut source)
                port, lambda send, aux: status(send), C.defaultClientConfig._replace(**config)  #1388 (line in Coconut source)
                )))).x  #1389 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"T": lambda: T})  #1387 (line in Coconut source)


        assert asked(scheme=b"") == C.StreamErrorIsReceived(ProtocolError, 1)  #1391 (line in Coconut source)
        assert asked(authority="") == C.StreamErrorIsReceived(ProtocolError, 1)  #1392 (line in Coconut source)
        assert asked(authority="::1") == 200  #1393 (line in Coconut source)


# Time:



def test_slow_connections():  #1399 (line in Coconut source)
    with serving(timeout=400000) as (port, ends):  #1400 (line in Coconut source)
        # half a preface
        with _socket.create_connection(("127.0.0.1", port), 5) as sock:  #1402 (line in Coconut source)
            sock.sendall(connectionPreface[:8])  #1403 (line in Coconut source)
            assert sock.recv(100) == b""  #1404 (line in Coconut source)
        assert ends[0].x == C.ConnectionIsTimeout()  #1405 (line in Coconut source)
        # nothing to do
        frames1 = exchanged(port)  #1407 (line in Coconut source)
        assert goodbye(frames1) == (NoError, b"no error")  #1408 (line in Coconut source)
        assert eventually(lambda: len(ends) == 2) and ends[1] == Right(())  #1409 (line in Coconut source)
        # a body that doesn't come
        frames2 = exchanged(port, post(1, b"/count"), data(1, b"abc"))  #1411 (line in Coconut source)
        assert goodbye(frames2) == (NoError, b"timeout")  #1412 (line in Coconut source)
        # a window that stays shut
        frames3 = exchanged(port, headers(1, *fields(b"/endless")))  #1414 (line in Coconut source)
        assert goodbye(frames3) == (NoError, b"timeout")  #1415 (line in Coconut source)



def test_slow_applications():  #1418 (line in Coconut source)
    """A handler takes as long as it likes, if the other side is still there."""  #1419 (line in Coconut source)
    with serving(timeout=300000) as (port, _):  #1420 (line in Coconut source)
        assert (  #1421 (line in Coconut source)
            asking(port, lambda send, aux: send(get(b"/slow/1000"), response_body))  #1422 (line in Coconut source)
            == b"slow")  #1423 (line in Coconut source)
        # but this client doesn't answer
        frames = exchanged(port, headers(1, *fields(b"/slow/1500")))  #1426 (line in Coconut source)
        assert FramePing in [kind for kind, _, _ in frames]  #1427 (line in Coconut source)
        assert goodbye(frames) == (NoError, b"timeout")  #1428 (line in Coconut source)



def test_writes_nobody_reads():  #1431 (line in Coconut source)
    with serving(timeout=400000) as (port, ends):  #1432 (line in Coconut source)
        with connected(  #1433 (line in Coconut source)
            port,  #1434 (line in Coconut source)
            frame(SettingsFrame([(SettingsInitialWindowSize, 2**31 - 1),])),  #1435 (line in Coconut source)
            frame(WindowUpdateFrame(2**31 - 65536)),  #1436 (line in Coconut source)
            headers(1, *fields(b"/endless"))):  #1437 (line in Coconut source)
            assert eventually(lambda: ends)[0].x == C.ConnectionIsTimeout()  #1439 (line in Coconut source)


# Programs that deal with the connection themselves:



def test_server_programs():  #1445 (line in Coconut source)
    """A server that answers two requests in the other order, and then is done."""  #1446 (line in Coconut source)

    @_coconut_tco  #1448 (line in Coconut source)
    def action(io) -> IO:  #1448 (line in Coconut source)
        @do  #1449 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1450 (line in Coconut source)
        async def main() -> IO:  #1450 (line in Coconut source)
            first, req = await io.sioReadRequest  #1451 (line in Coconut source)
            second, _ = await io.sioReadRequest  #1452 (line in Coconut source)
            await io.sioWriteResponse(second, text(b"second"))  #1453 (line in Coconut source)
            body = await request_body(req)  #1454 (line in Coconut source)
            return io.sioWriteResponse(first, text(b"first " + body))  #1455 (line in Coconut source)


        return _coconut_tail_call_of(IO.__pure__)(main())  #1457 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"IO": lambda: IO})  #1448 (line in Coconut source)


    @_coconut_tco  #1459 (line in Coconut source)
    def run(config) -> IO:  #1459 (line in Coconut source)
        return _coconut_tail_call_of(HI.runIO)(H.defaultServerConfig, config, action)  #1459 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1459 (line in Coconut source)


    with serving(run=run) as (port, ends):  #1460 (line in Coconut source)
        assert exchange(  #1461 (line in Coconut source)
            port, post(1, b"/"), headers(3), data(1, b"body", True)  #1462 (line in Coconut source)
            ) == [  #1463 (line in Coconut source)
            "HEADERS 3",  #1464 (line in Coconut source)
            "DATA 3 6 END_STREAM",  #1465 (line in Coconut source)
            "HEADERS 1",  #1466 (line in Coconut source)
            "DATA 1 10 END_STREAM",  #1467 (line in Coconut source)
            "GOAWAY 3 NoError"]  #1468 (line in Coconut source)
        assert eventually(lambda: ends) == [Right(()),]  #1470 (line in Coconut source)



def test_server_programs_end():  #1473 (line in Coconut source)
    ended = unIO(newEmptyMVar)  #1474 (line in Coconut source)
    @_coconut_tco  #1475 (line in Coconut source)
    def reading(io) -> IO:  #1475 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)((bind)(try_(io.sioReadRequest), _coconut_partial(putMVar, ended)))  #1475 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reading, None, lambda: {"IO": lambda: IO})  #1475 (line in Coconut source)


    @_coconut_tco  #1476 (line in Coconut source)
    def failing(io) -> IO:  #1476 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(throwIO(ValueError("as it is")))  #1476 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"IO": lambda: IO})  #1476 (line in Coconut source)


    @_coconut_tco  #1477 (line in Coconut source)
    def refusing(io) -> IO:  #1477 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)((seqM)(io.sioDone, threadDelay(300000)))  #1477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(refusing, None, lambda: {"IO": lambda: IO})  #1477 (line in Coconut source)


    @_coconut_tco  #1478 (line in Coconut source)
    def run(action, config) -> IO:  #1478 (line in Coconut source)
        return _coconut_tail_call_of(HI.runIO)(H.defaultServerConfig, config, action)  #1478 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"IO": lambda: IO})  #1478 (line in Coconut source)


    with serving(run=_coconut_partial(run, reading)) as (port, _):  #1479 (line in Coconut source)
        connected(port).close()  #1480 (line in Coconut source)
        assert unIO(takeMVar(ended)).x in (  #1481 (line in Coconut source)
            C.ConnectionIsClosed(), C.ConnectionIsReset())  #1482 (line in Coconut source)
    with serving(run=_coconut_partial(run, failing)) as (failing_port, ends):  #1484 (line in Coconut source)
        assert goodbye(exchanged(failing_port)) == (InternalError, b"application failed")  #1485 (line in Coconut source)
        assert (_coconut.isinstance)(eventually(lambda: ends)[0].x, ValueError)  #1486 (line in Coconut source)
    with serving(run=_coconut_partial(run, refusing)) as (refusing_port, _):  #1487 (line in Coconut source)
        with connected(refusing_port) as sock:  #1488 (line in Coconut source)
            time.sleep(0.1)  #1489 (line in Coconut source)
            sock.sendall(headers(1))  #1490 (line in Coconut source)
            assert described_all(frames_until(sock, const(False))) == [  #1491 (line in Coconut source)
                "RST_STREAM 1 RefusedStream", "GOAWAY 1 NoError"]  #1492 (line in Coconut source)



def test_client_programs():  #1496 (line in Coconut source)
    @_coconut_tco  #1497 (line in Coconut source)
    def action(io) -> IO:  #1497 (line in Coconut source)
        @do  #1498 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #1499 (line in Coconut source)
        async def main() -> IO:  #1499 (line in Coconut source)
            await io.cioWriteBytes(b"\0\0\3\xfa\0\0\0\0\0abc")  #1500 (line in Coconut source)
            one, first = await io.cioWriteRequest(get(b"/slow/100"))  #1501 (line in Coconut source)
            three, second = await io.cioWriteRequest(  #1502 (line in Coconut source)
                C.requestBuilder(b"POST", b"/echo", [], byteString(b"z" * 300000)))  #1503 (line in Coconut source)
            b = await io.cioReadResponse(second).__bind__(response_body)  #1505 (line in Coconut source)
            a = await io.cioReadResponse(first).__bind__(response_body)  #1506 (line in Coconut source)
            return IO.__pure__((one, three, a, len(b)))  #1507 (line in Coconut source)


        return _coconut_tail_call_of(IO.__pure__)(main())  #1509 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"IO": lambda: IO})  #1497 (line in Coconut source)


    with serving() as (port, _):  #1511 (line in Coconut source)
        assert unIO(runTCPClient("127.0.0.1", str(port), lambda s: C.allocSimpleConfig(s, 1).__bind__(  #1512 (line in Coconut source)
            lambda config: CI.runIO(C.defaultClientConfig, config, action)  #1513 (line in Coconut source)
            ))) == (1, 3, b"slow", 300000)  #1514 (line in Coconut source)
