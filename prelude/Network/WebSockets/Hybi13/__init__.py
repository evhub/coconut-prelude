#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf90e512f

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
    return _coconut_tail_call_of(_base64.b64encode)(  #74 (line in Coconut source)
        _hashlib.sha1(key + b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").digest())  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_key)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def finishRequest(request: RequestHead, headers: Headers) -> Response:  #79 (line in Coconut source)
    """
    finishRequest :: RequestHead -> Headers -> Either HandshakeException Response
    -- the server's answer. This raises a MalformedRequest, instead of
    --  returning it.
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(response101)([(_ACCEPT, _hash_key(getRequestHeader(request, _KEY))), *headers], b"")  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishRequest)  #79 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def finishResponse(request: RequestHead, response: ResponseHead) -> Response:  #88 (line in Coconut source)
    """
    finishResponse :: RequestHead -> ResponseHead -> Either HandshakeException Response
    -- checks a server's answer. This raises what's wrong with it, instead of
    --  returning it.
    """  #93 (line in Coconut source)
    if response.responseCode == 400:  #94 (line in Coconut source)
        raise RequestRejected(request, response)  #95 (line in Coconut source)
    if response.responseCode != 101:  #96 (line in Coconut source)
        raise MalformedResponse(response, "Wrong response status or message.")  #97 (line in Coconut source)
    if getResponseHeader(response, _ACCEPT) != _hash_key(  #98 (line in Coconut source)
        getRequestHeader(request, _KEY)):  #99 (line in Coconut source)
        raise MalformedResponse(response, "Challenge and response hashes do not match.")  #101 (line in Coconut source)
    return _coconut_tail_call_of(Response)(response, b"")  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishResponse)  #88 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def createRequest(  #105 (line in Coconut source)
    host: bytes,  #106 (line in Coconut source)
    path: bytes,  #107 (line in Coconut source)
    secure: bool,  #108 (line in Coconut source)
    headers: Headers  #109 (line in Coconut source)
    ) -> IO[RequestHead]:  #110 (line in Coconut source)
    """
    createRequest :: ByteString -> ByteString -> Bool -> Headers -> IO RequestHead
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: RequestHead(  #114 (line in Coconut source)
        path, [  #115 (line in Coconut source)
            (mk(b"Host"), host),  #117 (line in Coconut source)
            (mk(b"Connection"), b"Upgrade"),  #118 (line in Coconut source)
            (mk(b"Upgrade"), b"websocket"),  #119 (line in Coconut source)
            (_KEY, _base64.b64encode(_os.urandom(16))),  #120 (line in Coconut source)
            (mk(b"Sec-WebSocket-Version"), headerVersions[0]),  #121 (line in Coconut source)
            *headers],  #122 (line in Coconut source)
        secure))  #124 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createRequest)  #105 (line in Coconut source)


_OPCODES: T.Dict[FrameType, int] = {  #131 (line in Coconut source)
    ContinuationFrame(): 0x0,  #132 (line in Coconut source)
    TextFrame(): 0x1,  #133 (line in Coconut source)
    BinaryFrame(): 0x2,  #134 (line in Coconut source)
    CloseFrame(): 0x8,  #135 (line in Coconut source)
    PingFrame(): 0x9,  #136 (line in Coconut source)
    PongFrame(): 0xa}  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
_FRAME_TYPES: T.Dict[int, FrameType] = {opcode: tp for tp, opcode in _OPCODES.items()}  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _length_bytes(masked: int, size: int) -> bytes:  #142 (line in Coconut source)
        """A payload's length, given the bit that says whether it's masked."""  #142 (line in Coconut source)

        if size < 126:  #145 (line in Coconut source)
            return _struct.pack("!B", masked | size)  #145 (line in Coconut source)
        if size < 0x10000:  #146 (line in Coconut source)
            return _struct.pack("!BH", masked | 126, size)  #146 (line in Coconut source)
        return _struct.pack("!BQ", masked | 127, size)  #147 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('0 masked, size', {"masked": 'int', "size": 'int', "return": 'bytes'})  #142 (line in Coconut source)
    def _length_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """A payload's length, given the bit that says whether it's masked."""  #142 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("masked" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("masked")  #145 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #145 (line in Coconut source)
                _coconut_match_set_name_masked = _coconut_match_temp_0  #145 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_1  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                masked = _coconut_match_set_name_masked  #145 (line in Coconut source)
                size = _coconut_match_set_name_size  #145 (line in Coconut source)
                if size < 126:  #145 (line in Coconut source)

                    return _coconut_tail_call_of(_struct.pack)("!B", masked | size)  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut_match_check_0 = False  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("masked" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("masked")  #146 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #146 (line in Coconut source)
                _coconut_match_set_name_masked = _coconut_match_temp_2  #146 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_3  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                masked = _coconut_match_set_name_masked  #146 (line in Coconut source)
                size = _coconut_match_set_name_size  #146 (line in Coconut source)
                if size < 0x10000:  #146 (line in Coconut source)

                    return _coconut_tail_call_of(_struct.pack)("!BH", masked | 126, size)  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_0 = False  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("masked" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("masked")  #147 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #147 (line in Coconut source)
                _coconut_match_set_name_masked = _coconut_match_temp_4  #147 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_5  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                masked = _coconut_match_set_name_masked  #147 (line in Coconut source)
                size = _coconut_match_set_name_size  #147 (line in Coconut source)

                return _coconut_tail_call_of(_struct.pack)("!BQ", masked | 127, size)  #147 (line in Coconut source)



        if _coconut_match_check_0 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _length_bytes', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




def encodeFrame(mask: Maybe[bytes], frame: Frame) -> bytes:  #150 (line in Coconut source)
    """
    encodeFrame :: Maybe Mask -> Frame -> Builder
    -- the four bytes of a mask, if there's one, are what the payload is xored with
    """  #154 (line in Coconut source)
    _coconut_where_opcode_0 = _OPCODES[frame.frameType]  #166 (line in Coconut source)
    # (a control frame can't be longer than this)
    _coconut_where_payload_0 = frame.framePayload[:125] if _coconut_where_opcode_0 >= 0x8 else frame.framePayload  #168 (line in Coconut source)


    return (  #155 (line in Coconut source)
        bytes([  #156 (line in Coconut source)
            (0x80 if frame.frameFin else 0) | (0x40 if frame.frameRsv1 else 0)  #157 (line in Coconut source)
            | (0x20 if frame.frameRsv2 else 0) | (  #158 (line in Coconut source)
                0x10 if frame.frameRsv3 else 0  #159 (line in Coconut source)
            ) | _coconut_where_opcode_0,])  #160 (line in Coconut source)
        + _length_bytes(maybe(0, const(0x80), mask), len(_coconut_where_payload_0))  #162 (line in Coconut source)
        + maybe(b"", ident, mask)  #163 (line in Coconut source)
        + maskPayload(mask, _coconut_where_payload_0))  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFrame)  #150 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _frame_of(message: Message) -> Frame:  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(Data, 4)[0] or Data) and _coconut.isinstance(message, _coconut.unhandled_data_type(Control, 1)[0] or Control):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            elif _coconut.isinstance(message, _coconut.unhandled_data_type(Data, 4)[0] or Data):  #171 (line in Coconut source)
                _coconut.match_unhandled(message)  #171 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Text, 2)[0] or Text) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Binary, 1)[0] or Binary):  #171 (line in Coconut source)
                    pass  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #171 (line in Coconut source)
            elif _coconut.isinstance(message, _coconut.unhandled_data_type(Control, 1)[0] or Control):  #171 (line in Coconut source)
                _coconut.match_unhandled(message)  #171 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Close, 2)[0] or Close) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Ping, 1)[0] or Ping) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Pong, 1)[0] or Pong):  #171 (line in Coconut source)
                    pass  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(message)  #171 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Text, 'Text', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #173 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Text)  #173 (line in Coconut source)
            _coconut_case_payload_0 = _coconut.data_fields_tuple(_coconut.fields_of(Text)(_coconut_case_item_0))[0]  #173 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[1]  #173 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[2]  #173 (line in Coconut source)
            _coconut_case_c_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[3]  #173 (line in Coconut source)
            return Frame(True, _coconut_case_a_0, _coconut_case_b_0, _coconut_case_c_0, TextFrame(), _coconut_case_payload_0)  #173 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #174 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Binary)  #174 (line in Coconut source)
            _coconut_case_payload_1 = _coconut.data_fields_tuple(_coconut.fields_of(Binary)(_coconut_case_item_1))[0]  #174 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[1]  #174 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[2]  #174 (line in Coconut source)
            _coconut_case_c_1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[3]  #174 (line in Coconut source)
            return Frame(True, _coconut_case_a_1, _coconut_case_b_1, _coconut_case_c_1, BinaryFrame(), _coconut_case_payload_1)  #174 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #175 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Close)  #175 (line in Coconut source)
            code = _coconut.data_fields_tuple(_coconut.fields_of(Close)(_coconut_case_item_2))[0]  #175 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Close)(_coconut_case_item_2))[1]  #175 (line in Coconut source)
            return _control_frame(  #175 (line in Coconut source)
                CloseFrame(), _struct.pack("!H", code) + reason)  #176 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Ping)  #178 (line in Coconut source)
            _coconut_case_payload_2 = _coconut.data_fields_tuple(_coconut.fields_of(Ping)(_coconut_case_item_3))[0]  #178 (line in Coconut source)
            return _control_frame(PingFrame(), _coconut_case_payload_2)  #178 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #179 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pong)  #179 (line in Coconut source)
            _coconut_case_payload_3 = _coconut.data_fields_tuple(_coconut.fields_of(Pong)(_coconut_case_item_4))[0]  #179 (line in Coconut source)
            return _control_frame(PongFrame(), _coconut_case_payload_3)  #179 (line in Coconut source)


        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 message', {"message": 'Message', "return": 'Frame'})  #171 (line in Coconut source)
    def _frame_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_7 = _coconut_sentinel  #171 (line in Coconut source)
        if not _coconut_match_check_1:  #173 (line in Coconut source)
            if not TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data))) if _coconut_match_args_len == 1 else False  #173 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data))):  #173 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_8, Data, 'Data', 4)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #173 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_6[0]  #173 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_6[1]  #173 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_6[2]  #173 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_6[3]  #173 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_9, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #173 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Text, 'Text', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #173 (line in Coconut source)
                                    _coconut_match_set_name_payload = _coconut_match_temp_10[0]  #173 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                        _coconut_match_check_1 = True  #173 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #173 (line in Coconut source)
                                    _coconut_match_check_1 = None  #173 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Text, 'Text', 2, ())  #173 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #173 (line in Coconut source)
                            _coconut_match_check_1 = None  #173 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Data, 'Data', 4, ())  #173 (line in Coconut source)
                if _coconut_match_check_1:  #173 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #173 (line in Coconut source)
                    a = _coconut_match_set_name_a  #173 (line in Coconut source)
                    b = _coconut_match_set_name_b  #173 (line in Coconut source)
                    c = _coconut_match_set_name_c  #173 (line in Coconut source)

                    return _coconut_tail_call_of(Frame)(True, a, b, c, TextFrame(), payload)  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data))):  #174 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Data, 'Data', 4) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #174 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #174 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #174 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_12[1]  #174 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_12[2]  #174 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_12[3]  #174 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, Binary if TYPE_CHECKING or _coconut_type(Binary) is _coconut_type else _coconut_checkable(Binary)):  #174 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #174 (line in Coconut source)
                                    _coconut_match_set_name_payload = _coconut_match_temp_14[0]  #174 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                        _coconut_match_check_1 = True  #174 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #174 (line in Coconut source)
                                    _coconut_match_check_1 = None  #174 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_13, Binary, 'Binary', 1, ())  #174 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #174 (line in Coconut source)
                            _coconut_match_check_1 = None  #174 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, Data, 'Data', 4, ())  #174 (line in Coconut source)
                if _coconut_match_check_1:  #174 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #174 (line in Coconut source)
                    a = _coconut_match_set_name_a  #174 (line in Coconut source)
                    b = _coconut_match_set_name_b  #174 (line in Coconut source)
                    c = _coconut_match_set_name_c  #174 (line in Coconut source)

                    return _coconut_tail_call_of(Frame)(True, a, b, c, BinaryFrame(), payload)  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            if not TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control))) if _coconut_match_args_len == 1 else False  #175 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #175 (line in Coconut source)
                if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #175 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control))):  #175 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_15, Control, 'Control', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #175 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_7[0]  #175 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_16, Close if TYPE_CHECKING or _coconut_type(Close) is _coconut_type else _coconut_checkable(Close)):  #175 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Close, 'Close', 2)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                                if _coconut_match_temp_17 is not None:  #175 (line in Coconut source)
                                    _coconut_match_set_name_code = _coconut_match_temp_17[0]  #175 (line in Coconut source)
                                    _coconut_match_set_name_reason = _coconut_match_temp_17[1]  #175 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                                        _coconut_match_check_1 = True  #175 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #175 (line in Coconut source)
                                    _coconut_match_check_1 = None  #175 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_16, Close, 'Close', 2, ())  #175 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #175 (line in Coconut source)
                            _coconut_match_check_1 = None  #175 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Control, 'Control', 1, ())  #175 (line in Coconut source)
                if _coconut_match_check_1:  #175 (line in Coconut source)
                    code = _coconut_match_set_name_code  #175 (line in Coconut source)
                    reason = _coconut_match_set_name_reason  #175 (line in Coconut source)

                    return _coconut_tail_call_of(_control_frame)(  #175 (line in Coconut source)
                        CloseFrame(), _struct.pack("!H", code) + reason)  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #178 (line in Coconut source)
                if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control))):  #178 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Control, 'Control', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #178 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #178 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #178 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Ping if TYPE_CHECKING or _coconut_type(Ping) is _coconut_type else _coconut_checkable(Ping)):  #178 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #178 (line in Coconut source)
                                    _coconut_match_set_name_payload = _coconut_match_temp_21[0]  #178 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                        _coconut_match_check_1 = True  #178 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #178 (line in Coconut source)
                                    _coconut_match_check_1 = None  #178 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_20, Ping, 'Ping', 1, ())  #178 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #178 (line in Coconut source)
                            _coconut_match_check_1 = None  #178 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Control, 'Control', 1, ())  #178 (line in Coconut source)
                if _coconut_match_check_1:  #178 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #178 (line in Coconut source)

                    return _coconut_tail_call_of(_control_frame)(PingFrame(), payload)  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control))):  #179 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Control, 'Control', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #179 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #179 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Pong if TYPE_CHECKING or _coconut_type(Pong) is _coconut_type else _coconut_checkable(Pong)):  #179 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #179 (line in Coconut source)
                                    _coconut_match_set_name_payload = _coconut_match_temp_25[0]  #179 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                        _coconut_match_check_1 = True  #179 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #179 (line in Coconut source)
                                    _coconut_match_check_1 = None  #179 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_24, Pong, 'Pong', 1, ())  #179 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #179 (line in Coconut source)
                            _coconut_match_check_1 = None  #179 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_22, Control, 'Control', 1, ())  #179 (line in Coconut source)
                if _coconut_match_check_1:  #179 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #179 (line in Coconut source)

                    return _coconut_tail_call_of(_control_frame)(PongFrame(), payload)  #179 (line in Coconut source)



        if not _coconut_match_check_1:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _frame_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #171 (line in Coconut source)




@_coconut_tco  #182 (line in Coconut source)
def _control_frame(tp: FrameType, payload: bytes) -> Frame:  #182 (line in Coconut source)
    return _coconut_tail_call_of(Frame)(  #182 (line in Coconut source)
        True, False, False, False, tp, payload)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_control_frame)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def encodeMessage(side: ConnectionType, message: Message) -> bytes:  #187 (line in Coconut source)
    """
    encodeMessage :: RandomGen g => ConnectionType -> g -> Message -> (g, Builder)
    -- what a client sends is masked, with random numbers from the system
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(encodeFrame)(  #192 (line in Coconut source)
        Just(randomMask()) if side == ClientConnection() else nothing, _frame_of(message))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeMessage)  #187 (line in Coconut source)


def encodeMessages(side: ConnectionType, stream: Stream) -> _coconut.typing.Callable[[_coconut.typing.Sequence[Message]], IO[Unit]]:  #197 (line in Coconut source)
    """
    encodeMessages :: ConnectionType -> Stream -> IO ([Message] -> IO ())
    """  #200 (line in Coconut source)
    return lambda messages: write(stream, b"".join(map(_coconut_partial(encodeMessage, side), messages)))  #201 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeMessages)  #197 (line in Coconut source)


def _exactly(stream: Stream, size: int) -> bytes:  #207 (line in Coconut source)
    """
    The next bytes, or fewer at the end. They're read in pieces, so that
    someone who only says that a lot is coming doesn't take up any memory.
    """  #211 (line in Coconut source)

    def piece(left: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #213 (line in Coconut source)
        read = stream.reader.read(min(left, 65536)) if left else b""  #214 (line in Coconut source)
        return (read, left - len(read)) if read else None  #215 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(piece, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #213 (line in Coconut source)


    return b"".join(unfold(piece, size))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #207 (line in Coconut source)


def _expect(stream: Stream, size: int) -> bytes:  #220 (line in Coconut source)
    found = _exactly(stream, size)  #221 (line in Coconut source)
    if len(found) < size:  #222 (line in Coconut source)
        raise ParseException("the connection ended in the middle of a frame")  #223 (line in Coconut source)
    return found  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def parseFrame(limit: SizeLimit, stream: Stream) -> Maybe[Frame]:  #227 (line in Coconut source)
    """
    parseFrame :: SizeLimit -> Get Frame
    -- reads one from a stream, unless it has ended
    """  #231 (line in Coconut source)
    start = _exactly(stream, 1)  #232 (line in Coconut source)
    if not start:  #233 (line in Coconut source)
        return nothing  #234 (line in Coconut source)
    second = _expect(stream, 1)[0]  #235 (line in Coconut source)
    fin, opcode = bool(start[0] & 0x80), start[0] & 0x0f  #236 (line in Coconut source)
    size = _payload_size(stream, second & 0x7f)  #237 (line in Coconut source)
    if not atMostSizeLimit(size, limit):  #238 (line in Coconut source)
        raise ParseException(f"Frame of size {size} exceeded limit")  #239 (line in Coconut source)
    if opcode not in _FRAME_TYPES:  #240 (line in Coconut source)
        raise ParseException(f"Unknown opcode: {opcode}")  #241 (line in Coconut source)
    if opcode >= 0x8 and not fin:  #242 (line in Coconut source)
        raise ParseException("Control Frames must not be fragmented!")  #243 (line in Coconut source)
    if opcode >= 0x8 and size > 125:  #244 (line in Coconut source)
        raise ParseException("Control Frames must not carry payload > 125 bytes!")  #245 (line in Coconut source)
    mask = Just(_expect(stream, 4)) if second & 0x80 else nothing  #246 (line in Coconut source)
    payload = maskPayload(mask, _expect(stream, size))  #247 (line in Coconut source)
    rsv1, rsv2, rsv3 = (bool(start[0] & bit) for bit in (0x40, 0x20, 0x10))  #248 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Frame(fin, rsv1, rsv2, rsv3, _FRAME_TYPES[opcode], payload))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFrame)  #227 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _payload_size(stream: Stream, short: int) -> int:  #252 (line in Coconut source)

        if short == 126:  #254 (line in Coconut source)
            return int.from_bytes(_expect(stream, 2), "big")  #254 (line in Coconut source)
        if short == 127:  #255 (line in Coconut source)
            return int.from_bytes(_expect(stream, 8), "big")  #255 (line in Coconut source)
        return short  #256 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('0 stream, short', {"stream": 'Stream', "short": 'int', "return": 'int'})  #252 (line in Coconut source)
    def _payload_size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_2:  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stream" not in _coconut_match_kwargs):  #254 (line in Coconut source)
                if _coconut_match_args[1] == 126:  #254 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_args[0]  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_2 = True  #254 (line in Coconut source)
            if _coconut_match_check_2:  #254 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #254 (line in Coconut source)

                return _coconut_tail_call_of(int.from_bytes)(_expect(stream, 2), "big")  #254 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stream" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                if _coconut_match_args[1] == 127:  #255 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_args[0]  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #255 (line in Coconut source)

                return _coconut_tail_call_of(int.from_bytes)(_expect(stream, 8), "big")  #255 (line in Coconut source)

        if not _coconut_match_check_2:  #256 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("short" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("short")  #256 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_temp_26  #256 (line in Coconut source)
                if not _coconut_match_kwargs:  #256 (line in Coconut source)
                    _coconut_match_check_2 = True  #256 (line in Coconut source)
            if _coconut_match_check_2:  #256 (line in Coconut source)
                short = _coconut_match_set_name_short  #256 (line in Coconut source)

                return short  #256 (line in Coconut source)



        if _coconut_match_check_2 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _payload_size', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




@_coconut_tco  #259 (line in Coconut source)
def decodeMessages(  #259 (line in Coconut source)
    frame_limit: SizeLimit,  #260 (line in Coconut source)
    message_limit: SizeLimit,  #261 (line in Coconut source)
    stream: Stream  #262 (line in Coconut source)
    ) -> IO[IO[Maybe[Message]]]:  #263 (line in Coconut source)
    """
    decodeMessages :: SizeLimit -> SizeLimit -> Stream -> IO (IO (Maybe Message))
    -- an action that reads the next message, or gives Nothing at the end
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(emptyDemultiplexState), (lambda state: (  #268 (line in Coconut source)
        IO.__pure__(IO(lambda: _next_message(frame_limit, message_limit, stream, state))))))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeMessages)  #259 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _next_message(  #273 (line in Coconut source)
    frame_limit: SizeLimit,  #274 (line in Coconut source)
    message_limit: SizeLimit,  #275 (line in Coconut source)
    stream: Stream,  #276 (line in Coconut source)
    state: IORef[T.Any]  #277 (line in Coconut source)
    ) -> Maybe[Message]:  #278 (line in Coconut source)
    while True:  #273 (line in Coconut source)
        _coconut_case_match_to_0 = parseFrame(frame_limit, stream)  #279 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #280 (line in Coconut source)
            _coconut_match_set_name_frame = _coconut.unmatched  #280 (line in Coconut source)
            frame = _coconut.unmatched  #280 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #280 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #280 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_match_temp_27[0]  #280 (line in Coconut source)
                _coconut_case_match_check_0 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_0:  #280 (line in Coconut source)
            frame = _coconut_match_set_name_frame  #280 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
            result, new = demultiplex(message_limit, unIO(readIORef(state)), frame)  #281 (line in Coconut source)
            unIO(writeIORef(state, new))  #282 (line in Coconut source)
            _coconut_case_match_to_1 = result  #283 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #284 (line in Coconut source)
                _coconut_match_set_name_message = _coconut.unmatched  #284 (line in Coconut source)
                message = _coconut.unmatched  #284 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, DemultiplexSuccess if TYPE_CHECKING or _coconut_type(DemultiplexSuccess) is _coconut_type else _coconut_checkable(DemultiplexSuccess)):  #284 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_1, DemultiplexSuccess, 'DemultiplexSuccess', 1)  # type: _coconut_matched_fields  #284 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #284 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_28[0]  #284 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_case_match_check_1:  #284 (line in Coconut source)
                message = _coconut_match_set_name_message  #284 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #284 (line in Coconut source)
                return _coconut_tail_call_of(Just)(message)  #285 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #286 (line in Coconut source)
                if TYPE_CHECKING:  #286 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #286 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #286 (line in Coconut source)
                    err = _coconut.unmatched  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, DemultiplexError if TYPE_CHECKING or _coconut_type(DemultiplexError) is _coconut_type else _coconut_checkable(DemultiplexError)):  #286 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, DemultiplexError, 'DemultiplexError', 1)  # type: _coconut_matched_fields  #286 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_29[0]  #286 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #286 (line in Coconut source)
                if _coconut_case_match_check_1:  #286 (line in Coconut source)
                    err = _coconut_match_set_name_err  #286 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #286 (line in Coconut source)
                    raise err  #287 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #288 (line in Coconut source)
                if TYPE_CHECKING:  #288 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, DemultiplexContinue if TYPE_CHECKING or _coconut_type(DemultiplexContinue) is _coconut_type else _coconut_checkable(DemultiplexContinue)):  #288 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_1, DemultiplexContinue, 'DemultiplexContinue', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #288 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #288 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #288 (line in Coconut source)
                    try:  #289 (line in Coconut source)
                        _coconut_tre_check_0 = _next_message is _coconut_recursive_func_0  #289 (line in Coconut source)
                    except _coconut.NameError:  #289 (line in Coconut source)
                        _coconut_tre_check_0 = False  #289 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #289 (line in Coconut source)
                        continue  #289 (line in Coconut source)
                    else:  #289 (line in Coconut source)
                        return _coconut_tail_call_of(_next_message)(frame_limit, message_limit, stream, state)  #289 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #283 (line in Coconut source)
                if TYPE_CHECKING:  #283 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #283 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DemultiplexSuccess, 1)[0] or DemultiplexSuccess) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DemultiplexError, 1)[0] or DemultiplexError) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(DemultiplexContinue, 0)[0] or DemultiplexContinue):  #283 (line in Coconut source)
                        _coconut.match_already_handled()  #283 (line in Coconut source)
                    else:  #283 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #283 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #283 (line in Coconut source)
                    assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(DemultiplexSuccess, 1)[0] or DemultiplexSuccess, _coconut.unhandled_data_type(DemultiplexError, 1)[0] or DemultiplexError, _coconut.unhandled_data_type(DemultiplexContinue, 0)[0] or DemultiplexContinue))  #283 (line in Coconut source)

        else:  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #290 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #290 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #290 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #290 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #290 (line in Coconut source)
                return nothing  #291 (line in Coconut source)


            if _coconut_case_match_check_0 is False:  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #279 (line in Coconut source)
                        _coconut.match_already_handled()  #279 (line in Coconut source)
                    else:  #279 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #279 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #279 (line in Coconut source)
        return None  #273 (line in Coconut source)
_coconut_recursive_func_0 = _next_message  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_message)  #273 (line in Coconut source)


__all__ = [  #294 (line in Coconut source)
    "headerVersions",  #295 (line in Coconut source)
    "finishRequest",  #296 (line in Coconut source)
    "finishResponse",  #297 (line in Coconut source)
    "createRequest",  #298 (line in Coconut source)
    "encodeFrame",  #299 (line in Coconut source)
    "encodeMessage",  #300 (line in Coconut source)
    "encodeMessages",  #301 (line in Coconut source)
    "parseFrame",  #302 (line in Coconut source)
    "decodeMessages"]  #303 (line in Coconut source)
