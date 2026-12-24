#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6bcdf487

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Network/WebSockets/Hybi13/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Hybi13: the protocol, which is RFC 6455's. (It was called
"hybi-13" when it was a draft.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import base64 as _base64  #6 (line in Coconut source)
import hashlib as _hashlib  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import struct as _struct  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #15 (line in Coconut source)
from prelude.Data.IORef import IORef  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #16 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import SizeLimit  #17 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import atMostSizeLimit  #17 (line in Coconut source)
from prelude.Network.WebSockets.Http import Headers  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import MalformedResponse  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestRejected  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import Response  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import ResponseHead  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import getRequestHeader  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import getResponseHeader  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import response101  #18 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import BinaryFrame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import CloseFrame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import ContinuationFrame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexContinue  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexError  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexSuccess  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import Frame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import FrameType  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import PingFrame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import PongFrame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import TextFrame  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import demultiplex  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import emptyDemultiplexState  #29 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Mask import maskPayload  #44 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Mask import randomMask  #44 (line in Coconut source)
from prelude.Network.WebSockets.Stream import Stream  #45 (line in Coconut source)
from prelude.Network.WebSockets.Stream import write  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Binary  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import ClientConnection  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Close  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionType  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Control  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import ParseException  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Ping  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Pong  #46 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  #46 (line in Coconut source)


#: headerVersions :: [ByteString]
headerVersions: T.List[bytes] = [b"13",]  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


# The handshake:


_KEY = mk(b"Sec-WebSocket-Key")  #68 (line in Coconut source)
_ACCEPT = mk(b"Sec-WebSocket-Accept")  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _hash_key(key: bytes) -> bytes:  #72 (line in Coconut source)
    """What the server answers a key with, to show that it knows what a WebSocket is."""  #73 (line in Coconut source)
    return _coconut_tail_call_of(_base64.b64encode)(_hashlib.sha1(key + b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").digest())  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_key)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def finishRequest(request: RequestHead, headers: Headers) -> Response:  #77 (line in Coconut source)
    """
    finishRequest :: RequestHead -> Headers -> Either HandshakeException Response
    -- the server's answer. This raises a MalformedRequest, instead of
    --  returning it.
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(response101)([(_ACCEPT, _hash_key(getRequestHeader(request, _KEY))), *headers], b"")  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishRequest)  #77 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def finishResponse(request: RequestHead, response: ResponseHead) -> Response:  #86 (line in Coconut source)
    """
    finishResponse :: RequestHead -> ResponseHead -> Either HandshakeException Response
    -- checks a server's answer. This raises what's wrong with it, instead of
    --  returning it.
    """  #91 (line in Coconut source)
    if response.responseCode == 400:  #92 (line in Coconut source)
        raise RequestRejected(request, response)  #93 (line in Coconut source)
    if response.responseCode != 101:  #94 (line in Coconut source)
        raise MalformedResponse(response, "Wrong response status or message.")  #95 (line in Coconut source)
    if getResponseHeader(response, _ACCEPT) != _hash_key(getRequestHeader(request, _KEY)):  #96 (line in Coconut source)
        raise MalformedResponse(response, "Challenge and response hashes do not match.")  #97 (line in Coconut source)
    return _coconut_tail_call_of(Response)(response, b"")  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishResponse)  #86 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def createRequest(host: bytes, path: bytes, secure: bool, headers: Headers) -> IO[RequestHead]:  #101 (line in Coconut source)
    """
    createRequest :: ByteString -> ByteString -> Bool -> Headers -> IO RequestHead
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: RequestHead(  #105 (line in Coconut source)
        path, [  #106 (line in Coconut source)
            (mk(b"Host"), host),  #108 (line in Coconut source)
            (mk(b"Connection"), b"Upgrade"),  #109 (line in Coconut source)
            (mk(b"Upgrade"), b"websocket"),  #110 (line in Coconut source)
            (_KEY, _base64.b64encode(_os.urandom(16))),  #111 (line in Coconut source)
            (mk(b"Sec-WebSocket-Version"), headerVersions[0]),  #112 (line in Coconut source)
            *headers],  #113 (line in Coconut source)
        secure))  #115 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createRequest)  #101 (line in Coconut source)


_OPCODES: T.Dict[FrameType, int] = {  #122 (line in Coconut source)
    ContinuationFrame(): 0x0,  #123 (line in Coconut source)
    TextFrame(): 0x1,  #124 (line in Coconut source)
    BinaryFrame(): 0x2,  #125 (line in Coconut source)
    CloseFrame(): 0x8,  #126 (line in Coconut source)
    PingFrame(): 0x9,  #127 (line in Coconut source)
    PongFrame(): 0xa}  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
_FRAME_TYPES: T.Dict[int, FrameType] = {opcode: tp for tp, opcode in _OPCODES.items()}  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _length_bytes(masked: int, size: int) -> bytes:  #133 (line in Coconut source)
        """A payload's length, given the bit that says whether it's masked."""  #133 (line in Coconut source)

        if size < 126:  #136 (line in Coconut source)
            return _struct.pack("!B", masked | size)  #136 (line in Coconut source)
        if size < 0x10000:  #137 (line in Coconut source)
            return _struct.pack("!BH", masked | 126, size)  #137 (line in Coconut source)
        return _struct.pack("!BQ", masked | 127, size)  #138 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 masked, size', {"masked": 'int', "size": 'int', "return": 'bytes'})  #134 (line in Coconut source)
    def _length_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """A payload's length, given the bit that says whether it's masked."""  #133 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("masked" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("masked")  #136 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #136 (line in Coconut source)
                _coconut_match_set_name_masked = _coconut_match_temp_0  #136 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_1  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                masked = _coconut_match_set_name_masked  #136 (line in Coconut source)
                size = _coconut_match_set_name_size  #136 (line in Coconut source)
                if size < 126:  #136 (line in Coconut source)

                    return _coconut_tail_call_of(_struct.pack)("!B", masked | size)  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("masked" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("masked")  #137 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #137 (line in Coconut source)
                _coconut_match_set_name_masked = _coconut_match_temp_2  #137 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_3  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                masked = _coconut_match_set_name_masked  #137 (line in Coconut source)
                size = _coconut_match_set_name_size  #137 (line in Coconut source)
                if size < 0x10000:  #137 (line in Coconut source)

                    return _coconut_tail_call_of(_struct.pack)("!BH", masked | 126, size)  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_0 = False  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("masked" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("masked")  #138 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #138 (line in Coconut source)
                _coconut_match_set_name_masked = _coconut_match_temp_4  #138 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_5  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                masked = _coconut_match_set_name_masked  #138 (line in Coconut source)
                size = _coconut_match_set_name_size  #138 (line in Coconut source)

                return _coconut_tail_call_of(_struct.pack)("!BQ", masked | 127, size)  #138 (line in Coconut source)



        if _coconut_match_check_0 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _length_bytes:', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




def encodeFrame(mask: Maybe[bytes], frame: Frame) -> bytes:  #141 (line in Coconut source)
    """
    encodeFrame :: Maybe Mask -> Frame -> Builder
    -- the four bytes of a mask, if there's one, are what the payload is xored with
    """  #145 (line in Coconut source)
    _coconut_where_opcode_0 = _OPCODES[frame.frameType]  #155 (line in Coconut source)
# (a control frame can't be longer than this)
    _coconut_where_payload_0 = frame.framePayload[:125] if _coconut_where_opcode_0 >= 0x8 else frame.framePayload  #157 (line in Coconut source)


    return (  #146 (line in Coconut source)
        bytes([  #147 (line in Coconut source)
            (0x80 if frame.frameFin else 0) | (0x40 if frame.frameRsv1 else 0)  #148 (line in Coconut source)
            | (0x20 if frame.frameRsv2 else 0) | (0x10 if frame.frameRsv3 else 0) | _coconut_where_opcode_0,])  #149 (line in Coconut source)
        + _length_bytes(maybe(0, const(0x80), mask), len(_coconut_where_payload_0))  #151 (line in Coconut source)
        + maybe(b"", ident, mask)  #152 (line in Coconut source)
        + maskPayload(mask, _coconut_where_payload_0))  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFrame)  #141 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _frame_of(message: Message) -> Frame:  #160 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #160 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(Data, 4)[0] or Data) and _coconut.isinstance(message, _coconut.unhandled_data_type(Control, 1)[0] or Control):  #160 (line in Coconut source)
                pass  #160 (line in Coconut source)
            elif _coconut.isinstance(message, _coconut.unhandled_data_type(Data, 4)[0] or Data):  #160 (line in Coconut source)
                _coconut.match_unhandled(message)  #160 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Data)(message)[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Text, 2)[0] or Text) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Binary, 1)[0] or Binary):  #160 (line in Coconut source)
                    pass  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #160 (line in Coconut source)
            elif _coconut.isinstance(message, _coconut.unhandled_data_type(Control, 1)[0] or Control):  #160 (line in Coconut source)
                _coconut.match_unhandled(message)  #160 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(Control)(message)[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Close, 2)[0] or Close) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Ping, 1)[0] or Ping) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Pong, 1)[0] or Pong):  #160 (line in Coconut source)
                    pass  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                _coconut.match_must_be_total(message)  #160 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Text, 'Text', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Data)(message)[0]  #162 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Text)  #162 (line in Coconut source)
            _coconut_case_payload_0 = _coconut.fields_of(Text)(_coconut_case_item_0)[0]  #162 (line in Coconut source)
            _coconut_case_a_0 = _coconut.fields_of(Data)(message)[1]  #162 (line in Coconut source)
            _coconut_case_b_0 = _coconut.fields_of(Data)(message)[2]  #162 (line in Coconut source)
            _coconut_case_c_0 = _coconut.fields_of(Data)(message)[3]  #162 (line in Coconut source)
            return Frame(True, _coconut_case_a_0, _coconut_case_b_0, _coconut_case_c_0, TextFrame(), _coconut_case_payload_0)  #162 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #163 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Data)(message)[0]  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Binary)  #163 (line in Coconut source)
            _coconut_case_payload_1 = _coconut.fields_of(Binary)(_coconut_case_item_1)[0]  #163 (line in Coconut source)
            _coconut_case_a_1 = _coconut.fields_of(Data)(message)[1]  #163 (line in Coconut source)
            _coconut_case_b_1 = _coconut.fields_of(Data)(message)[2]  #163 (line in Coconut source)
            _coconut_case_c_1 = _coconut.fields_of(Data)(message)[3]  #163 (line in Coconut source)
            return Frame(True, _coconut_case_a_1, _coconut_case_b_1, _coconut_case_c_1, BinaryFrame(), _coconut_case_payload_1)  #163 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #164 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Control)(message)[0]  #164 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Close)  #164 (line in Coconut source)
            code = _coconut.fields_of(Close)(_coconut_case_item_2)[0]  #164 (line in Coconut source)
            reason = _coconut.fields_of(Close)(_coconut_case_item_2)[1]  #164 (line in Coconut source)
            return _control_frame(CloseFrame(), _struct.pack("!H", code) + reason)  #164 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Control)(message)[0]  #165 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Ping)  #165 (line in Coconut source)
            _coconut_case_payload_2 = _coconut.fields_of(Ping)(_coconut_case_item_3)[0]  #165 (line in Coconut source)
            return _control_frame(PingFrame(), _coconut_case_payload_2)  #165 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #166 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Control)(message)[0]  #166 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pong)  #166 (line in Coconut source)
            _coconut_case_payload_3 = _coconut.fields_of(Pong)(_coconut_case_item_4)[0]  #166 (line in Coconut source)
            return _control_frame(PongFrame(), _coconut_case_payload_3)  #166 (line in Coconut source)


        raise _coconut.NotImplementedError  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('1 message', {"message": 'Message', "return": 'Frame'})  #161 (line in Coconut source)
    def _frame_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Data):  #162 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Data, 'Data', 4)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #162 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[1]  #162 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_7[2]  #162 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_7[3]  #162 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Text):  #162 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Text, 'Text', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #162 (line in Coconut source)
                                _coconut_match_set_name_payload = _coconut_match_temp_9[0]  #162 (line in Coconut source)
                                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #162 (line in Coconut source)
                a = _coconut_match_set_name_a  #162 (line in Coconut source)
                b = _coconut_match_set_name_b  #162 (line in Coconut source)
                c = _coconut_match_set_name_c  #162 (line in Coconut source)

                return _coconut_tail_call_of(Frame)(True, a, b, c, TextFrame(), payload)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Data):  #163 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Data, 'Data', 4)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #163 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[1]  #163 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[2]  #163 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_11[3]  #163 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Binary):  #163 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #163 (line in Coconut source)
                                _coconut_match_set_name_payload = _coconut_match_temp_13[0]  #163 (line in Coconut source)
                                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #163 (line in Coconut source)
                a = _coconut_match_set_name_a  #163 (line in Coconut source)
                b = _coconut_match_set_name_b  #163 (line in Coconut source)
                c = _coconut_match_set_name_c  #163 (line in Coconut source)

                return _coconut_tail_call_of(Frame)(True, a, b, c, BinaryFrame(), payload)  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Control):  #164 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Control, 'Control', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #164 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #164 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Close):  #164 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Close, 'Close', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #164 (line in Coconut source)
                                _coconut_match_set_name_code = _coconut_match_temp_17[0]  #164 (line in Coconut source)
                                _coconut_match_set_name_reason = _coconut_match_temp_17[1]  #164 (line in Coconut source)
                                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                code = _coconut_match_set_name_code  #164 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #164 (line in Coconut source)

                return _coconut_tail_call_of(_control_frame)(CloseFrame(), _struct.pack("!H", code) + reason)  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            if not TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Control)) if _coconut_match_args_len == 1 else False  #165 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #165 (line in Coconut source)
                if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #165 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Control):  #165 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Control, 'Control', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #165 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #165 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Ping):  #165 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #165 (line in Coconut source)
                                    _coconut_match_set_name_payload = _coconut_match_temp_21[0]  #165 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                        _coconut_match_check_1 = True  #165 (line in Coconut source)
                if _coconut_match_check_1:  #165 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #165 (line in Coconut source)

                    return _coconut_tail_call_of(_control_frame)(PingFrame(), payload)  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Control):  #166 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Control, 'Control', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #166 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #166 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Pong):  #166 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #166 (line in Coconut source)
                                    _coconut_match_set_name_payload = _coconut_match_temp_25[0]  #166 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                        _coconut_match_check_1 = True  #166 (line in Coconut source)
                if _coconut_match_check_1:  #166 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #166 (line in Coconut source)

                    return _coconut_tail_call_of(_control_frame)(PongFrame(), payload)  #166 (line in Coconut source)



        if _coconut_match_check_1 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _frame_of:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




@_coconut_tco  #169 (line in Coconut source)
def _control_frame(tp: FrameType, payload: bytes) -> Frame:  #169 (line in Coconut source)
    return _coconut_tail_call_of(Frame)(True, False, False, False, tp, payload)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_control_frame)  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def encodeMessage(side: ConnectionType, message: Message) -> bytes:  #172 (line in Coconut source)
    """
    encodeMessage :: RandomGen g => ConnectionType -> g -> Message -> (g, Builder)
    -- what a client sends is masked, with random numbers from the system
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(encodeFrame)(Just(randomMask()) if side == ClientConnection() else nothing, _frame_of(message))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeMessage)  #172 (line in Coconut source)


def encodeMessages(side: ConnectionType, stream: Stream) -> _coconut.typing.Callable[[_coconut.typing.Sequence[Message]], IO[Unit]]:  #180 (line in Coconut source)
    """
    encodeMessages :: ConnectionType -> Stream -> IO ([Message] -> IO ())
    """  #183 (line in Coconut source)
    return lambda messages: write(stream, b"".join(map(_coconut_partial(encodeMessage, side), messages)))  #184 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeMessages)  #180 (line in Coconut source)


def _exactly(stream: Stream, size: int) -> bytes:  #190 (line in Coconut source)
    """
    The next bytes, or fewer at the end. They're read in pieces, so that
    someone who only says that a lot is coming doesn't take up any memory.
    """  #194 (line in Coconut source)

    def piece(left: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #196 (line in Coconut source)
        read = stream.reader.read(min(left, 65536)) if left else b""  #197 (line in Coconut source)
        return (read, left - len(read)) if read else None  #198 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(piece, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #196 (line in Coconut source)


    return b"".join(unfold(piece, size))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #190 (line in Coconut source)


def _expect(stream: Stream, size: int) -> bytes:  #203 (line in Coconut source)
    found = _exactly(stream, size)  #204 (line in Coconut source)
    if len(found) < size:  #205 (line in Coconut source)
        raise ParseException("the connection ended in the middle of a frame")  #206 (line in Coconut source)
    return found  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def parseFrame(limit: SizeLimit, stream: Stream) -> Maybe[Frame]:  #210 (line in Coconut source)
    """
    parseFrame :: SizeLimit -> Get Frame
    -- reads one from a stream, unless it has ended
    """  #214 (line in Coconut source)
    start = _exactly(stream, 1)  #215 (line in Coconut source)
    if not start:  #216 (line in Coconut source)
        return nothing  #217 (line in Coconut source)
    second = _expect(stream, 1)[0]  #218 (line in Coconut source)
    fin, opcode = bool(start[0] & 0x80), start[0] & 0x0f  #219 (line in Coconut source)
    size = _payload_size(stream, second & 0x7f)  #220 (line in Coconut source)
    if not atMostSizeLimit(size, limit):  #221 (line in Coconut source)
        raise ParseException(f"Frame of size {size} exceeded limit")  #222 (line in Coconut source)
    if opcode not in _FRAME_TYPES:  #223 (line in Coconut source)
        raise ParseException(f"Unknown opcode: {opcode}")  #224 (line in Coconut source)
    if opcode >= 0x8 and not fin:  #225 (line in Coconut source)
        raise ParseException("Control Frames must not be fragmented!")  #226 (line in Coconut source)
    if opcode >= 0x8 and size > 125:  #227 (line in Coconut source)
        raise ParseException("Control Frames must not carry payload > 125 bytes!")  #228 (line in Coconut source)
    mask = Just(_expect(stream, 4)) if second & 0x80 else nothing  #229 (line in Coconut source)
    payload = maskPayload(mask, _expect(stream, size))  #230 (line in Coconut source)
    rsv1, rsv2, rsv3 = (bool(start[0] & bit) for bit in (0x40, 0x20, 0x10))  #231 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Frame(fin, rsv1, rsv2, rsv3, _FRAME_TYPES[opcode], payload))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFrame)  #210 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _payload_size(stream: Stream, short: int) -> int:  #235 (line in Coconut source)

        if short == 126:  #237 (line in Coconut source)
            return int.from_bytes(_expect(stream, 2), "big")  #237 (line in Coconut source)
        if short == 127:  #238 (line in Coconut source)
            return int.from_bytes(_expect(stream, 8), "big")  #238 (line in Coconut source)
        return short  #239 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('0 stream, short', {"stream": 'Stream', "short": 'int', "return": 'int'})  #236 (line in Coconut source)
    def _payload_size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        if not _coconut_match_check_2:  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stream" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                if _coconut_match_args[1] == 126:  #237 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_args[0]  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_2 = True  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #237 (line in Coconut source)

                return _coconut_tail_call_of(int.from_bytes)(_expect(stream, 2), "big")  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stream" not in _coconut_match_kwargs):  #238 (line in Coconut source)
                if _coconut_match_args[1] == 127:  #238 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_args[0]  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_2 = True  #238 (line in Coconut source)
            if _coconut_match_check_2:  #238 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #238 (line in Coconut source)

                return _coconut_tail_call_of(int.from_bytes)(_expect(stream, 8), "big")  #238 (line in Coconut source)

        if not _coconut_match_check_2:  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("short" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("short")  #239 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_temp_26  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_2 = True  #239 (line in Coconut source)
            if _coconut_match_check_2:  #239 (line in Coconut source)
                short = _coconut_match_set_name_short  #239 (line in Coconut source)

                return short  #239 (line in Coconut source)



        if _coconut_match_check_2 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _payload_size:', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




@_coconut_tco  #242 (line in Coconut source)
def decodeMessages(frame_limit: SizeLimit, message_limit: SizeLimit, stream: Stream) -> IO[IO[Maybe[Message]]]:  #242 (line in Coconut source)
    """
    decodeMessages :: SizeLimit -> SizeLimit -> Stream -> IO (IO (Maybe Message))
    -- an action that reads the next message, or gives Nothing at the end
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(emptyDemultiplexState), (lambda state: (  #247 (line in Coconut source)
        IO.__pure__(IO(lambda: _next_message(frame_limit, message_limit, stream, state))))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeMessages)  #242 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _next_message(  #252 (line in Coconut source)
    frame_limit: SizeLimit, message_limit: SizeLimit, stream: Stream, state: IORef[T.Any]  #253 (line in Coconut source)
    ) -> Maybe[Message]:  #254 (line in Coconut source)
    while True:  #252 (line in Coconut source)
        _coconut_case_match_to_0 = parseFrame(frame_limit, stream)  #255 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #256 (line in Coconut source)
            _coconut_match_set_name_frame = _coconut_sentinel  #256 (line in Coconut source)
            frame = _coconut_sentinel  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #256 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #256 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_match_temp_27[0]  #256 (line in Coconut source)
                _coconut_case_match_check_0 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_0:  #256 (line in Coconut source)
            frame = _coconut_match_set_name_frame  #256 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #256 (line in Coconut source)
            result, new = demultiplex(message_limit, unIO(readIORef(state)), frame)  #257 (line in Coconut source)
            unIO(writeIORef(state, new))  #258 (line in Coconut source)
            _coconut_case_match_to_1 = result  #259 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #260 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_sentinel  #260 (line in Coconut source)
                message = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, DemultiplexSuccess):  #260 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_1, DemultiplexSuccess, 'DemultiplexSuccess', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #260 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_28[0]  #260 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_case_match_check_1:  #260 (line in Coconut source)
                message = _coconut_match_set_name_message  #260 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #260 (line in Coconut source)
                return _coconut_tail_call_of(Just)(message)  #261 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #262 (line in Coconut source)
                if TYPE_CHECKING:  #262 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #262 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #262 (line in Coconut source)
                    err = _coconut_sentinel  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, DemultiplexError):  #262 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, DemultiplexError, 'DemultiplexError', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #262 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_29[0]  #262 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #262 (line in Coconut source)
                if _coconut_case_match_check_1:  #262 (line in Coconut source)
                    err = _coconut_match_set_name_err  #262 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #262 (line in Coconut source)
                    raise err  #263 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #264 (line in Coconut source)
                if TYPE_CHECKING:  #264 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, DemultiplexContinue):  #264 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_1, DemultiplexContinue, 'DemultiplexContinue', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #264 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #264 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #264 (line in Coconut source)
                    try:  #265 (line in Coconut source)
                        _coconut_tre_check_0 = _next_message is _coconut_recursive_func_0  #265 (line in Coconut source)
                    except _coconut.NameError:  #265 (line in Coconut source)
                        _coconut_tre_check_0 = False  #265 (line in Coconut source)
                    if _coconut_tre_check_0:  #265 (line in Coconut source)
                        continue  #265 (line in Coconut source)
                    else:  #265 (line in Coconut source)
                        return _coconut_tail_call_of(_next_message)(frame_limit, message_limit, stream, state)  #265 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #259 (line in Coconut source)
                if TYPE_CHECKING:  #259 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #259 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DemultiplexSuccess, 1)[0] or DemultiplexSuccess) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DemultiplexError, 1)[0] or DemultiplexError) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DemultiplexContinue, 0)[0] or DemultiplexContinue):  #259 (line in Coconut source)
                        _coconut.match_already_handled()  #259 (line in Coconut source)
                    else:  #259 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #259 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #259 (line in Coconut source)
                    try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(DemultiplexSuccess, 1)[0] or DemultiplexSuccess, _coconut.unhandled_data_type(DemultiplexError, 1)[0] or DemultiplexError, _coconut.unhandled_data_type(DemultiplexContinue, 0)[0] or DemultiplexContinue))  #259 (line in Coconut source)
                    finally: pass  #259 (line in Coconut source)

        else:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #266 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #266 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #266 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
                return nothing  #267 (line in Coconut source)


            if _coconut_case_match_check_0 is False:  #255 (line in Coconut source)
                if TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #255 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #255 (line in Coconut source)
                        _coconut.match_already_handled()  #255 (line in Coconut source)
                    else:  #255 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #255 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #255 (line in Coconut source)
        return None  #252 (line in Coconut source)
_coconut_recursive_func_0 = _next_message  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_message)  #252 (line in Coconut source)


__all__ = [  #270 (line in Coconut source)
    "headerVersions",  #271 (line in Coconut source)
    "finishRequest",  #272 (line in Coconut source)
    "finishResponse",  #273 (line in Coconut source)
    "createRequest",  #274 (line in Coconut source)
    "encodeFrame",  #275 (line in Coconut source)
    "encodeMessage",  #276 (line in Coconut source)
    "encodeMessages",  #277 (line in Coconut source)
    "parseFrame",  #278 (line in Coconut source)
    "decodeMessages"]  #279 (line in Coconut source)
