#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf5d3abc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Types: errors, settings, and how to read and write.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #20 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #20 (line in Coconut source)
from prelude.Control.Exception import try_  #21 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #22 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #22 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #22 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #22 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #22 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #22 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #23 (line in Coconut source)
from prelude.Network.Control.Flow import defaultMaxStreamData  #24 (line in Coconut source)
from prelude.Network.Control.Flow import defaultMaxStreams  #24 (line in Coconut source)
from prelude.Network.HPACK.Table import defaultDynamicTableSize  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import PositionReadMaker  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import defaultPositionReadMaker  #27 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ErrorCode  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FlowControlError  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ProtocolError  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RefusedStream  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsEnablePush  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsInitialWindowSize  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsKey  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsList  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsMaxConcurrentStreams  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsMaxFrameSize  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsMaxHeaderListSize  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsTokenHeaderTableSize  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamId  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import WindowSize  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import defaultPayloadLength  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import defaultWindowSize  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import maxPayloadLength  #31 (line in Coconut source)
from prelude.Network.HTTP2.Frame import maxWindowSize  #31 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvWith  #51 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllWith  #51 (line in Coconut source)
from prelude.Network.Socket.Syscall import getPeerName  #52 (line in Coconut source)
from prelude.Network.Socket.Syscall import getSocketName  #52 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #53 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet  #53 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #53 (line in Coconut source)


#: type ReasonPhrase = ShortByteString
if TYPE_CHECKING:  #57 (line in Coconut source)
    ReasonPhrase = _coconut.TypeAliasType("ReasonPhrase", 'bytes')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    ReasonPhrase = _coconut_type_alias('ReasonPhrase', 'bytes', _coconut.globals())  #57 (line in Coconut source)



class HTTP2Error(Exception):  #60 (line in Coconut source)
    """
    data HTTP2Error = ConnectionIsClosed
                    | ConnectionIsTimeout
                    | ConnectionIsReset
                    | RequestIsUnprocessed (Maybe StreamId)
                    | ConnectionErrorIsReceived ErrorCode StreamId ReasonPhrase
                    | ConnectionErrorIsSent ErrorCode StreamId ReasonPhrase
                    | StreamErrorIsReceived ErrorCode StreamId
                    | StreamErrorIsSent ErrorCode StreamId ReasonPhrase
                    | BadThingHappen SomeException
    -- an exception
    """  #72 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #74 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(HTTP2Error, other).args)  #75 (line in Coconut source)


    def __hash__(self) -> int:  #78 (line in Coconut source)
        return hash((type(self), self.args))  #78 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #78 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

class ConnectionIsClosed(HTTP2Error):  #81 (line in Coconut source)
    """ConnectionIsClosed :: HTTP2Error -- as it should be"""  #82 (line in Coconut source)


class ConnectionIsTimeout(HTTP2Error):  #85 (line in Coconut source)
    """ConnectionIsTimeout :: HTTP2Error -- the other side is gone, or doesn't send what it should"""  #86 (line in Coconut source)


class ConnectionIsReset(HTTP2Error):  #89 (line in Coconut source)
    """ConnectionIsReset :: HTTP2Error -- by the other side, or the network"""  #90 (line in Coconut source)


class RequestIsUnprocessed(HTTP2Error):  #93 (line in Coconut source)
    """
    RequestIsUnprocessed :: Maybe StreamId -> HTTP2Error
    -- by a server that's going away, so it can be sent again
    """  #97 (line in Coconut source)
    __match_args__ = ("streamId",)  #98 (line in Coconut source)

    def __init__(self, streamId: Maybe[StreamId]):  #100 (line in Coconut source)
        super().__init__(streamId)  #101 (line in Coconut source)
        self.streamId = streamId  # NOQA (an exception is a class)  #102 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception is a class)  #102 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception is a class)  #102 (line in Coconut source)

class _WithReason(HTTP2Error):  #105 (line in Coconut source)
    __match_args__ = ("code", "streamId", "reason")  #106 (line in Coconut source)

    def __init__(self, code: ErrorCode, streamId: StreamId, reason: ReasonPhrase):  #108 (line in Coconut source)
        super().__init__(code, streamId, reason)  #109 (line in Coconut source)
        self.code = code  # NOQA (an exception is a class)  #110 (line in Coconut source)
        self.streamId = streamId  # NOQA (an exception is a class)  #111 (line in Coconut source)
        self.reason = reason  # NOQA (an exception is a class)  #112 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception is a class)  #112 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception is a class)  #112 (line in Coconut source)

class ConnectionErrorIsReceived(_WithReason):  #115 (line in Coconut source)
    """ConnectionErrorIsReceived :: ErrorCode -> StreamId -> ReasonPhrase -> HTTP2Error"""  #116 (line in Coconut source)


class ConnectionErrorIsSent(_WithReason):  #119 (line in Coconut source)
    """ConnectionErrorIsSent :: ErrorCode -> StreamId -> ReasonPhrase -> HTTP2Error"""  #120 (line in Coconut source)


class StreamErrorIsSent(_WithReason):  #123 (line in Coconut source)
    """StreamErrorIsSent :: ErrorCode -> StreamId -> ReasonPhrase -> HTTP2Error"""  #124 (line in Coconut source)


class StreamErrorIsReceived(HTTP2Error):  #127 (line in Coconut source)
    """StreamErrorIsReceived :: ErrorCode -> StreamId -> HTTP2Error"""  #128 (line in Coconut source)
    __match_args__ = ("code", "streamId")  #129 (line in Coconut source)

    def __init__(self, code: ErrorCode, streamId: StreamId):  #131 (line in Coconut source)
        super().__init__(code, streamId)  #132 (line in Coconut source)
        self.code = code  # NOQA (an exception is a class)  #133 (line in Coconut source)
        self.streamId = streamId  # NOQA (an exception is a class)  #134 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception is a class)  #134 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception is a class)  #134 (line in Coconut source)

class BadThingHappen(HTTP2Error):  #137 (line in Coconut source)
    """BadThingHappen :: SomeException -> HTTP2Error"""  #138 (line in Coconut source)
    __match_args__ = ("error",)  #139 (line in Coconut source)

    def __init__(self, error: BaseException):  #141 (line in Coconut source)
        super().__init__(error)  #142 (line in Coconut source)
        self.error = error  # NOQA (an exception is a class)  #143 (line in Coconut source)
        self.__cause__ = error  # NOQA (as above)  #144 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (as above)  #144 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (as above)  #144 (line in Coconut source)

if TYPE_CHECKING:  #147 (line in Coconut source)
    def isRetryable(err: BaseException) -> bool:  #147 (line in Coconut source)
        """
    isRetryable :: HTTP2Error -> Bool
    -- whether the other side didn't do anything about the request
    """  #147 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, RequestIsUnprocessed, 'RequestIsUnprocessed', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, StreamErrorIsReceived, 'StreamErrorIsReceived', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        if _coconut.isinstance(err, RequestIsUnprocessed):  #153 (line in Coconut source)
            return True  #153 (line in Coconut source)
        if _coconut.isinstance(err, StreamErrorIsReceived) and _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(StreamErrorIsReceived)(err))[0]  #154 (line in Coconut source)
            return True  #154 (line in Coconut source)
        return False  #155 (line in Coconut source)


# Settings:


else:  #147 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'BaseException', "return": 'bool'})  #147 (line in Coconut source)
    def isRetryable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """
    isRetryable :: HTTP2Error -> Bool
    -- whether the other side didn't do anything about the request
    """  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, RequestIsUnprocessed):  #153 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, RequestIsUnprocessed, 'RequestIsUnprocessed', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #153 (line in Coconut source)
                        _coconut_match_check_0 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, RequestIsUnprocessed, 'RequestIsUnprocessed', 1, ())  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)

                return True  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, StreamErrorIsReceived):  #154 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, StreamErrorIsReceived, 'StreamErrorIsReceived', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == RefusedStream):  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, StreamErrorIsReceived, 'StreamErrorIsReceived', 2, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)

                return True  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)

                return False  #155 (line in Coconut source)






        if not _coconut_match_check_0:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isRetryable', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #147 (line in Coconut source)




class Settings(_coconut.NamedTuple("Settings", [("headerTableSize", 'int'), ("enablePush", 'bool'), ("maxConcurrentStreams", 'Maybe[int]'), ("initialWindowSize", 'WindowSize'), ("maxFrameSize", 'int'), ("maxHeaderListSize", 'Maybe[int]'), ("pingRateLimit", 'int'), ("emptyFrameRateLimit", 'int'), ("settingsRateLimit", 'int'), ("rstRateLimit", 'int'), ("rstBurstLimit", 'int')])):  #161 (line in Coconut source)
    """
    data Settings = Settings {
        headerTableSize :: Int,
        enablePush :: Bool,
        maxConcurrentStreams :: Maybe Int,
        initialWindowSize :: WindowSize,
        maxFrameSize :: Int,
        maxHeaderListSize :: Maybe Int,
        -- the rest isn't told to the other side: how many frames of a kind it
        --  may send in a second, before the connection is closed
        pingRateLimit :: Int,
        emptyFrameRateLimit :: Int,
        settingsRateLimit :: Int,
        rstRateLimit :: Int,    -- and this many
        rstBurstLimit :: Int    --  at once
    }
    """  #190 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('headerTableSize', 'enablePush', 'maxConcurrentStreams', 'initialWindowSize', 'maxFrameSize', 'maxHeaderListSize', 'pingRateLimit', 'emptyFrameRateLimit', 'settingsRateLimit', 'rstRateLimit', 'rstBurstLimit')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        headerTableSize: int  #161 (line in Coconut source)
        enablePush: bool  #161 (line in Coconut source)
        maxConcurrentStreams: Maybe[int]  #161 (line in Coconut source)
        initialWindowSize: WindowSize  #161 (line in Coconut source)
        maxFrameSize: int  #161 (line in Coconut source)
        maxHeaderListSize: Maybe[int]  #161 (line in Coconut source)
        pingRateLimit: int  #161 (line in Coconut source)
        emptyFrameRateLimit: int  #161 (line in Coconut source)
        settingsRateLimit: int  #161 (line in Coconut source)
        rstRateLimit: int  #161 (line in Coconut source)
        rstBurstLimit: int  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headerTableSize, enablePush, maxConcurrentStreams, initialWindowSize, maxFrameSize, maxHeaderListSize, pingRateLimit, emptyFrameRateLimit, settingsRateLimit, rstRateLimit, rstBurstLimit,) = _coconut.data_field_getters(11)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    def __new__(cls,  #161 (line in Coconut source)
        headerTableSize: int=defaultDynamicTableSize,  #162 (line in Coconut source)
        enablePush: bool=True,  #163 (line in Coconut source)
        maxConcurrentStreams: Maybe[int]=Just(defaultMaxStreams),  #164 (line in Coconut source)
        initialWindowSize: WindowSize=defaultMaxStreamData,  #165 (line in Coconut source)
        maxFrameSize: int=defaultPayloadLength,  #166 (line in Coconut source)
        maxHeaderListSize: Maybe[int]=Just(64 * 1024),  #167 (line in Coconut source)
        pingRateLimit: int=10,  #168 (line in Coconut source)
        emptyFrameRateLimit: int=4,  #169 (line in Coconut source)
        settingsRateLimit: int=4,  #170 (line in Coconut source)
        rstRateLimit: int=33,  #171 (line in Coconut source)
        rstBurstLimit: int=100):  #172 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (headerTableSize, enablePush, maxConcurrentStreams, initialWindowSize, maxFrameSize, maxHeaderListSize, pingRateLimit, emptyFrameRateLimit, settingsRateLimit, rstRateLimit, rstBurstLimit))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #161 (line in Coconut source)
        _field_defaults = {"headerTableSize": __new__.__defaults__[0], "enablePush": __new__.__defaults__[1], "maxConcurrentStreams": __new__.__defaults__[2], "initialWindowSize": __new__.__defaults__[3], "maxFrameSize": __new__.__defaults__[4], "maxHeaderListSize": __new__.__defaults__[5], "pingRateLimit": __new__.__defaults__[6], "emptyFrameRateLimit": __new__.__defaults__[7], "settingsRateLimit": __new__.__defaults__[8], "rstRateLimit": __new__.__defaults__[9], "rstBurstLimit": __new__.__defaults__[10]}  #161 (line in Coconut source)
    __record_syntax__ = True  #191 (line in Coconut source)


    #: defaultSettings :: Settings
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headerTableSize', 'enablePush', 'maxConcurrentStreams', 'initialWindowSize', 'maxFrameSize', 'maxHeaderListSize', 'pingRateLimit', 'emptyFrameRateLimit', 'settingsRateLimit', 'rstRateLimit', 'rstBurstLimit'))  #191 (line in Coconut source)

defaultSettings: Settings = Settings()  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)

#: baseSettings :: Settings
#: -- which a side goes by as long as the other doesn't say anything else
baseSettings: Settings = Settings(  #199 (line in Coconut source)
    maxConcurrentStreams=nothing,  #200 (line in Coconut source)
    initialWindowSize=defaultWindowSize,  #201 (line in Coconut source)
    maxHeaderListSize=nothing)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def headerListSizeLimit(settings: Settings) -> int:  #206 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(  #206 (line in Coconut source)
        64 * 1024, settings.maxHeaderListSize)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerListSizeLimit)  #206 (line in Coconut source)


_FIELDS = {  #211 (line in Coconut source)
    SettingsTokenHeaderTableSize: ("headerTableSize", ident),  #212 (line in Coconut source)
    SettingsEnablePush: ("enablePush", (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))),  #213 (line in Coconut source)
    SettingsMaxConcurrentStreams: ("maxConcurrentStreams", Just),  #214 (line in Coconut source)
    SettingsInitialWindowSize: ("initialWindowSize", ident),  #215 (line in Coconut source)
    SettingsMaxFrameSize: ("maxFrameSize", ident),  #216 (line in Coconut source)
    SettingsMaxHeaderListSize: ("maxHeaderListSize", Just)}  #217 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _with_setting(settings: Settings, setting: (_coconut.typing.Tuple[SettingsKey, int])) -> Settings:  #221 (line in Coconut source)
    key, value = setting  #222 (line in Coconut source)
    if key not in _FIELDS:  #223 (line in Coconut source)
        return settings  #224 (line in Coconut source)
    name, convert = _FIELDS[key]  #225 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(**{name: convert(value)})  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_setting)  #221 (line in Coconut source)


def fromSettingsList(settings: Settings, changes: SettingsList) -> Settings:  #229 (line in Coconut source)
    """
    fromSettingsList :: Settings -> SettingsList -> Settings
    """  #232 (line in Coconut source)
    return reduce(_with_setting, changes, settings)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSettingsList)  #229 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    def _number(value: T.Any) -> int:  #236 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #238 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #238 (line in Coconut source)
            return n  #238 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #239 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #239 (line in Coconut source)
            raise ValueError("a limit can't be taken back")  #240 (line in Coconut source)
        return int(value)  #241 (line in Coconut source)


else:  #236 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'T.Any', "return": 'int'})  #236 (line in Coconut source)
    def _number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_1:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #238 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #238 (line in Coconut source)
                        _coconut_match_check_1 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                n = _coconut_match_set_name_n  #238 (line in Coconut source)

                return n  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #239 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)

                raise ValueError("a limit can't be taken back")  #240 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #241 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_8  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                value = _coconut_match_set_name_value  #241 (line in Coconut source)

                return int(value)  #241 (line in Coconut source)



        if not _coconut_match_check_1:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #236 (line in Coconut source)




def toSettingsList(settings: Settings, before: Settings) -> SettingsList:  #244 (line in Coconut source)
    """
    toSettingsList :: Settings -> Settings -> SettingsList
    -- what's different from before
    """  #248 (line in Coconut source)
    return [  #249 (line in Coconut source)
        (key, _number(getattr(settings, name)))  #250 (line in Coconut source)
        for key, (name, _) in _FIELDS.items()  #251 (line in Coconut source)
        if getattr(settings, name) != getattr(before, name)]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSettingsList)  #244 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    def checkSetting(key: SettingsKey, value: int) -> None:  #256 (line in Coconut source)
        """Raises a ConnectionErrorIsSent if there's no such value of a setting."""  #256 (line in Coconut source)

        if _coconut.bool():  #260 (line in Coconut source)
            if value > 1:  #260 (line in Coconut source)
                raise ConnectionErrorIsSent(ProtocolError, 0, b"enable push must be 0 or 1")  #261 (line in Coconut source)

        if _coconut.bool():  #263 (line in Coconut source)
            if value > maxWindowSize:  #263 (line in Coconut source)
                raise ConnectionErrorIsSent(  #264 (line in Coconut source)
                    FlowControlError, 0, b"Window size must be less than or equal to 65535")  #265 (line in Coconut source)

        if _coconut.bool():  #271 (line in Coconut source)
            if not defaultPayloadLength <= value <= maxPayloadLength:  #271 (line in Coconut source)
                raise ConnectionErrorIsSent(  #273 (line in Coconut source)
                    ProtocolError, 0, b"Max frame size must be in between 16384 and 16777215")  #274 (line in Coconut source)

        return None  #277 (line in Coconut source)


# Reading and writing:


else:  #256 (line in Coconut source)
    @_coconut_match_params('1 key, value', {"key": 'SettingsKey', "value": 'int', "return": 'None'})  #256 (line in Coconut source)
    def checkSetting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
        """Raises a ConnectionErrorIsSent if there's no such value of a setting."""  #256 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #256 (line in Coconut source)
        if not _coconut_match_check_2:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                if _coconut_match_args[0] == SettingsEnablePush:  #260 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #260 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_9  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_2 = True  #260 (line in Coconut source)
            if _coconut_match_check_2:  #260 (line in Coconut source)
                value = _coconut_match_set_name_value  #260 (line in Coconut source)
                if value > 1:  #260 (line in Coconut source)

                    raise ConnectionErrorIsSent(ProtocolError, 0, b"enable push must be 0 or 1")  #261 (line in Coconut source)

                else:  #260 (line in Coconut source)
                    _coconut_match_check_2 = False  #260 (line in Coconut source)

        if not _coconut_match_check_2:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if _coconut_match_args[0] == SettingsInitialWindowSize:  #263 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #263 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_10  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_2 = True  #263 (line in Coconut source)
            if _coconut_match_check_2:  #263 (line in Coconut source)
                value = _coconut_match_set_name_value  #263 (line in Coconut source)
                if value > maxWindowSize:  #263 (line in Coconut source)

                    raise ConnectionErrorIsSent(  #264 (line in Coconut source)
                        FlowControlError, 0, b"Window size must be less than or equal to 65535")  #265 (line in Coconut source)

                else:  #263 (line in Coconut source)
                    _coconut_match_check_2 = False  #263 (line in Coconut source)

        if not _coconut_match_check_2:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                if _coconut_match_args[0] == SettingsMaxFrameSize:  #268 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #268 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_11  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_2 = True  #268 (line in Coconut source)
            if _coconut_match_check_2:  #268 (line in Coconut source)
                value = _coconut_match_set_name_value  #268 (line in Coconut source)
                if not defaultPayloadLength <= value <= maxPayloadLength:  #271 (line in Coconut source)

                    raise ConnectionErrorIsSent(  #273 (line in Coconut source)
                        ProtocolError, 0, b"Max frame size must be in between 16384 and 16777215")  #274 (line in Coconut source)

                else:  #271 (line in Coconut source)
                    _coconut_match_check_2 = False  #268 (line in Coconut source)

        if not _coconut_match_check_2:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 2:  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_2 = True  #277 (line in Coconut source)
            if _coconut_match_check_2:  #277 (line in Coconut source)

                return None  #277 (line in Coconut source)






        if _coconut_match_check_2 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkSetting', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




@_coconut_tco  #283 (line in Coconut source)
def _ignored(_stream: StreamId, _table: TokenHeaderTable) -> IO[Unit]:  #283 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignored)  #283 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("confSendAll", '_coconut.typing.Callable[[bytes], IO[Unit]]'), ("confReadN", '_coconut.typing.Callable[[int], IO[bytes]]'), ("confSendAllWith", 'Maybe[_coconut.typing.Callable[[bytes, STM[T.Any]], IO[Either[T.Any, Unit]]]]'), ("confReadNWith", 'Maybe[_coconut.typing.Callable[[int, STM[T.Any]], IO[Either[T.Any, bytes]]]]'), ("confPositionReadMaker", 'PositionReadMaker'), ("confMySockAddr", 'SockAddr'), ("confPeerSockAddr", 'SockAddr'), ("confOnInformational", '_coconut.typing.Callable[[StreamId, TokenHeaderTable], IO[Unit]]'), ("confTimeout", 'int')])):  #286 (line in Coconut source)
    """
    data Config = Config {
        confSendAll :: ByteString -> IO (),
        confReadN :: Int -> IO ByteString,
            -- as many bytes as asked for, or fewer at the end
        confSendAllWith :: Maybe (ByteString -> STM () -> IO (Either () ())),
        confReadNWith :: Maybe (Int -> STM () -> IO (Either () ByteString)),
            -- those that stop as soon as the STM doesn't retry, if there are any
        confPositionReadMaker :: PositionReadMaker,
        confMySockAddr :: SockAddr,
        confPeerSockAddr :: SockAddr,
        confOnInformational :: StreamId -> TokenHeaderTable -> IO (),
            -- what a client does about responses before the real one
        confTimeout :: Int
            -- in microseconds, or 0 for none
    }
    -- how a connection reads and writes
    """  #314 (line in Coconut source)


    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('confSendAll', 'confReadN', 'confSendAllWith', 'confReadNWith', 'confPositionReadMaker', 'confMySockAddr', 'confPeerSockAddr', 'confOnInformational', 'confTimeout')  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        confSendAll: _coconut.typing.Callable[[bytes], IO[Unit]]  #286 (line in Coconut source)
        confReadN: _coconut.typing.Callable[[int], IO[bytes]]  #286 (line in Coconut source)
        confSendAllWith: Maybe[_coconut.typing.Callable[[bytes, STM[T.Any]], IO[Either[T.Any, Unit]]]]  #286 (line in Coconut source)
        confReadNWith: Maybe[_coconut.typing.Callable[[int, STM[T.Any]], IO[Either[T.Any, bytes]]]]  #286 (line in Coconut source)
        confPositionReadMaker: PositionReadMaker  #286 (line in Coconut source)
        confMySockAddr: SockAddr  #286 (line in Coconut source)
        confPeerSockAddr: SockAddr  #286 (line in Coconut source)
        confOnInformational: _coconut.typing.Callable[[StreamId, TokenHeaderTable], IO[Unit]]  #286 (line in Coconut source)
        confTimeout: int  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confSendAll, confReadN, confSendAllWith, confReadNWith, confPositionReadMaker, confMySockAddr, confPeerSockAddr, confOnInformational, confTimeout,) = _coconut.data_field_getters(9)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
    def __new__(cls,  #286 (line in Coconut source)
        confSendAll: _coconut.typing.Callable[[bytes], IO[Unit]],  #287 (line in Coconut source)
        confReadN: _coconut.typing.Callable[[int], IO[bytes]],  #288 (line in Coconut source)
        confSendAllWith: Maybe[_coconut.typing.Callable[[bytes, STM[T.Any]], IO[Either[T.Any, Unit]]]]=nothing,  #289 (line in Coconut source)
        confReadNWith: Maybe[_coconut.typing.Callable[[int, STM[T.Any]], IO[Either[T.Any, bytes]]]]=nothing,  #290 (line in Coconut source)
        confPositionReadMaker: PositionReadMaker=defaultPositionReadMaker,  #291 (line in Coconut source)
        confMySockAddr: SockAddr=SockAddrInet(0, 0),  #292 (line in Coconut source)
        confPeerSockAddr: SockAddr=SockAddrInet(0, 0),  #293 (line in Coconut source)
        confOnInformational: _coconut.typing.Callable[[StreamId, TokenHeaderTable], IO[Unit]]=_ignored,  #294 (line in Coconut source)
        confTimeout: int=0):  #295 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (confSendAll, confReadN, confSendAllWith, confReadNWith, confPositionReadMaker, confMySockAddr, confPeerSockAddr, confOnInformational, confTimeout))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4], 7: __new__.__defaults__[5], 8: __new__.__defaults__[6]}  #286 (line in Coconut source)
        _field_defaults = {"confSendAllWith": __new__.__defaults__[0], "confReadNWith": __new__.__defaults__[1], "confPositionReadMaker": __new__.__defaults__[2], "confMySockAddr": __new__.__defaults__[3], "confPeerSockAddr": __new__.__defaults__[4], "confOnInformational": __new__.__defaults__[5], "confTimeout": __new__.__defaults__[6]}  #286 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confSendAll', 'confReadN', 'confSendAllWith', 'confReadNWith', 'confPositionReadMaker', 'confMySockAddr', 'confPeerSockAddr', 'confOnInformational', 'confTimeout'))  #286 (line in Coconut source)

class _Reading():  #317 (line in Coconut source)
    """Reads so many bytes at a time from a socket, which gives any number."""  #318 (line in Coconut source)

    def __init__(self, sock: Socket):  #320 (line in Coconut source)
        self.sock = sock  # NOQA (it's a class for what it has left)  #321 (line in Coconut source)
        self.left = b""  # NOQA (as above)  #322 (line in Coconut source)


    @_coconut_tco  #324 (line in Coconut source)
    def read(self, n: int, giveUp: STM[T.Any]) -> Either[T.Any, bytes]:  #324 (line in Coconut source)
        return _coconut_tail_call_of(self._more)(n, [self.left,], len(self.left), giveUp)  #325 (line in Coconut source)


    @_coconut_tco  #328 (line in Coconut source)
    def _more(  #328 (line in Coconut source)
        self,  #329 (line in Coconut source)
        n: int,  #330 (line in Coconut source)
        pieces: T.List[bytes],  #331 (line in Coconut source)
        size: int,  #332 (line in Coconut source)
        giveUp: STM[T.Any]  #333 (line in Coconut source)
        ) -> Either[T.Any, bytes]:  #334 (line in Coconut source)
        while True:  #328 (line in Coconut source)
            if size >= n:  #335 (line in Coconut source)
                return _coconut_tail_call_of(Right)(self._taken(n, b"".join(pieces)))  #336 (line in Coconut source)
            _coconut_case_match_to_0 = unIO(recvWith(self.sock, max(65536, n - size), giveUp))  #337 (line in Coconut source)
            if not TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_sentinel  #338 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #338 (line in Coconut source)
            if not TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #338 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #338 (line in Coconut source)
                if TYPE_CHECKING:  #338 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #338 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #338 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == b""):  #338 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #338 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #338 (line in Coconut source)
                return _coconut_tail_call_of(Right)(self._taken(n, b"".join(pieces)))  #339 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #340 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #340 (line in Coconut source)
                    if TYPE_CHECKING:  #340 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #340 (line in Coconut source)
                        _coconut_match_set_name_piece = _coconut.unmatched  #340 (line in Coconut source)
                        piece = _coconut.unmatched  #340 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #340 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #340 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #340 (line in Coconut source)
                            _coconut_match_set_name_piece = _coconut_match_temp_13[0]  #340 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #340 (line in Coconut source)
                    if _coconut_case_match_check_0:  #340 (line in Coconut source)
                        piece = _coconut_match_set_name_piece  #340 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #340 (line in Coconut source)
                    _coconut_tre_method_0 = self._more  #341 (line in Coconut source)
                    try:  #341 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #341 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #341 (line in Coconut source)
                        _coconut_tre_check_0 = False  #341 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #341 (line in Coconut source)
                        (n, pieces, size, giveUp,) = (n, [*pieces, piece], size + len(piece), giveUp,)  #341 (line in Coconut source)
                        continue  #341 (line in Coconut source)
                    else:  #341 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(n, [*pieces, piece], size + len(piece), giveUp)  #341 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #342 (line in Coconut source)
                if TYPE_CHECKING:  #342 (line in Coconut source)
                    stopped = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #342 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #342 (line in Coconut source)
                stopped = _coconut_case_match_to_0  #342 (line in Coconut source)
                self._taken(0, b"".join(pieces))  #343 (line in Coconut source)
                return stopped  #344 (line in Coconut source)
            return None  #328 (line in Coconut source)
    if not TYPE_CHECKING:  #328 (line in Coconut source)
        global _coconut_recursive_func_0  #328 (line in Coconut source)
        _coconut_recursive_func_0 = _more  #328 (line in Coconut source)


    def _taken(self, n: int, data: bytes) -> bytes:  #346 (line in Coconut source)
        self.left = data[n:]  # NOQA (it's a class for this)  #347 (line in Coconut source)
        return data[:n]  #348 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #348 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def allocSimpleConfig(sock: Socket, bufferSize: int) -> IO[Config]:  #351 (line in Coconut source)
    """
    allocSimpleConfig :: Socket -> BufferSize -> IO Config
    -- (there's no buffer here, whatever size is asked for)
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(allocSimpleConfig_)(sock, bufferSize, 0)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocSimpleConfig)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def allocSimpleConfig_(sock: Socket, _bufferSize: int, timeout: int) -> IO[Config]:  #359 (line in Coconut source)
    """
    allocSimpleConfig' :: Socket -> BufferSize -> Int -> IO Config
    -- with a timeout in microseconds
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: configOf(sock, timeout))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocSimpleConfig_)  #359 (line in Coconut source)


def configOf(sock: Socket, timeout: int) -> Config:  #367 (line in Coconut source)
    _coconut_where_reading_0 = _Reading(sock)  #376 (line in Coconut source)


    return Config(  #367 (line in Coconut source)
        lambda data: sendAllWith(sock, data, _NEVER).__fmap__(lambda _sent: ()),  #368 (line in Coconut source)
        lambda n: IO(lambda: either(const(b""), ident, _coconut_where_reading_0.read(n, _NEVER))),  #369 (line in Coconut source)
        Just(_coconut_partial(sendAllWith, sock)),  #370 (line in Coconut source)
        Just(lambda n, giveUp: IO(lambda: _coconut_where_reading_0.read(n, giveUp))),  #371 (line in Coconut source)
        confMySockAddr=unIO(getSocketName(sock)),  #372 (line in Coconut source)
        confPeerSockAddr=unIO(getPeerName(sock)),  #373 (line in Coconut source)
        confTimeout=timeout)  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(configOf)  #367 (line in Coconut source)


_NEVER: STM[T.Any] = STM.__empty__()  #379 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #379 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def freeSimpleConfig(_config: Config) -> IO[Unit]:  #382 (line in Coconut source)
    """
    freeSimpleConfig :: Config -> IO ()
    -- (which does nothing here)
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeSimpleConfig)  #382 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #390 (line in Coconut source)

def _given_up(action: IO[_coconut_typevar_A_0], giveUp: STM[T.Any]) -> _coconut.typing.Optional[_coconut_typevar_A_0]:  #390 (line in Coconut source)
    """Runs what can't give up in a thread of its own, which can be left behind."""  #391 (line in Coconut source)
    result: TVar[Maybe[Either[BaseException, _coconut_typevar_A_0]]] = TVar(nothing)  #392 (line in Coconut source)
    thread = unIO(forkIO(try_(action, BaseException).__bind__(  #393 (line in Coconut source)
        lambda outcome: atomically(writeTVar(result, Just(outcome))))))  #394 (line in Coconut source)
    _coconut_case_match_to_1 = unIO(atomically((orElse)(_result_of(result), giveUp.__fmap__(const(None)))))  #396 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #397 (line in Coconut source)
    if TYPE_CHECKING:  #397 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #397 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #397 (line in Coconut source)
        _coconut_case_match_check_1 = True  #397 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #397 (line in Coconut source)
        unIO(forkIO(killThread(thread)))  #398 (line in Coconut source)
        return None  #399 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #400 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #400 (line in Coconut source)
            err = _coconut.unmatched  #400 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #400 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #400 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_14[0]  #400 (line in Coconut source)
                _coconut_case_match_check_1 = True  #400 (line in Coconut source)
        if _coconut_case_match_check_1:  #400 (line in Coconut source)
            err = _coconut_match_set_name_err  #400 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #400 (line in Coconut source)
            raise err  #401 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #402 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #402 (line in Coconut source)
            x = _coconut.unmatched  #402 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #402 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #402 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15[0]  #402 (line in Coconut source)
                _coconut_case_match_check_1 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_1:  #402 (line in Coconut source)
            x = _coconut_match_set_name_x  #402 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #402 (line in Coconut source)
            return x  #403 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #396 (line in Coconut source)
            if _coconut_case_match_to_1 is None or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #396 (line in Coconut source)
                _coconut.match_already_handled()  #396 (line in Coconut source)
            else:  #396 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #396 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given_up)  #390 (line in Coconut source)


@do  #406 (line in Coconut source)
@_coconut_lazy_annotated  #407 (line in Coconut source)
async def _result_of(result: TVar[Maybe[T.Any]]) -> STM[T.Any]:  #407 (line in Coconut source)
    outcome = await readTVar(result)  #408 (line in Coconut source)
    return STM.__pure__(outcome.x) if (isinstance)(outcome, Just) else STM.__empty__()  #409 (line in Coconut source)



@_coconut_tco  #412 (line in Coconut source)
def readNGivingUp(config: Config, n: int, giveUp: STM[T.Any]) -> _coconut.typing.Optional[bytes]:  #412 (line in Coconut source)
    """Reads, unless a transaction stops retrying first, which gives None."""  #413 (line in Coconut source)
    _coconut_case_match_to_2 = config.confReadNWith  #414 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #415 (line in Coconut source)
    if TYPE_CHECKING:  #415 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #415 (line in Coconut source)
        _coconut_match_set_name_readWith = _coconut.unmatched  #415 (line in Coconut source)
        readWith = _coconut.unmatched  #415 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #415 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #415 (line in Coconut source)
            _coconut_match_set_name_readWith = _coconut_match_temp_16[0]  #415 (line in Coconut source)
            _coconut_case_match_check_2 = True  #415 (line in Coconut source)
    if _coconut_case_match_check_2:  #415 (line in Coconut source)
        readWith = _coconut_match_set_name_readWith  #415 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #415 (line in Coconut source)
        return _coconut_tail_call_of(either)(const(None), ident, unIO(readWith(n, giveUp)))  #416 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #417 (line in Coconut source)
        if TYPE_CHECKING:  #417 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #417 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #417 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #417 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #417 (line in Coconut source)
                _coconut_case_match_check_2 = True  #417 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #417 (line in Coconut source)
            return _coconut_tail_call_of(_given_up)(config.confReadN(n), giveUp)  #418 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #414 (line in Coconut source)
        if TYPE_CHECKING:  #414 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #414 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #414 (line in Coconut source)
                _coconut.match_already_handled()  #414 (line in Coconut source)
            else:  #414 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #414 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #414 (line in Coconut source)
            assert not _coconut.isinstance(config.confReadNWith, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readNGivingUp)  #412 (line in Coconut source)


def sendAllGivingUp(config: Config, data: bytes, giveUp: STM[T.Any]) -> bool:  #421 (line in Coconut source)
    """Writes, and says whether it did, rather than giving up."""  #422 (line in Coconut source)
    _coconut_case_match_to_3 = config.confSendAllWith  #423 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #424 (line in Coconut source)
    if TYPE_CHECKING:  #424 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #424 (line in Coconut source)
        _coconut_match_set_name_sendWith = _coconut.unmatched  #424 (line in Coconut source)
        sendWith = _coconut.unmatched  #424 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #424 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #424 (line in Coconut source)
            _coconut_match_set_name_sendWith = _coconut_match_temp_18[0]  #424 (line in Coconut source)
            _coconut_case_match_check_3 = True  #424 (line in Coconut source)
    if _coconut_case_match_check_3:  #424 (line in Coconut source)
        sendWith = _coconut_match_set_name_sendWith  #424 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #424 (line in Coconut source)
        return (isinstance)(unIO(sendWith(data, giveUp)), Right)  #425 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #426 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #426 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #426 (line in Coconut source)
                _coconut_case_match_check_3 = True  #426 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #426 (line in Coconut source)
            return _given_up(config.confSendAll(data), giveUp) is not None  #427 (line in Coconut source)

    if _coconut_case_match_check_3 is False:  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #423 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #423 (line in Coconut source)
                _coconut.match_already_handled()  #423 (line in Coconut source)
            else:  #423 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #423 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #423 (line in Coconut source)
            assert not _coconut.isinstance(config.confSendAllWith, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #423 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendAllGivingUp)  #421 (line in Coconut source)
