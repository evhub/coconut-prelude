#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb7b7c76

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_http2_tls.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Network.HTTP2.TLS, after http2-tls' own."""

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



import contextlib  #3 (line in Coconut source)
import socket as _socket  #4 (line in Coconut source)
import ssl  #5 (line in Coconut source)
import time  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #14 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #14 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import registerDelay  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Control.Monad.STM import check  #17 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #17 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #18 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #19 (line in Coconut source)
import prelude.Network.HTTP2.Client as H  #20 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #21 (line in Coconut source)
import prelude.Network.HTTP2.Server as HS  #22 (line in Coconut source)
import prelude.Network.HTTP2.TLS.Client as C  #23 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import HandshakeFailed  #24 (line in Coconut source)
import prelude.Network.HTTP2.TLS.Server as S  #25 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #26 (line in Coconut source)
from prelude.tests.helpers import certificate  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #27 (line in Coconut source)
from prelude.tests.http2_helpers import eventually  #28 (line in Coconut source)
from prelude.tests.http2_helpers import get  #28 (line in Coconut source)
from prelude.tests.http2_helpers import server  #28 (line in Coconut source)
from prelude.tests.http2_helpers import status_and_body  #28 (line in Coconut source)
from prelude.tests.http2_helpers import text  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def _told(req: HS.Request, _aux: T.Any, respond: T.Any) -> IO[T.Any]:  #31 (line in Coconut source)
    return _coconut_tail_call_of(respond)(text(  #31 (line in Coconut source)
        fromMaybe(b"", HS.requestScheme(req))  #32 (line in Coconut source)
        + b" "  #33 (line in Coconut source)
        + fromMaybe("", HS.requestAuthority(req)).encode()), [])  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_told)  #31 (line in Coconut source)


@pytest.fixture(scope="module")  #38 (line in Coconut source)
@_coconut_tco  #39 (line in Coconut source)
def creds(tmp_path_factory):  #39 (line in Coconut source)
    return _coconut_tail_call_of(S.Credentials)(*certificate(tmp_path_factory.mktemp("certificate")))  #40 (line in Coconut source)



@pytest.fixture(scope="module")  #43 (line in Coconut source)
@_coconut_tco  #44 (line in Coconut source)
def trusting(creds):  #44 (line in Coconut source)
    return _coconut_tail_call_of(C.defaultSettings._replace)(  #45 (line in Coconut source)
        settingsTLSContext=lambda: ssl.create_default_context(cafile=creds.certFile))  #46 (line in Coconut source)



@contextlib.contextmanager  #50 (line in Coconut source)
@_coconut_lazy_annotated  #51 (line in Coconut source)
def _running(run: _coconut.typing.Callable[[Socket], IO[T.Any]]) -> T.Any:  #51 (line in Coconut source)
    listener = _socket.create_server(("127.0.0.1", 0))  #52 (line in Coconut source)
    thread = unIO(forkIO(run(Socket(listener))))  #53 (line in Coconut source)
    try:  #54 (line in Coconut source)
        yield listener.getsockname()[1]  #55 (line in Coconut source)
    finally:  #56 (line in Coconut source)
        unIO(killThread(thread))  #57 (line in Coconut source)
        listener.close()  #58 (line in Coconut source)



def _asking(path: bytes=b"/") -> T.Any:  #61 (line in Coconut source)
    return lambda send, _aux: send(  #61 (line in Coconut source)
        get(path), status_and_body)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #61 (line in Coconut source)


def test_tls(creds, trusting):  #66 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(S.defaultSettings, creds, s, server)) as port:  #67 (line in Coconut source)
        assert unIO(C.run(trusting, "localhost", port, _asking())) == (200, b"Hello!")  #68 (line in Coconut source)
        body = bytes(range(256)) * 2000  #69 (line in Coconut source)
        # (both ways at once)
        assert (list)(unIO(C.run(trusting, "localhost", port, lambda send, _aux: mapConcurrently(  #71 (line in Coconut source)
            lambda _: send(  #72 (line in Coconut source)
                H.requestBuilder(b"POST", b"/echo", [], byteString(body)),  #73 (line in Coconut source)
                status_and_body),  #74 (line in Coconut source)
            [1, 2, 3])))) == [  #76 (line in Coconut source)
            (200, body),] * 3  #77 (line in Coconut source)



def test_authority(creds, trusting):  #80 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(S.defaultSettings, creds, s, _told)) as port:  #81 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        def asked(run: T.Any) -> T.Any:  #82 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(run("localhost", port, _asking()))  #82 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"T": lambda: T})  #82 (line in Coconut source)


        assert asked(_coconut_partial(C.run, trusting)) == (200, b"https localhost:%d" % port)  #83 (line in Coconut source)
        assert asked(_coconut_partial(C.runWithConfig,  #84 (line in Coconut source)
            C.defaultClientConfig(trusting, "localhost"), trusting  #85 (line in Coconut source)
            )) == (200, b"https localhost")  #86 (line in Coconut source)
        # the name to check is the authority's, or another if there is one
        elsewhere = C.defaultClientConfig(trusting, "example.com:443")  #88 (line in Coconut source)
        assert (isinstance)(raised(lambda: asked(_coconut_partial(C.runWithConfig, elsewhere, trusting))), (  #89 (line in Coconut source)
            ssl.SSLCertVerificationError))  #90 (line in Coconut source)
        overridden = trusting._replace(settingsServerNameOverride=Just("localhost"))  #92 (line in Coconut source)
        assert asked(_coconut_partial(C.runWithConfig, elsewhere, overridden)) == (  #93 (line in Coconut source)
            200, b"https example.com:443")  #94 (line in Coconut source)



def test_certificates(creds, trusting):  #98 (line in Coconut source)
    settings = C.defaultSettings  #99 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(S.defaultSettings, creds, s, server)) as port:  #100 (line in Coconut source)
        @_coconut_tco  #101 (line in Coconut source)
        def asked(settings: C.Settings) -> T.Any:  #101 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(  #101 (line in Coconut source)
                C.run(settings, "localhost", port, _asking()))  #102 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"C": lambda: C, "T": lambda: T})  #101 (line in Coconut source)


        assert (isinstance)(raised(lambda: asked(settings)), ssl.SSLCertVerificationError)  #105 (line in Coconut source)
        assert asked(settings._replace(settingsValidateCert=False)) == (200, b"Hello!")  #106 (line in Coconut source)
        # (without a name, the server is still one that's trusted)
        assert asked(trusting._replace(settingsUseServerNameIndication=False)) == (  #108 (line in Coconut source)
            200, b"Hello!")  #109 (line in Coconut source)



def test_h2c():  #113 (line in Coconut source)
    with _running(lambda s: S.runH2CWithSocket(S.defaultSettings, s, _told)) as port:  #114 (line in Coconut source)
        assert unIO(C.runH2C(C.defaultSettings, "127.0.0.1", port, _asking())) == (  #115 (line in Coconut source)
            200, b"http 127.0.0.1:%d" % port)  #116 (line in Coconut source)



@_coconut_tco  #120 (line in Coconut source)
def _echoes(backend: T.Any) -> IO[T.Any]:  #120 (line in Coconut source)
    return _coconut_tail_call_of(backend.recv.__bind__)(  #120 (line in Coconut source)
        lambda piece: (seqM)(backend.send(piece), _echoes(backend)) if piece else IO.__pure__(()))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echoes)  #120 (line in Coconut source)


def test_other_protocols(creds, trusting):  #125 (line in Coconut source)
    with _running(lambda s: S.runTLSWithSocket(  #126 (line in Coconut source)
        S.defaultSettings, creds, s, "echo", _echoes  #127 (line in Coconut source)
        )) as port:  #128 (line in Coconut source)
        assert unIO(C.runTLS(trusting, "localhost", port, "echo", lambda backend:  #129 (line in Coconut source)
            ((seqM)(backend.sendMany([b"hel", b"lo"]), backend.recv)  #130 (line in Coconut source)
            ))) == b"hello"  #131 (line in Coconut source)
        # a server or a client that doesn't say that it knows HTTP/2 is refused
        assert (isinstance)(raised(  #133 (line in Coconut source)
            lambda: unIO(C.run(trusting, "localhost", port, _asking()))),  #134 (line in Coconut source)
            (HandshakeFailed, ssl.SSLError))  #135 (line in Coconut source)



def test_clients_without_http2(creds):  #138 (line in Coconut source)
    told = []  #139 (line in Coconut source)
    settings = S.defaultSettings._replace(settingsOnException=lambda _peer, err: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := told.append(err)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := told.append(err)) is None else __coconut_none_coalesce_0__)))  # NOQA (so that the test can look at it)  #140 (line in Coconut source)
    context = ssl.create_default_context(cafile=creds.certFile)  #143 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(settings, creds, s, server)) as port:  #144 (line in Coconut source)
        with _socket.create_connection(("127.0.0.1", port), 5) as sock:  #145 (line in Coconut source)
            with context.wrap_socket(sock, server_hostname="localhost") as tls:  #146 (line in Coconut source)
                assert tls.recv(100) == b""  #147 (line in Coconut source)
        assert eventually(lambda: told)  #148 (line in Coconut source)
        assert (isinstance)(told[0], HandshakeFailed)  #149 (line in Coconut source)



@_coconut_tco  #152 (line in Coconut source)
def _after(seconds: float) -> STM[T.Any]:  #152 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(unIO(registerDelay(int(seconds * 1000000)))).__bind__(check).__fmap__)(  #153 (line in Coconut source)
            const("enough"))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _config(settings: C.Settings) -> C.ClientConfig:  #159 (line in Coconut source)
    return _coconut_tail_call_of(C.defaultClientConfig)(  #159 (line in Coconut source)
        settings, "localhost")  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_config)  #159 (line in Coconut source)


def test_giving_up(creds, trusting):  #164 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(S.defaultSettings, creds, s, server)) as port:  #165 (line in Coconut source)
        runWith = _coconut_partial(C.runWith, _config(trusting), trusting, "localhost", port)  #166 (line in Coconut source)
        assert unIO(runWith(_asking(b"/slow/60000"), _after(0.3))) == Left("enough")  #167 (line in Coconut source)
        assert unIO(runWith(_asking(), _after(20))) == Right((200, b"Hello!"))  #168 (line in Coconut source)



@contextlib.contextmanager  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def _silence() -> T.Any:  #172 (line in Coconut source)
    """A server that accepts connections, and says nothing."""  #173 (line in Coconut source)
    with _socket.create_server(("127.0.0.1", 0)) as listener:  #174 (line in Coconut source)
        yield listener.getsockname()[1]  #175 (line in Coconut source)



def test_silent_servers(trusting):  #178 (line in Coconut source)
    """It doesn't wait for a handshake forever."""  #179 (line in Coconut source)
    with _silence() as port:  #180 (line in Coconut source)
        began = time.monotonic()  #181 (line in Coconut source)
        brief = trusting._replace(settingsTimeout=1)  #182 (line in Coconut source)
        assert (isinstance)(raised(  #183 (line in Coconut source)
            lambda: unIO(C.run(brief, "localhost", port, _asking()))),  #184 (line in Coconut source)
            ConnectionIsTimeout)  #185 (line in Coconut source)
        assert unIO(C.runWith(  #186 (line in Coconut source)
            _config(trusting), trusting, "localhost", port, _asking(), _after(0.3)  #187 (line in Coconut source)
            )) == Left("enough")  #188 (line in Coconut source)
        assert unIO(C.runTLSWith(  #189 (line in Coconut source)
            _config(trusting), trusting, "localhost", port, "echo", ((lambda _coconut_obj: _coconut_obj.recv) if TYPE_CHECKING else _coconut.operator.attrgetter("recv")), _after(0.3)  #190 (line in Coconut source)
            )) == Left("enough")  #191 (line in Coconut source)
        assert time.monotonic() - began < 15  #192 (line in Coconut source)



def test_silent_clients(creds):  #195 (line in Coconut source)
    settings = S.defaultSettings._replace(settingsTimeout=1)  #196 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(settings, creds, s, server)) as port:  #197 (line in Coconut source)
        with _socket.create_connection(("127.0.0.1", port), 20) as sock:  #198 (line in Coconut source)
            assert sock.recv(100) == b""  #199 (line in Coconut source)



def test_giving_up_on_what_is_read(creds, trusting):  #202 (line in Coconut source)
    with _running(lambda s: S.runTLSWithSocket(  #203 (line in Coconut source)
        S.defaultSettings, creds, s, "echo", ((lambda _coconut_obj: _coconut_obj.recv) if TYPE_CHECKING else _coconut.operator.attrgetter("recv"))  #204 (line in Coconut source)
        )) as port:  #205 (line in Coconut source)
        assert unIO(C.runTLSWith(  #206 (line in Coconut source)
            _config(trusting), trusting, "localhost", port, "echo", ((lambda _coconut_obj: _coconut_obj.recv) if TYPE_CHECKING else _coconut.operator.attrgetter("recv")), _after(0.5)  #207 (line in Coconut source)
            )) == Left("enough")  #208 (line in Coconut source)



def test_shutdown(creds, trusting):  #211 (line in Coconut source)
    """Whatever has been asked for is answered before the server ends."""  #212 (line in Coconut source)
    stops: T.List[IO[T.Any]] = []  #213 (line in Coconut source)
    ended = []  #214 (line in Coconut source)
    settings = S.defaultSettings._replace(settingsInstallShutdownHandler=lambda stop: IO(lambda: ((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := stops.append(stop)) else () if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else () if (__coconut_none_coalesce_1__ := stops.append(stop)) is None else __coconut_none_coalesce_1__)))  # NOQA (so that the test can stop it)  #215 (line in Coconut source)
    with _running(lambda s: S.runWithSocket(settings, creds, s, server).__bind__(lambda _: IO(lambda: ended.append(True)))) as port:  # NOQA (so that the test can look at it)  #218 (line in Coconut source)
        assert unIO(C.run(trusting, "localhost", port, lambda send, _aux: mapConcurrently(ident, [  #221 (line in Coconut source)
            send(get(b"/slow/500"), status_and_body),  #222 (line in Coconut source)
            (seqM)(threadDelay(200000), IO(lambda: unIO(stops[0])))  #223 (line in Coconut source)
            ])))[0] == (200, b"slow")  #224 (line in Coconut source)
        assert eventually(lambda: ended)  #225 (line in Coconut source)



def test_servers_that_do_not_answer() -> None:  #228 (line in Coconut source)
    with _socket.create_server(("127.0.0.1", 0)) as silent:  #229 (line in Coconut source)
        err = raised(lambda: unIO(C.run(  #230 (line in Coconut source)
            C.defaultSettings._replace(settingsTimeout=1),  #231 (line in Coconut source)
            "127.0.0.1",  #232 (line in Coconut source)
            silent.getsockname()[1],  #233 (line in Coconut source)
            lambda _send, _aux: IO.__pure__(()))))  #234 (line in Coconut source)
    assert (isinstance)(err, ConnectionIsTimeout)  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_servers_that_do_not_answer)  #228 (line in Coconut source)
