#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65406100

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Receiver.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Receiver: reads frames, and acts on them.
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



import time as _time  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Exception import finally_  #11 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #12 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #12 (line in Coconut source)
from prelude.Control.Monad.STM import check  #12 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #12 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #12 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #21 (line in Coconut source)
from prelude.Data.IORef import readIORef  #21 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #21 (line in Coconut source)
from prelude.Network.Control.Flow import RxFlow  #22 (line in Coconut source)
from prelude.Network.Control.Flow import checkRxLimit  #22 (line in Coconut source)
from prelude.Network.Control.Flow import rxWindowSize  #22 (line in Coconut source)
from prelude.Network.Control.Rate import Rate  #23 (line in Coconut source)
from prelude.Network.Control.Rate import getRate  #23 (line in Coconut source)
from prelude.Network.HPACK.Table import setLimitForDecoding  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import ValueTable  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenAuthority  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenContentLength  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenMethod  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenPath  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenScheme  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenStatus  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import InpObj  #35 (line in Coconut source)
from prelude.Network.HTTP2.Frame import Cancel  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ContinuationFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import DataFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import EnhanceYourCalm  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FlowControlError  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameContinuation  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameDecodeError  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameHeader  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePayload  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePriority  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePushPromise  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameRSTStream  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameSizeError  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameType  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameWindowUpdate  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import GoAwayFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import HeadersFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import NoError  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PingFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PriorityFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ProtocolError  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PushPromiseFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RSTStreamFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RefusedStream  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsList  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamClosed  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamId  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import WindowUpdateFrame  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import checkedHeader  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import decodeFrameHeader  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import defaultWindowSize  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import frameHeaderLength  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import framePayloadOf  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import isWindowOverflow  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import maxFrameType  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import testAck  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import testEndHeader  #36 (line in Coconut source)
from prelude.Network.HTTP2.Frame import testEndStream  #36 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Body  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Context  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Incoming  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Outgoing  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Stream  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Table  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import closeStream  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import closeStreams  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import control  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import credit  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import creditConnection  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import endIncoming  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import frame  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import isCreditedOnArrival  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import nextChunk  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import orGiveUp  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import openStream  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import decodeHeaders  #96 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import discardHeaders  #96 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import isValidRequest  #96 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import isValidResponse  #96 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import isValidTrailer  #96 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionErrorIsReceived  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionErrorIsSent  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import RequestIsUnprocessed  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Settings  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import StreamErrorIsReceived  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import StreamErrorIsSent  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import checkSetting  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import fromSettingsList  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import headerListSizeLimit  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import readNGivingUp  #99 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import received  #112 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import waitsChanged  #112 (line in Coconut source)


class Block(_coconut.NamedTuple("Block", [("streamId", 'StreamId'), ("isLast", 'bool'), ("promised", 'Maybe[StreamId]'), ("fragments", '_coconut.typing.Sequence[bytes]')])):  # whether the stream ends with it  #115 (line in Coconut source)
    """A header that's being received."""  #121 (line in Coconut source)


    #: how many CONTINUATION frames a header can have
    __slots__ = ()  # whether the stream ends with it  #115 (line in Coconut source)
    _coconut_is_data = True  # whether the stream ends with it  #115 (line in Coconut source)
    __match_args__ = ('streamId', 'isLast', 'promised', 'fragments')  # whether the stream ends with it  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # whether the stream ends with it  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # whether the stream ends with it  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # whether the stream ends with it  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # whether the stream ends with it  #115 (line in Coconut source)
    def __eq__(self, other):  # whether the stream ends with it  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # whether the stream ends with it  #115 (line in Coconut source)
    def __hash__(self):  # whether the stream ends with it  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # whether the stream ends with it  #115 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the stream ends with it  #115 (line in Coconut source)
        streamId: StreamId  # whether the stream ends with it  #115 (line in Coconut source)
        isLast: bool  # whether the stream ends with it  #115 (line in Coconut source)
        promised: Maybe[StreamId]  # whether the stream ends with it  #115 (line in Coconut source)
        fragments: _coconut.typing.Sequence[bytes]  # whether the stream ends with it  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # whether the stream ends with it  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # whether the stream ends with it  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # whether the stream ends with it  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # whether the stream ends with it  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # whether the stream ends with it  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (streamId, isLast, promised, fragments,) = _coconut.data_field_getters(4)  # whether the stream ends with it  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # whether the stream ends with it  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('streamId', 'isLast', 'promised', 'fragments'))  # whether the stream ends with it  #115 (line in Coconut source)

_CONTINUATIONS = 10  #125 (line in Coconut source)
#: how many frames can wait to be sent in answer, before no more are read
_ANSWERS = 1000  #127 (line in Coconut source)

_NO_BLOCK: Maybe[Block] = Nothing()  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


def isPeers(ctx: Context, sid: StreamId) -> bool:  #132 (line in Coconut source)
    """Whether the other side opens streams with such numbers."""  #133 (line in Coconut source)
    return (sid % 2 == 1) == ctx.isServer  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPeers)  #132 (line in Coconut source)


def _is_drained(ctx: Context, table: Table) -> bool:  #137 (line in Coconut source)
    """Whether nothing is left to do for a server or client that's going away."""  #138 (line in Coconut source)
    _coconut_case_match_to_0 = table.theirGoAway  #139 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #140 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #140 (line in Coconut source)
            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
        return False  #141 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
            _coconut_match_set_name_last = _coconut.unmatched  #142 (line in Coconut source)
            last = _coconut.unmatched  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #142 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #142 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_temp_1[0]  #142 (line in Coconut source)
                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_0:  #142 (line in Coconut source)
            last = _coconut_match_set_name_last  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
            return table.running == 0 and all([  #143 (line in Coconut source)
                not isPeers(ctx, sid) and sid > last for sid in table.streams])  #144 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #139 (line in Coconut source)
                _coconut.match_already_handled()  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #139 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #139 (line in Coconut source)
            assert not _coconut.isinstance(table.theirGoAway, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_drained)  #137 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _stopped(ctx: Context) -> STM[T.Any]:  #148 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(ctx.table).__bind__)(  #148 (line in Coconut source)
        lambda table: check(table.isStopping or _is_drained(ctx, table)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def receive(ctx: Context) -> BaseException:  #153 (line in Coconut source)
    """Reads until the connection is over, and says why it is."""  #154 (line in Coconut source)
    err = safe_call(_receive, ctx, _NO_BLOCK).error  #155 (line in Coconut source)
    if (isinstance)(err, FrameDecodeError):  #158 (line in Coconut source)
        return _coconut_tail_call_of(ConnectionErrorIsSent)(err.code, err.streamId, err.reason)  #157 (line in Coconut source)
    if err is None:  #158 (line in Coconut source)
        return _coconut_tail_call_of(ConnectionIsClosed)()  #159 (line in Coconut source)
    return err  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receive)  #153 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _receive(ctx: Context, block: Maybe[Block]) -> T.NoReturn:  #163 (line in Coconut source)
    while True:  #163 (line in Coconut source)
        if len(unIO(readTVarIO(ctx.outgoing)).controls) > _ANSWERS:  #164 (line in Coconut source)
            unIO(atomically(_room(ctx)))  #165 (line in Coconut source)
        kind, header = decodeFrameHeader(_read(ctx, frameHeaderLength))  #166 (line in Coconut source)
        received(ctx.watchdog)  #167 (line in Coconut source)
        try:  #168 (line in Coconut source)
            _coconut_tre_check_0 = _receive is _coconut_recursive_func_0  #168 (line in Coconut source)
        except _coconut.NameError:  #168 (line in Coconut source)
            _coconut_tre_check_0 = False  #168 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #168 (line in Coconut source)
            (ctx, block,) = (ctx, _frame(ctx, kind, header, block),)  #168 (line in Coconut source)
            continue  #168 (line in Coconut source)
        else:  #168 (line in Coconut source)
            return _coconut_tail_call_of(_receive)(ctx, _frame(ctx, kind, header, block))  #168 (line in Coconut source)
        return None  #163 (line in Coconut source)


_coconut_recursive_func_0 = _receive  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive)  #163 (line in Coconut source)


@do  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
async def _room(ctx: Context) -> STM[T.Any]:  #172 (line in Coconut source)
    out = await readTVar(ctx.outgoing)  #173 (line in Coconut source)
    table = await readTVar(ctx.table)  #174 (line in Coconut source)
    return check(len(out.controls) <= _ANSWERS or table.isStopping)  #175 (line in Coconut source)



def _read(ctx: Context, n: int) -> bytes:  #178 (line in Coconut source)
    data = readNGivingUp(ctx.config, n, _stopped(ctx)) if n else b""  #179 (line in Coconut source)
    if data is None or len(data) < n:  #180 (line in Coconut source)
        raise ConnectionIsClosed()  #181 (line in Coconut source)
    return data  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #178 (line in Coconut source)


def _frame(  #185 (line in Coconut source)
    ctx: Context,  #186 (line in Coconut source)
    kind: FrameType,  #187 (line in Coconut source)
    header: FrameHeader,  #188 (line in Coconut source)
    block: Maybe[Block]  #189 (line in Coconut source)
    ) -> Maybe[Block]:  #190 (line in Coconut source)
    """Does what a frame says, and gives the header that it leaves unfinished."""  #191 (line in Coconut source)
    sid = header.streamId  #192 (line in Coconut source)
    if (isinstance)(block, Just) and (  #193 (line in Coconut source)
        sid != block.x.streamId or kind != FrameContinuation):  #194 (line in Coconut source)
        raise ConnectionErrorIsSent(  #196 (line in Coconut source)
            ProtocolError, sid, b"continuation frame must follow")  #197 (line in Coconut source)
    if kind.number <= maxFrameType.number:  #199 (line in Coconut source)
        if ctx.isServer and sid != 0 and sid % 2 == 0 and kind not in (  #200 (line in Coconut source)
            FramePriority, FrameRSTStream, FrameWindowUpdate):  #201 (line in Coconut source)
            raise ConnectionErrorIsSent(ProtocolError, sid, b"stream id should be odd")  #203 (line in Coconut source)
        if ctx.isServer and kind == FramePushPromise:  #204 (line in Coconut source)
            raise ConnectionErrorIsSent(  #205 (line in Coconut source)
                ProtocolError, sid, b"push promise is not allowed")  #206 (line in Coconut source)
        checkedHeader(kind, header)  #208 (line in Coconut source)
    if header.payloadLength > ctx.settings.maxFrameSize:  #209 (line in Coconut source)
        raise ConnectionErrorIsSent(FrameSizeError, sid, b"exceeds maximum frame size")  #210 (line in Coconut source)
    if kind == FramePushPromise and not ctx.settings.enablePush:  #211 (line in Coconut source)
        raise ConnectionErrorIsSent(ProtocolError, sid, b"push not enabled")  #212 (line in Coconut source)
    data = _read(ctx, header.payloadLength)  #213 (line in Coconut source)
    if kind.number > maxFrameType.number:  #214 (line in Coconut source)
        return block  #215 (line in Coconut source)
    payload = framePayloadOf(kind, header, data)  #216 (line in Coconut source)
    if sid == 0:  #217 (line in Coconut source)
        _control(ctx, header, payload)  #218 (line in Coconut source)
        return block  #219 (line in Coconut source)
    try:  #220 (line in Coconut source)
        return _on_stream(ctx, kind, header, payload, block)  #221 (line in Coconut source)
    except StreamErrorIsSent as err:  #222 (line in Coconut source)
        _reset(ctx, err)  #223 (line in Coconut source)
        return _NO_BLOCK  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #185 (line in Coconut source)


def _reset(ctx: Context, err: StreamErrorIsSent) -> None:  #227 (line in Coconut source)
    """Resets a stream for what the other side has done."""  #228 (line in Coconut source)
    if err.code != RefusedStream:  #229 (line in Coconut source)
        _count_reset(ctx, err.streamId, b"too many stream errors")  #230 (line in Coconut source)
    unIO(atomically(_closing(ctx, err)))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reset)  #227 (line in Coconut source)


@do  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
async def _closing(ctx: Context, err: StreamErrorIsSent) -> STM[T.Any]:  #235 (line in Coconut source)
    table = await readTVar(ctx.table)  #236 (line in Coconut source)
    return (  #237 (line in Coconut source)
        closeStream(ctx, table.streams[err.streamId], err, Just(err.code))  #238 (line in Coconut source)
        if err.streamId in table.streams  #239 (line in Coconut source)
        else control(ctx, frame(RSTStreamFrame(err.code), err.streamId)))  #240 (line in Coconut source)



def _count_reset(ctx: Context, sid: StreamId, reason: bytes) -> None:  #244 (line in Coconut source)
    """Counts a stream that's reset, of which there can't be too many in a short time."""  #245 (line in Coconut source)
    settings = ctx.settings  #246 (line in Coconut source)
    size = max(settings.rstRateLimit, settings.rstBurstLimit)  #247 (line in Coconut source)
    if not unIO(atomicModifyIORef(  #248 (line in Coconut source)
        ctx.rates.resets, _coconut_partial(_taken, size, settings.rstRateLimit, _time.monotonic()))):  #249 (line in Coconut source)
        raise ConnectionErrorIsSent(EnhanceYourCalm, sid, reason)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_reset)  #244 (line in Coconut source)


def _taken(  #254 (line in Coconut source)
    size: int,  #255 (line in Coconut source)
    rate: int,  #256 (line in Coconut source)
    now: float,  #257 (line in Coconut source)
    bucket: (_coconut.typing.Tuple[float, float])) -> (  #258 (line in Coconut source)
    _coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), bool]):  #259 (line in Coconut source)
    _coconut_where_tokens_0, _coconut_where_before_0 = bucket  #262 (line in Coconut source)
    _coconut_where_left_0 = size if _coconut_where_tokens_0 < 0 else min(size, _coconut_where_tokens_0 + (now - _coconut_where_before_0) * rate)  #263 (line in Coconut source)


    return (((_coconut_where_left_0 - 1, now), True) if _coconut_where_left_0 >= 1 else ((_coconut_where_left_0, now), False))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #254 (line in Coconut source)


def _limit(rate: Rate, limit: int, sid: StreamId, reason: bytes) -> None:  #266 (line in Coconut source)
    if unIO(getRate(rate)) > limit:  #267 (line in Coconut source)
        raise ConnectionErrorIsSent(EnhanceYourCalm, sid, reason)  #268 (line in Coconut source)


# Frames of the whole connection:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #266 (line in Coconut source)


if TYPE_CHECKING:  #274 (line in Coconut source)
    def _control(ctx: Context, header: FrameHeader, payload: FramePayload) -> None:  #274 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SettingsFrame, 'SettingsFrame', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PingFrame, 'PingFrame', 1)  # type: _coconut_matched_fields  #295 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, GoAwayFrame, 'GoAwayFrame', 3)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, GoAwayFrame, 'GoAwayFrame', 3)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, WindowUpdateFrame, 'WindowUpdateFrame', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        if _coconut.isinstance(payload, SettingsFrame):  #277 (line in Coconut source)
            settings = _coconut.data_fields_tuple(_coconut.fields_of(SettingsFrame)(payload))[0]  #277 (line in Coconut source)
            consume(starmap(checkSetting, settings))  #278 (line in Coconut source)
            if testAck(header.flags):  #279 (line in Coconut source)
                if settings:  #280 (line in Coconut source)
                    raise ConnectionErrorIsSent(  #281 (line in Coconut source)
                        FrameSizeError, 0, b"ack settings has a body")  #282 (line in Coconut source)
                unIO(writeIORef(ctx.isAcked, True))  #284 (line in Coconut source)
                unIO(setLimitForDecoding(ctx.settings.headerTableSize, ctx.decoder))  #285 (line in Coconut source)
            else:  #286 (line in Coconut source)
                _limit(  #287 (line in Coconut source)
                    ctx.rates.settings,  #288 (line in Coconut source)
                    ctx.settings.settingsRateLimit,  #289 (line in Coconut source)
                    0,  #290 (line in Coconut source)
                    b"too many settings")  #291 (line in Coconut source)
                unIO(atomically(_with_settings(ctx, settings)))  #293 (line in Coconut source)


            return None  #277 (line in Coconut source)
        if _coconut.isinstance(payload, PingFrame):  #295 (line in Coconut source)
            opaque = _coconut.data_fields_tuple(_coconut.fields_of(PingFrame)(payload))[0]  #295 (line in Coconut source)
            if testAck(header.flags):  #296 (line in Coconut source)
                unIO(atomically(writeTVar(ctx.pingAcked, opaque)))  #297 (line in Coconut source)
            else:  #298 (line in Coconut source)
                _limit(ctx.rates.pings, ctx.settings.pingRateLimit, 0, b"too many ping")  #299 (line in Coconut source)
                unIO(atomically(control(ctx, frame(PingFrame(opaque), 0, 1))))  #300 (line in Coconut source)


            return None  #295 (line in Coconut source)
        if _coconut.isinstance(payload, GoAwayFrame) and _coconut.bool():  #302 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(payload))[1]  #302 (line in Coconut source)
            _coconut_case_last_0 = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(payload))[0]  #302 (line in Coconut source)
            unIO(atomically(_going_away(ctx, _coconut_case_last_0)))  #303 (line in Coconut source)

            return None  #302 (line in Coconut source)
        if _coconut.isinstance(payload, GoAwayFrame):  #305 (line in Coconut source)
            _coconut_case_last_1 = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(payload))[0]  #305 (line in Coconut source)
            code = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(payload))[1]  #305 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(payload))[2]  #305 (line in Coconut source)
            raise ConnectionErrorIsReceived(code, _coconut_case_last_1, reason)  #306 (line in Coconut source)

        if _coconut.isinstance(payload, WindowUpdateFrame):  #308 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(WindowUpdateFrame)(payload))[0]  #308 (line in Coconut source)
            unIO(atomically(modifyTVar(ctx.outgoing, _coconut_partial(_opened_window, n))))  #309 (line in Coconut source)

            return None  #308 (line in Coconut source)
        return None  #311 (line in Coconut source)


else:  #274 (line in Coconut source)
    @_coconut_match_params('3 ctx, header, payload', {"ctx": 'Context', "header": 'FrameHeader', "payload": 'FramePayload', "return": 'None'})  #274 (line in Coconut source)
    def _control(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #274 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
        if not TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #274 (line in Coconut source)
        if not _coconut_match_check_0:  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctx" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[1]  #277 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SettingsFrame if TYPE_CHECKING or _coconut_type(SettingsFrame) is _coconut_type else _coconut_checkable(SettingsFrame)):  #277 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, SettingsFrame, 'SettingsFrame', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_4[0]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_0 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #277 (line in Coconut source)
                        _coconut_match_check_0 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, SettingsFrame, 'SettingsFrame', 1, ())  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #277 (line in Coconut source)
                header = _coconut_match_set_name_header  #277 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #277 (line in Coconut source)

                consume(starmap(checkSetting, settings))  #278 (line in Coconut source)
                if testAck(header.flags):  #279 (line in Coconut source)
                    if settings:  #280 (line in Coconut source)
                        raise ConnectionErrorIsSent(  #281 (line in Coconut source)
                            FrameSizeError, 0, b"ack settings has a body")  #282 (line in Coconut source)
                    unIO(writeIORef(ctx.isAcked, True))  #284 (line in Coconut source)
                    unIO(setLimitForDecoding(ctx.settings.headerTableSize, ctx.decoder))  #285 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _limit(  #287 (line in Coconut source)
                        ctx.rates.settings,  #288 (line in Coconut source)
                        ctx.settings.settingsRateLimit,  #289 (line in Coconut source)
                        0,  #290 (line in Coconut source)
                        b"too many settings")  #291 (line in Coconut source)
                    unIO(atomically(_with_settings(ctx, settings)))  #293 (line in Coconut source)


        if not _coconut_match_check_0:  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctx" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #295 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[1]  #295 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, PingFrame if TYPE_CHECKING or _coconut_type(PingFrame) is _coconut_type else _coconut_checkable(PingFrame)):  #295 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, PingFrame, 'PingFrame', 1)  # type: _coconut_matched_fields  #295 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #295 (line in Coconut source)
                        _coconut_match_set_name_opaque = _coconut_match_temp_6[0]  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_0 = True  #295 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #295 (line in Coconut source)
                        _coconut_match_check_0 = None  #295 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, PingFrame, 'PingFrame', 1, ())  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #295 (line in Coconut source)
                header = _coconut_match_set_name_header  #295 (line in Coconut source)
                opaque = _coconut_match_set_name_opaque  #295 (line in Coconut source)

                if testAck(header.flags):  #296 (line in Coconut source)
                    unIO(atomically(writeTVar(ctx.pingAcked, opaque)))  #297 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    _limit(ctx.rates.pings, ctx.settings.pingRateLimit, 0, b"too many ping")  #299 (line in Coconut source)
                    unIO(atomically(control(ctx, frame(PingFrame(opaque), 0, 1))))  #300 (line in Coconut source)


        if not _coconut_match_check_0:  #302 (line in Coconut source)
            if not TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], GoAwayFrame if TYPE_CHECKING or _coconut_type(GoAwayFrame) is _coconut_type else _coconut_checkable(GoAwayFrame))) if _coconut_match_args_len == 3 else False  #302 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #302 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctx" not in _coconut_match_kwargs):  #302 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #302 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2]  #302 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, GoAwayFrame if TYPE_CHECKING or _coconut_type(GoAwayFrame) is _coconut_type else _coconut_checkable(GoAwayFrame))):  #302 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_7, GoAwayFrame, 'GoAwayFrame', 3)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[1] == NoError):  #302 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_2[0]  #302 (line in Coconut source)
                            if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                _coconut_match_check_0 = True  #302 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #302 (line in Coconut source)
                            _coconut_match_check_0 = None  #302 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, GoAwayFrame, 'GoAwayFrame', 3, ())  #302 (line in Coconut source)
                if _coconut_match_check_0:  #302 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #302 (line in Coconut source)
                    last = _coconut_match_set_name_last  #302 (line in Coconut source)

                    unIO(atomically(_going_away(ctx, last)))  #303 (line in Coconut source)


        if not _coconut_match_check_0:  #305 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #305 (line in Coconut source)
                if _coconut_match_args_len == 3:  #305 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #305 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, GoAwayFrame if TYPE_CHECKING or _coconut_type(GoAwayFrame) is _coconut_type else _coconut_checkable(GoAwayFrame))):  #305 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, GoAwayFrame, 'GoAwayFrame', 3) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #305 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #305 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_9[0]  #305 (line in Coconut source)
                            _coconut_match_set_name_code = _coconut_match_temp_9[1]  #305 (line in Coconut source)
                            _coconut_match_set_name_reason = _coconut_match_temp_9[2]  #305 (line in Coconut source)
                            if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                _coconut_match_check_0 = True  #305 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #305 (line in Coconut source)
                            _coconut_match_check_0 = None  #305 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, GoAwayFrame, 'GoAwayFrame', 3, ())  #305 (line in Coconut source)
                if _coconut_match_check_0:  #305 (line in Coconut source)
                    last = _coconut_match_set_name_last  #305 (line in Coconut source)
                    code = _coconut_match_set_name_code  #305 (line in Coconut source)
                    reason = _coconut_match_set_name_reason  #305 (line in Coconut source)

                    raise ConnectionErrorIsReceived(code, last, reason)  #306 (line in Coconut source)


        if not _coconut_match_check_0:  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctx" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #308 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, WindowUpdateFrame if TYPE_CHECKING or _coconut_type(WindowUpdateFrame) is _coconut_type else _coconut_checkable(WindowUpdateFrame)):  #308 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, WindowUpdateFrame, 'WindowUpdateFrame', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_0 = True  #308 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #308 (line in Coconut source)
                        _coconut_match_check_0 = None  #308 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, WindowUpdateFrame, 'WindowUpdateFrame', 1, ())  #308 (line in Coconut source)
            if _coconut_match_check_0:  #308 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #308 (line in Coconut source)
                n = _coconut_match_set_name_n  #308 (line in Coconut source)

                unIO(atomically(modifyTVar(ctx.outgoing, _coconut_partial(_opened_window, n))))  #309 (line in Coconut source)


        if not _coconut_match_check_0:  #311 (line in Coconut source)
            if _coconut_match_args_len == 3:  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_0 = True  #311 (line in Coconut source)
            if _coconut_match_check_0:  #311 (line in Coconut source)

                return None  #311 (line in Coconut source)



        if not _coconut_match_check_0:  #274 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _control', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #274 (line in Coconut source)




@_coconut_tco  #314 (line in Coconut source)
def _opened_window(n: int, out: Outgoing) -> Outgoing:  #314 (line in Coconut source)
    if isWindowOverflow(out.window + n):  #315 (line in Coconut source)
        raise ConnectionErrorIsSent(  #316 (line in Coconut source)
            FlowControlError, 0, b"connection window should be less than 2^31")  #317 (line in Coconut source)
    return _coconut_tail_call_of(out._replace)(window=out.window + n)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened_window)  #314 (line in Coconut source)


@do  #322 (line in Coconut source)
@_coconut_lazy_annotated  #323 (line in Coconut source)
async def _with_settings(ctx: Context, changes: SettingsList) -> STM[T.Any]:  #323 (line in Coconut source)
    table = await readTVar(ctx.table)  #324 (line in Coconut source)
    new = fromSettingsList(table.peer, changes)  #325 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(peer=new))  #326 (line in Coconut source)
    return modifyTVar(ctx.outgoing, _coconut_partial(_for_settings, table.peer, new))  #327 (line in Coconut source)



@_coconut_tco  #330 (line in Coconut source)
def _for_settings(  #330 (line in Coconut source)
    old: Settings,  #331 (line in Coconut source)
    new: Settings,  #332 (line in Coconut source)
    out: Outgoing  #333 (line in Coconut source)
    ) -> Outgoing:  #334 (line in Coconut source)
    _coconut_where_more_0 = new.initialWindowSize - old.initialWindowSize  #344 (line in Coconut source)


    return _coconut_tail_call_of(out._replace)(  #334 (line in Coconut source)
        controls=(*out.controls, frame(SettingsFrame([]), 0, 1)),  #335 (line in Coconut source)
        bodies=(  #336 (line in Coconut source)
            frozendict({sid: _resized(sid, _coconut_where_more_0, body) for sid, body in out.bodies.items()})  #337 (line in Coconut source)
            if  #338 (line in Coconut source)
            _coconut_where_more_0 else out.bodies),  #339 (line in Coconut source)
        maxFrame=new.maxFrameSize,  #341 (line in Coconut source)
        encoderLimit=Just(new.headerTableSize))  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_settings)  #330 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _resized(sid: StreamId, more: int, body: Body) -> Body:  #347 (line in Coconut source)
    if isWindowOverflow(body.window + more):  #348 (line in Coconut source)
        raise ConnectionErrorIsSent(  #349 (line in Coconut source)
            FlowControlError, sid, b"stream window should be less than 2^31")  #350 (line in Coconut source)
    return _coconut_tail_call_of(body._replace)(window=body.window + more)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #347 (line in Coconut source)


@do  #355 (line in Coconut source)
@_coconut_lazy_annotated  #356 (line in Coconut source)
async def _going_away(ctx: Context, last: StreamId) -> STM[T.Any]:  #356 (line in Coconut source)
    table = await readTVar(ctx.table)  #357 (line in Coconut source)
    new = min(last, table.theirGoAway.x) if (isinstance)(table.theirGoAway, Just) else last  #358 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(theirGoAway=Just(new)))  #359 (line in Coconut source)
    return STM.__pure__(()) if ctx.isServer else closeUnprocessed(ctx, new)  #360 (line in Coconut source)



@do  #363 (line in Coconut source)
@_coconut_lazy_annotated  #364 (line in Coconut source)
async def closeUnprocessed(ctx: Context, last: StreamId) -> STM[T.Any]:  #364 (line in Coconut source)
    """Ends the streams that the other side won't answer, because it's going away."""  #365 (line in Coconut source)
    table = await readTVar(ctx.table)  #366 (line in Coconut source)
    return reduce(  #367 (line in Coconut source)
        lambda before, stream: before.__bind__(lambda _: closeStreams(  #368 (line in Coconut source)
            ctx, [stream,], RequestIsUnprocessed(Just(stream.streamNumber)))),  #369 (line in Coconut source)
        [s for sid, s in table.streams.items() if sid > last and not isPeers(ctx, sid)],  #371 (line in Coconut source)
        STM.__pure__(()))  #372 (line in Coconut source)


# Frames of a stream:



if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def _on_stream(ctx: Context, kind: FrameType, header: FrameHeader, payload: FramePayload, block: Maybe[Block]) -> Maybe[Block]:  #379 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, HeadersFrame, 'HeadersFrame', 2)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PushPromiseFrame, 'PushPromiseFrame', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ContinuationFrame, 'ContinuationFrame', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ContinuationFrame, 'ContinuationFrame', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, DataFrame, 'DataFrame', 1)  # type: _coconut_matched_fields  #431 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RSTStreamFrame, 'RSTStreamFrame', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, WindowUpdateFrame, 'WindowUpdateFrame', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, PriorityFrame, 'PriorityFrame', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        if _coconut.isinstance(payload, HeadersFrame):  #388 (line in Coconut source)
            _coconut_case_fragment_0 = _coconut.data_fields_tuple(_coconut.fields_of(HeadersFrame)(payload))[1]  #388 (line in Coconut source)
            _coconut_case_stream_0 = _stream(ctx, kind, header.streamId)  #389 (line in Coconut source)
            _check_header(ctx, header, _coconut_case_stream_0)  #390 (line in Coconut source)
            isLast = testEndStream(header.flags)  #391 (line in Coconut source)
            if not _coconut_case_fragment_0 and not isLast and not testEndHeader(header.flags):  #392 (line in Coconut source)
                _limit(  #393 (line in Coconut source)
                    ctx.rates.empties,  #394 (line in Coconut source)
                    ctx.settings.emptyFrameRateLimit,  #395 (line in Coconut source)
                    header.streamId,  #396 (line in Coconut source)
                    b"too many empty headers")  #397 (line in Coconut source)
            return _with_fragment(  #399 (line in Coconut source)
                ctx, header, _coconut_case_fragment_0, Block(header.streamId, isLast, nothing, ()))  #400 (line in Coconut source)

        if _coconut.isinstance(payload, PushPromiseFrame):  #403 (line in Coconut source)
            promised = _coconut.data_fields_tuple(_coconut.fields_of(PushPromiseFrame)(payload))[0]  #403 (line in Coconut source)
            _coconut_case_fragment_1 = _coconut.data_fields_tuple(_coconut.fields_of(PushPromiseFrame)(payload))[1]  #403 (line in Coconut source)
            if promised % 2 == 1:  #404 (line in Coconut source)
                raise ConnectionErrorIsSent(  #405 (line in Coconut source)
                    ProtocolError,  #406 (line in Coconut source)
                    header.streamId,  #407 (line in Coconut source)
                    b"push promise must specify an even stream identifier")  #408 (line in Coconut source)
            return _with_fragment(  #410 (line in Coconut source)
                ctx, header, _coconut_case_fragment_1, Block(header.streamId, False, Just(promised), ()))  #411 (line in Coconut source)

        if _coconut.isinstance(payload, ContinuationFrame) and _coconut.isinstance(block, Just):  #414 (line in Coconut source)
            _coconut_case_fragment_2 = _coconut.data_fields_tuple(_coconut.fields_of(ContinuationFrame)(payload))[0]  #414 (line in Coconut source)
            _coconut_case_block_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(block))[0]  #414 (line in Coconut source)
            if not _coconut_case_fragment_2 and not testEndHeader(header.flags):  #415 (line in Coconut source)
                _limit(  #416 (line in Coconut source)
                    ctx.rates.empties,  #417 (line in Coconut source)
                    ctx.settings.emptyFrameRateLimit,  #418 (line in Coconut source)
                    header.streamId,  #419 (line in Coconut source)
                    b"too many empty continuation")  #420 (line in Coconut source)
                return Just(_coconut_case_block_0)  #422 (line in Coconut source)
            return _with_fragment(ctx, header, _coconut_case_fragment_2, _coconut_case_block_0)  #423 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #425 (line in Coconut source)
        if _coconut.isinstance(payload, ContinuationFrame) and _coconut.is_instance(block, _coconut_case_instance_0):  #425 (line in Coconut source)
            _stream(ctx, kind, header.streamId)  #426 (line in Coconut source)
            raise ConnectionErrorIsSent(  #427 (line in Coconut source)
                ProtocolError, header.streamId, b"continue frame cannot come here")  #428 (line in Coconut source)

        if _coconut.isinstance(payload, DataFrame):  #431 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(DataFrame)(payload))[0]  #431 (line in Coconut source)
            _coconut_case_match_to_1 = _stream(ctx, kind, header.streamId)  #432 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #433 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut.unmatched  #433 (line in Coconut source)
                _coconut_case_stream_1 = _coconut.unmatched  #433 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #433 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #433 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #433 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_12[0]  #433 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #433 (line in Coconut source)
            if _coconut_case_match_check_1:  #433 (line in Coconut source)
                _coconut_case_stream_1 = _coconut_match_set_name_stream  #433 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #433 (line in Coconut source)
                _data(ctx, _coconut_case_stream_1, header, body)  #434 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #435 (line in Coconut source)
                if TYPE_CHECKING:  #435 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #435 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #435 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #435 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #435 (line in Coconut source)
                    _ignored_data(ctx, header)  #436 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #432 (line in Coconut source)
                if TYPE_CHECKING:  #432 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #432 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #432 (line in Coconut source)
                        _coconut.match_already_handled()  #432 (line in Coconut source)
                    else:  #432 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #432 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #432 (line in Coconut source)

            return _NO_BLOCK  #437 (line in Coconut source)

        if _coconut.isinstance(payload, RSTStreamFrame):  #439 (line in Coconut source)
            code = _coconut.data_fields_tuple(_coconut.fields_of(RSTStreamFrame)(payload))[0]  #439 (line in Coconut source)
            found = _stream(ctx, kind, header.streamId)  #440 (line in Coconut source)
            if (isinstance)(found, Just):  #441 (line in Coconut source)
                _count_reset(ctx, header.streamId, b"too many rst_stream")  #442 (line in Coconut source)
                err = StreamErrorIsReceived(code, header.streamId)  #443 (line in Coconut source)
                unIO(atomically(closeStream(ctx, found.x, err, nothing)))  #444 (line in Coconut source)
            return _NO_BLOCK  #445 (line in Coconut source)

        if _coconut.isinstance(payload, WindowUpdateFrame):  #447 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(WindowUpdateFrame)(payload))[0]  #447 (line in Coconut source)
            if (isinstance)(_stream(ctx, kind, header.streamId), Just):  #448 (line in Coconut source)
                unIO(  #449 (line in Coconut source)
                    atomically(modifyTVar(ctx.outgoing, _coconut_partial(_opened_stream, header.streamId, n))))  #450 (line in Coconut source)
            return _NO_BLOCK  #452 (line in Coconut source)

        if _coconut.isinstance(payload, PriorityFrame):  #454 (line in Coconut source)
            return _NO_BLOCK  #454 (line in Coconut source)

        return _NO_BLOCK  #456 (line in Coconut source)


else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('5 ctx, kind, header, payload, block', {"ctx": 'Context', "kind": 'FrameType', "header": 'FrameHeader', "payload": 'FramePayload', "block": 'Maybe[Block]', "return": 'Maybe[Block]'})  #379 (line in Coconut source)
    def _on_stream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if not TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_sentinel  #379 (line in Coconut source)
        if not _coconut_match_check_1:  #388 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #388 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[1]  #388 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[2]  #388 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, HeadersFrame if TYPE_CHECKING or _coconut_type(HeadersFrame) is _coconut_type else _coconut_checkable(HeadersFrame)):  #388 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, HeadersFrame, 'HeadersFrame', 2)  # type: _coconut_matched_fields  #388 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_16[1]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_1 = True  #388 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #388 (line in Coconut source)
                        _coconut_match_check_1 = None  #388 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, HeadersFrame, 'HeadersFrame', 2, ())  #388 (line in Coconut source)
            if _coconut_match_check_1:  #388 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #388 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #388 (line in Coconut source)
                header = _coconut_match_set_name_header  #388 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #388 (line in Coconut source)

                stream = _stream(ctx, kind, header.streamId)  #389 (line in Coconut source)
                _check_header(ctx, header, stream)  #390 (line in Coconut source)
                isLast = testEndStream(header.flags)  #391 (line in Coconut source)
                if not fragment and not isLast and not testEndHeader(header.flags):  #392 (line in Coconut source)
                    _limit(  #393 (line in Coconut source)
                        ctx.rates.empties,  #394 (line in Coconut source)
                        ctx.settings.emptyFrameRateLimit,  #395 (line in Coconut source)
                        header.streamId,  #396 (line in Coconut source)
                        b"too many empty headers")  #397 (line in Coconut source)
                return _coconut_tail_call_of(_with_fragment)(  #399 (line in Coconut source)
                    ctx, header, fragment, Block(header.streamId, isLast, nothing, ()))  #400 (line in Coconut source)


        if not _coconut_match_check_1:  #403 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[2]  #403 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, PushPromiseFrame if TYPE_CHECKING or _coconut_type(PushPromiseFrame) is _coconut_type else _coconut_checkable(PushPromiseFrame)):  #403 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, PushPromiseFrame, 'PushPromiseFrame', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_promised = _coconut_match_temp_18[0]  #403 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_18[1]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_1 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #403 (line in Coconut source)
                        _coconut_match_check_1 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, PushPromiseFrame, 'PushPromiseFrame', 2, ())  #403 (line in Coconut source)
            if _coconut_match_check_1:  #403 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #403 (line in Coconut source)
                header = _coconut_match_set_name_header  #403 (line in Coconut source)
                promised = _coconut_match_set_name_promised  #403 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #403 (line in Coconut source)

                if promised % 2 == 1:  #404 (line in Coconut source)
                    raise ConnectionErrorIsSent(  #405 (line in Coconut source)
                        ProtocolError,  #406 (line in Coconut source)
                        header.streamId,  #407 (line in Coconut source)
                        b"push promise must specify an even stream identifier")  #408 (line in Coconut source)
                return _coconut_tail_call_of(_with_fragment)(  #410 (line in Coconut source)
                    ctx, header, fragment, Block(header.streamId, False, Just(promised), ()))  #411 (line in Coconut source)


        if not _coconut_match_check_1:  #414 (line in Coconut source)
            if not TYPE_CHECKING:  #414 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[3], ContinuationFrame if TYPE_CHECKING or _coconut_type(ContinuationFrame) is _coconut_type else _coconut_checkable(ContinuationFrame))) if _coconut_match_args_len == 5 else False  #414 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #414 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #414 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #414 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3]  #414 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[4]  #414 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, ContinuationFrame if TYPE_CHECKING or _coconut_type(ContinuationFrame) is _coconut_type else _coconut_checkable(ContinuationFrame)))) and (_coconut.isinstance(_coconut_match_temp_20, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #414 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_19, ContinuationFrame, 'ContinuationFrame', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_21 is not None):  #414 (line in Coconut source)
                            _coconut_match_set_name_fragment = _coconut_match_temp_14[0]  #414 (line in Coconut source)
                            _coconut_match_set_name_block = _coconut_match_temp_21[0]  #414 (line in Coconut source)
                            if not _coconut_match_kwargs:  #414 (line in Coconut source)
                                _coconut_match_check_1 = True  #414 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #414 (line in Coconut source)
                            _coconut_match_check_1 = None  #414 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_19, ContinuationFrame, 'ContinuationFrame', 1, ())  #414 (line in Coconut source)
                if _coconut_match_check_1:  #414 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #414 (line in Coconut source)
                    header = _coconut_match_set_name_header  #414 (line in Coconut source)
                    fragment = _coconut_match_set_name_fragment  #414 (line in Coconut source)
                    block = _coconut_match_set_name_block  #414 (line in Coconut source)

                    if not fragment and not testEndHeader(header.flags):  #415 (line in Coconut source)
                        _limit(  #416 (line in Coconut source)
                            ctx.rates.empties,  #417 (line in Coconut source)
                            ctx.settings.emptyFrameRateLimit,  #418 (line in Coconut source)
                            header.streamId,  #419 (line in Coconut source)
                            b"too many empty continuation")  #420 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(block)  #422 (line in Coconut source)
                    return _coconut_tail_call_of(_with_fragment)(ctx, header, fragment, block)  #423 (line in Coconut source)


        if not _coconut_match_check_1:  #425 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #425 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #425 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #425 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[1]  #425 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #425 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[3]  #425 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[4]  #425 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, ContinuationFrame if TYPE_CHECKING or _coconut_type(ContinuationFrame) is _coconut_type else _coconut_checkable(ContinuationFrame)))) and (_coconut.isinstance(_coconut_match_temp_23, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #425 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, ContinuationFrame, 'ContinuationFrame', 1) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #425 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                        if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #425 (line in Coconut source)
                            if not _coconut_match_kwargs:  #425 (line in Coconut source)
                                _coconut_match_check_1 = True  #425 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #425 (line in Coconut source)
                            _coconut_match_check_1 = None  #425 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_22, ContinuationFrame, 'ContinuationFrame', 1, ())  #425 (line in Coconut source)
                if _coconut_match_check_1:  #425 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #425 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #425 (line in Coconut source)
                    header = _coconut_match_set_name_header  #425 (line in Coconut source)

                    _stream(ctx, kind, header.streamId)  #426 (line in Coconut source)
                    raise ConnectionErrorIsSent(  #427 (line in Coconut source)
                        ProtocolError, header.streamId, b"continue frame cannot come here")  #428 (line in Coconut source)


        if not _coconut_match_check_1:  #431 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #431 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #431 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[1]  #431 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[2]  #431 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3]  #431 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, DataFrame if TYPE_CHECKING or _coconut_type(DataFrame) is _coconut_type else _coconut_checkable(DataFrame)):  #431 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, DataFrame, 'DataFrame', 1)  # type: _coconut_matched_fields  #431 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #431 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_27[0]  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_1 = True  #431 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #431 (line in Coconut source)
                        _coconut_match_check_1 = None  #431 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, DataFrame, 'DataFrame', 1, ())  #431 (line in Coconut source)
            if _coconut_match_check_1:  #431 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #431 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #431 (line in Coconut source)
                header = _coconut_match_set_name_header  #431 (line in Coconut source)
                body = _coconut_match_set_name_body  #431 (line in Coconut source)

                _coconut_case_match_to_1 = _stream(ctx, kind, header.streamId)  #432 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #433 (line in Coconut source)
                if TYPE_CHECKING:  #433 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #433 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut.unmatched  #433 (line in Coconut source)
                    stream = _coconut.unmatched  #433 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #433 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #433 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #433 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_12[0]  #433 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #433 (line in Coconut source)
                if _coconut_case_match_check_1:  #433 (line in Coconut source)
                    stream = _coconut_match_set_name_stream  #433 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #433 (line in Coconut source)
                    _data(ctx, stream, header, body)  #434 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #435 (line in Coconut source)
                    if TYPE_CHECKING:  #435 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #435 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #435 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #435 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #435 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #435 (line in Coconut source)
                        _ignored_data(ctx, header)  #436 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #432 (line in Coconut source)
                    if TYPE_CHECKING:  #432 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #432 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #432 (line in Coconut source)
                            _coconut.match_already_handled()  #432 (line in Coconut source)
                        else:  #432 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #432 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #432 (line in Coconut source)

                return _NO_BLOCK  #437 (line in Coconut source)


        if not _coconut_match_check_1:  #439 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[1]  #439 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[2]  #439 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3]  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, RSTStreamFrame if TYPE_CHECKING or _coconut_type(RSTStreamFrame) is _coconut_type else _coconut_checkable(RSTStreamFrame)):  #439 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, RSTStreamFrame, 'RSTStreamFrame', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_29[0]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_1 = True  #439 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #439 (line in Coconut source)
                        _coconut_match_check_1 = None  #439 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, RSTStreamFrame, 'RSTStreamFrame', 1, ())  #439 (line in Coconut source)
            if _coconut_match_check_1:  #439 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #439 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #439 (line in Coconut source)
                header = _coconut_match_set_name_header  #439 (line in Coconut source)
                code = _coconut_match_set_name_code  #439 (line in Coconut source)

                found = _stream(ctx, kind, header.streamId)  #440 (line in Coconut source)
                if (isinstance)(found, Just):  #441 (line in Coconut source)
                    _count_reset(ctx, header.streamId, b"too many rst_stream")  #442 (line in Coconut source)
                    err = StreamErrorIsReceived(code, header.streamId)  #443 (line in Coconut source)
                    unIO(atomically(closeStream(ctx, found.x, err, nothing)))  #444 (line in Coconut source)
                return _NO_BLOCK  #445 (line in Coconut source)


        if not _coconut_match_check_1:  #447 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("ctx" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("header" not in _coconut_match_kwargs):  #447 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #447 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[1]  #447 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_args[2]  #447 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3]  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, WindowUpdateFrame if TYPE_CHECKING or _coconut_type(WindowUpdateFrame) is _coconut_type else _coconut_checkable(WindowUpdateFrame)):  #447 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, WindowUpdateFrame, 'WindowUpdateFrame', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #447 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_31[0]  #447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #447 (line in Coconut source)
                            _coconut_match_check_1 = True  #447 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #447 (line in Coconut source)
                        _coconut_match_check_1 = None  #447 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, WindowUpdateFrame, 'WindowUpdateFrame', 1, ())  #447 (line in Coconut source)
            if _coconut_match_check_1:  #447 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #447 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #447 (line in Coconut source)
                header = _coconut_match_set_name_header  #447 (line in Coconut source)
                n = _coconut_match_set_name_n  #447 (line in Coconut source)

                if (isinstance)(_stream(ctx, kind, header.streamId), Just):  #448 (line in Coconut source)
                    unIO(  #449 (line in Coconut source)
                        atomically(modifyTVar(ctx.outgoing, _coconut_partial(_opened_stream, header.streamId, n))))  #450 (line in Coconut source)
                return _NO_BLOCK  #452 (line in Coconut source)


        if not _coconut_match_check_1:  #454 (line in Coconut source)
            if _coconut_match_args_len == 5:  #454 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3]  #454 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PriorityFrame if TYPE_CHECKING or _coconut_type(PriorityFrame) is _coconut_type else _coconut_checkable(PriorityFrame)):  #454 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, PriorityFrame, 'PriorityFrame', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #454 (line in Coconut source)
                        if not _coconut_match_kwargs:  #454 (line in Coconut source)
                            _coconut_match_check_1 = True  #454 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #454 (line in Coconut source)
                        _coconut_match_check_1 = None  #454 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, PriorityFrame, 'PriorityFrame', 1, ())  #454 (line in Coconut source)
            if _coconut_match_check_1:  #454 (line in Coconut source)

                return _NO_BLOCK  #454 (line in Coconut source)


        if not _coconut_match_check_1:  #456 (line in Coconut source)
            if _coconut_match_args_len == 5:  #456 (line in Coconut source)
                if not _coconut_match_kwargs:  #456 (line in Coconut source)
                    _coconut_match_check_1 = True  #456 (line in Coconut source)
            if _coconut_match_check_1:  #456 (line in Coconut source)

                return _NO_BLOCK  #456 (line in Coconut source)



        if not _coconut_match_check_1:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_stream', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #379 (line in Coconut source)




@_coconut_tco  #459 (line in Coconut source)
def _opened_stream(sid: StreamId, n: int, out: Outgoing) -> Outgoing:  #459 (line in Coconut source)
    if sid not in out.bodies:  #460 (line in Coconut source)
        return out  #461 (line in Coconut source)
    body = out.bodies[sid]  #462 (line in Coconut source)
    if isWindowOverflow(body.window + n):  #463 (line in Coconut source)
        raise StreamErrorIsSent(  #464 (line in Coconut source)
            FlowControlError, sid, b"stream window should be less than 2^31")  #465 (line in Coconut source)
    return _coconut_tail_call_of(out._replace)(  #467 (line in Coconut source)
        bodies=out.bodies | {sid: body._replace(window=body.window + n)})  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened_stream)  #459 (line in Coconut source)


_IGNORED = (FrameType(0), FrameWindowUpdate, FrameRSTStream, FramePriority)  #472 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def _stream(ctx: Context, kind: FrameType, sid: StreamId) -> Maybe[Stream]:  #475 (line in Coconut source)
    """The stream of a frame, which HEADERS can open, or Nothing if the frame is to be ignored."""  #476 (line in Coconut source)
    table = unIO(readTVarIO(ctx.table))  #477 (line in Coconut source)
    if sid in table.streams:  #478 (line in Coconut source)
        return _coconut_tail_call_of(Just)(table.streams[sid])  #479 (line in Coconut source)
    if not ctx.isServer or sid % 2 == 0:  #480 (line in Coconut source)
        return nothing  #481 (line in Coconut source)
    if sid <= table.last:  #482 (line in Coconut source)
        if kind in _IGNORED or sid in table.resets:  #483 (line in Coconut source)
            return nothing  #484 (line in Coconut source)
        raise ConnectionErrorIsSent(  #485 (line in Coconut source)
            ProtocolError, sid, b"stream identifier must not decrease")  #486 (line in Coconut source)
    if kind == FramePriority:  #488 (line in Coconut source)
        return nothing  #489 (line in Coconut source)
    if kind.number != 1:  #490 (line in Coconut source)
        raise ConnectionErrorIsSent(  #491 (line in Coconut source)
            ProtocolError,  #492 (line in Coconut source)
            sid,  #493 (line in Coconut source)
            b"this frame is not allowed in an idle stream: " + repr(kind).encode())  #494 (line in Coconut source)
    return _coconut_tail_call_of(Just)(unIO(atomically(  #496 (line in Coconut source)
        modifyTVar(ctx.table, _coconut.operator.methodcaller("_replace", last=sid)).__bind__(  #497 (line in Coconut source)
            lambda _: openStream(ctx, sid, True, True)))))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream)  #475 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def _incoming(stream: Stream) -> Incoming:  #503 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readTVarIO(stream.incoming))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_incoming)  #503 (line in Coconut source)


def _check_header(ctx: Context, header: FrameHeader, found: Maybe[Stream]) -> None:  #506 (line in Coconut source)
    """Raises an error if a header can't come now."""  #507 (line in Coconut source)
    if (isinstance)(found, Nothing):  #508 (line in Coconut source)
        return  #509 (line in Coconut source)
    incoming = _incoming(found.x)  #510 (line in Coconut source)
    if not incoming.isOpen:  #511 (line in Coconut source)
        raise ConnectionErrorIsSent(  #512 (line in Coconut source)
            StreamClosed,  #513 (line in Coconut source)
            header.streamId,  #514 (line in Coconut source)
            b"header must not be sent to half or fully closed stream")  #515 (line in Coconut source)
    if incoming.hasHeaders and not testEndStream(header.flags):  #517 (line in Coconut source)
        raise ConnectionErrorIsSent(  #518 (line in Coconut source)
            ProtocolError, header.streamId, b"trailers without END_STREAM")  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_header)  #506 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _with_fragment(  #523 (line in Coconut source)
    ctx: Context,  #524 (line in Coconut source)
    header: FrameHeader,  #525 (line in Coconut source)
    fragment: bytes,  #526 (line in Coconut source)
    block: Block  #527 (line in Coconut source)
    ) -> Maybe[Block]:  #528 (line in Coconut source)
    """Adds to a header, and does what it says if that's all of it."""  #529 (line in Coconut source)
    fragments = (*block.fragments, fragment)  #530 (line in Coconut source)
    sid = header.streamId  #531 (line in Coconut source)
    if len(fragments) > _CONTINUATIONS + 1:  #532 (line in Coconut source)
        raise ConnectionErrorIsSent(EnhanceYourCalm, sid, b"Header is too fragmented")  #533 (line in Coconut source)
    if sum(_coconut.map(len, fragments)) > max(51200, headerListSizeLimit(ctx.settings)):  #534 (line in Coconut source)
        raise ConnectionErrorIsSent(EnhanceYourCalm, sid, b"Header is too big")  #535 (line in Coconut source)
    if not testEndHeader(header.flags):  #536 (line in Coconut source)
        return _coconut_tail_call_of(Just)(block._replace(fragments=fragments))  #537 (line in Coconut source)
    data = b"".join(fragments)  #538 (line in Coconut source)
    found = unIO(readTVarIO(ctx.table)).streams.get(sid)  #539 (line in Coconut source)
    if (isinstance)(block.promised, Just):  #540 (line in Coconut source)
        _promise(ctx, sid, block.promised.x, data)  #541 (line in Coconut source)
    elif found is None:  #542 (line in Coconut source)
        discardHeaders(ctx.decoder, sid, data)  #543 (line in Coconut source)
    elif _incoming(found).hasHeaders:  #544 (line in Coconut source)
        _trailers(ctx, found, data)  #545 (line in Coconut source)
    else:  #546 (line in Coconut source)
        _message(ctx, found, data, block.isLast)  #547 (line in Coconut source)
    return _NO_BLOCK  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_fragment)  #523 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def _value(token: Token, table: ValueTable) -> _coconut.typing.Optional[bytes]:  #551 (line in Coconut source)
    return _coconut_tail_call_of(table.get)(token.tokenKey)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #551 (line in Coconut source)


def _content_length(table: ValueTable) -> _coconut.typing.Optional[int]:  #554 (line in Coconut source)
    _coconut_where_value_0 = _value(tokenContentLength, table)  #557 (line in Coconut source)


    return (int(_coconut_where_value_0) if _coconut_where_value_0 is not None else None)  #555 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_length)  #554 (line in Coconut source)


def _has_no_content(ctx: Context, stream: Stream, table: ValueTable) -> bool:  #560 (line in Coconut source)
    _coconut_where_status_0 = (b"" if (__coconut_none_coalesce_0__ := _value(tokenStatus, table)) is None else __coconut_none_coalesce_0__)  #568 (line in Coconut source)


    return (not ctx.isServer  #561 (line in Coconut source)
        and (  #562 (line in Coconut source)
            stream.method == b"HEAD"  #563 (line in Coconut source)
            or _coconut_where_status_0 in (b"204", b"304")  #564 (line in Coconut source)
            or (stream.method == b"CONNECT" and _coconut_where_status_0[:1] == b"2")))  #565 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_no_content)  #560 (line in Coconut source)


def _message(ctx: Context, stream: Stream, data: bytes, isLast: bool) -> None:  #571 (line in Coconut source)
    """The header of a request or response."""  #572 (line in Coconut source)
    sid = stream.streamNumber  #573 (line in Coconut source)
    headers = decodeHeaders(  #574 (line in Coconut source)
        ctx.decoder,  #575 (line in Coconut source)
        sid,  #576 (line in Coconut source)
        data,  #577 (line in Coconut source)
        isValidRequest if ctx.isServer else isValidResponse,  #578 (line in Coconut source)
        b"illegal header")  #579 (line in Coconut source)
    fields = headers[1]  #581 (line in Coconut source)
    if (  #582 (line in Coconut source)
        not ctx.isServer  #583 (line in Coconut source)
        and not isLast  #584 (line in Coconut source)
        and ((b"" if (__coconut_none_coalesce_1__ := _value(tokenStatus, fields)) is None else __coconut_none_coalesce_1__))[:1] == b"1"):  #585 (line in Coconut source)
        unIO(ctx.config.confOnInformational(sid, headers))  #587 (line in Coconut source)
        return  #588 (line in Coconut source)
    if ctx.isServer:  #589 (line in Coconut source)
        _check_room(ctx, sid)  #590 (line in Coconut source)
    isEmpty = _has_no_content(ctx, stream, fields)  #591 (line in Coconut source)
    length = _content_length(fields)  #592 (line in Coconut source)
    if isLast and not isEmpty and length:  #593 (line in Coconut source)
        raise StreamErrorIsSent(  #594 (line in Coconut source)
            ProtocolError, sid, b"no body but content-length is not zero")  #595 (line in Coconut source)
    size = 0 if isLast or isEmpty else length  #597 (line in Coconut source)
    message = InpObj(  #598 (line in Coconut source)
        headers,  #599 (line in Coconut source)
        nothing if size is None else Just(size),  #600 (line in Coconut source)
        readBody(ctx, stream),  #601 (line in Coconut source)
        stream.trailers)  #602 (line in Coconut source)
    change: _coconut.typing.Callable[[Incoming], Incoming] = _coconut.operator.methodcaller("_replace", hasHeaders=True,  #604 (line in Coconut source)
        length=size,  #606 (line in Coconut source)
        message=Just(Right(message)),  #607 (line in Coconut source)
        end=Just(Right(())) if isLast else nothing)  #608 (line in Coconut source)
    unIO(atomically(  #610 (line in Coconut source)
        endIncoming(ctx, stream, change)  #611 (line in Coconut source)
        if isLast  #612 (line in Coconut source)
        else modifyTVar(stream.incoming, change)))  #613 (line in Coconut source)
    if ctx.isServer:  #615 (line in Coconut source)
        ctx.launch(ctx, stream, message)  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #571 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def readBody(ctx: Context, stream: Stream) -> IO[(_coconut.typing.Tuple[bytes, bool])]:  #619 (line in Coconut source)
    """The next piece of a message, for which the other side is waited for."""  #620 (line in Coconut source)
    wait = atomically(_reading(ctx, stream))  #621 (line in Coconut source)
    if ctx.watchdog.isWatching:  #625 (line in Coconut source)
        return _coconut_tail_call_of((finally_))(IO(lambda: waitsChanged(ctx.watchdog, 1))  #624 (line in Coconut source)
            .__bind__(lambda _: wait), IO(lambda: waitsChanged(ctx.watchdog, -1)))  #623 (line in Coconut source)
    return wait  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBody)  #619 (line in Coconut source)


@do  #630 (line in Coconut source)
@_coconut_lazy_annotated  #631 (line in Coconut source)
async def _reading(ctx: Context, stream: Stream) -> STM[(_coconut.typing.Tuple[bytes, bool])]:  #631 (line in Coconut source)
    return orGiveUp(stream, nextChunk(ctx, stream))  #632 (line in Coconut source)



def _check_room(ctx: Context, sid: StreamId) -> None:  #635 (line in Coconut source)
    """Raises an error if a request is one too many, or too late."""  #636 (line in Coconut source)
    table = unIO(readTVarIO(ctx.table))  #637 (line in Coconut source)
    limit = ctx.settings.maxConcurrentStreams  #638 (line in Coconut source)
    if (isinstance)(limit, Just) and theirStreams(ctx, table) > limit.x:  #639 (line in Coconut source)
        raise StreamErrorIsSent(RefusedStream, sid, b"exceeds max concurrent")  #640 (line in Coconut source)
    if not unIO(atomically(_admitted(ctx, sid))):  #641 (line in Coconut source)
        raise StreamErrorIsSent(RefusedStream, sid, b"going away")  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_room)  #635 (line in Coconut source)


def theirStreams(ctx: Context, table: Table) -> int:  #645 (line in Coconut source)
    """How many streams of the other side are open."""  #646 (line in Coconut source)
    return len([sid for sid in table.streams if isPeers(ctx, sid)])  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(theirStreams)  #645 (line in Coconut source)


@do  #650 (line in Coconut source)
@_coconut_lazy_annotated  #651 (line in Coconut source)
async def _admitted(ctx: Context, sid: StreamId) -> STM[bool]:  #651 (line in Coconut source)
    table = await readTVar(ctx.table)  #652 (line in Coconut source)
    if (isinstance)(table.myGoAway, Just) and sid > table.myGoAway.x:  #653 (line in Coconut source)
        return STM.__pure__(False)  #654 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(admitted=max(sid, table.admitted)))  #655 (line in Coconut source)
    return STM.__pure__(True)  #656 (line in Coconut source)



def _trailers(ctx: Context, stream: Stream, data: bytes) -> None:  #659 (line in Coconut source)
    sid = stream.streamNumber  #660 (line in Coconut source)
    headers: TokenHeaderTable = decodeHeaders(  #661 (line in Coconut source)
        ctx.decoder, sid, data, isValidTrailer, b"illegal trailer")  #662 (line in Coconut source)
    incoming = _incoming(stream)  #664 (line in Coconut source)
    _check_length(sid, incoming, incoming.got, True)  #665 (line in Coconut source)
    unIO(writeIORef(stream.trailers, Just(headers)))  #666 (line in Coconut source)
    unIO(atomically(endIncoming(ctx, stream, _coconut_partial(_with_chunk, b"", True))))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trailers)  #659 (line in Coconut source)


def _check_length(sid: StreamId, incoming: Incoming, got: int, isLast: bool) -> None:  #670 (line in Coconut source)
    if incoming.length is not None and (  #671 (line in Coconut source)
        got > incoming.length or isLast and got < incoming.length):  #672 (line in Coconut source)
        raise StreamErrorIsSent(  #674 (line in Coconut source)
            ProtocolError, sid, b"actual body length is not the same as content-length")  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_length)  #670 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def _with_chunk(  #679 (line in Coconut source)
    body: bytes,  #680 (line in Coconut source)
    isLast: bool,  #681 (line in Coconut source)
    incoming: Incoming  #682 (line in Coconut source)
    ) -> Incoming:  #683 (line in Coconut source)
    return _coconut_tail_call_of(incoming._replace)(  #683 (line in Coconut source)
        got=incoming.got + len(body),  #684 (line in Coconut source)
        chunks=(  #685 (line in Coconut source)
            (*incoming.chunks, body)  #686 (line in Coconut source)
            if body and not incoming.isDiscarding  #687 (line in Coconut source)
            else incoming.chunks),  #688 (line in Coconut source)
        end=(  #690 (line in Coconut source)
            Just(Right(())) if isLast and (isinstance)(incoming.end, Nothing) else incoming.end))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_chunk)  #679 (line in Coconut source)


def _charged(ctx: Context, header: FrameHeader) -> None:  #696 (line in Coconut source)
    """Counts what has come against the connection's window."""  #697 (line in Coconut source)
    isWithin = unIO(atomically(_charging(ctx, header.payloadLength)))  #698 (line in Coconut source)
    if not isWithin:  #699 (line in Coconut source)
        raise ConnectionErrorIsSent(  #700 (line in Coconut source)
            EnhanceYourCalm, header.streamId, b"exceeds connection flow-control limit")  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_charged)  #696 (line in Coconut source)


@do  #705 (line in Coconut source)
@_coconut_lazy_annotated  #706 (line in Coconut source)
async def _charging(ctx: Context, n: int) -> STM[bool]:  #706 (line in Coconut source)
    flow, isWithin = checkRxLimit(n, await readTVar(ctx.rxFlow))  #707 (line in Coconut source)
    await writeTVar(ctx.rxFlow, flow)  #708 (line in Coconut source)
    return STM.__pure__(isWithin)  #709 (line in Coconut source)



def _ignored_data(ctx: Context, header: FrameHeader) -> None:  #712 (line in Coconut source)
    _charged(ctx, header)  #713 (line in Coconut source)
    unIO(atomically(creditConnection(ctx, header.payloadLength)))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignored_data)  #712 (line in Coconut source)


def _unknown_window(ctx: Context) -> int:  #717 (line in Coconut source)
    """
    How much more than its window the other side can send on a stream, since it
    may not know yet that this is smaller than HTTP/2's own.
    """  #721 (line in Coconut source)
    return (  #722 (line in Coconut source)
        0  #723 (line in Coconut source)
        if unIO(readIORef(ctx.isAcked))  #724 (line in Coconut source)
        else max(0, defaultWindowSize - ctx.settings.initialWindowSize))  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown_window)  #717 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def _received(size: int, flow: RxFlow) -> RxFlow:  #729 (line in Coconut source)
    return _coconut_tail_call_of(flow._replace)(  #729 (line in Coconut source)
        rxfReceived=flow.rxfReceived + size)  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_received)  #729 (line in Coconut source)


def _data(ctx: Context, stream: Stream, header: FrameHeader, body: bytes) -> None:  #734 (line in Coconut source)
    sid, size = stream.streamNumber, header.payloadLength  #735 (line in Coconut source)
    isLast = testEndStream(header.flags)  #736 (line in Coconut source)
    incoming = _incoming(stream)  #737 (line in Coconut source)
    if not incoming.isOpen or not incoming.hasHeaders:  #738 (line in Coconut source)
        _ignored_data(ctx, header)  #739 (line in Coconut source)
        raise StreamErrorIsSent(  #740 (line in Coconut source)
            StreamClosed if incoming.hasHeaders else ProtocolError,  #741 (line in Coconut source)
            sid,  #742 (line in Coconut source)
            b"illegal data frame for %d" % sid)  #743 (line in Coconut source)
    _charged(ctx, header)  #745 (line in Coconut source)
    if isCreditedOnArrival(ctx, stream):  #746 (line in Coconut source)
        unIO(atomically(creditConnection(ctx, size)))  #747 (line in Coconut source)
    if size and size > rxWindowSize(incoming.flow) + _unknown_window(ctx):  #748 (line in Coconut source)
        raise ConnectionErrorIsSent(  #749 (line in Coconut source)
            EnhanceYourCalm, sid, b"exceeds stream flow-control limit")  #750 (line in Coconut source)
    try:  #752 (line in Coconut source)
        _check_length(sid, incoming, incoming.got + len(body), isLast)  #753 (line in Coconut source)
    except StreamErrorIsSent:  #754 (line in Coconut source)
        if not isCreditedOnArrival(ctx, stream):  #755 (line in Coconut source)
            unIO(atomically(creditConnection(ctx, size)))  #756 (line in Coconut source)
        raise  #757 (line in Coconut source)
    if not body and not isLast:  #758 (line in Coconut source)
        _limit(  #759 (line in Coconut source)
            ctx.rates.empties,  #760 (line in Coconut source)
            ctx.settings.emptyFrameRateLimit,  #761 (line in Coconut source)
            sid,  #762 (line in Coconut source)
            b"too many empty data")  #763 (line in Coconut source)
    unIO(atomically(_delivering(ctx, stream, size, body, isLast)))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #734 (line in Coconut source)


@do  #768 (line in Coconut source)
@_coconut_lazy_annotated  #769 (line in Coconut source)
async def _delivering(  #769 (line in Coconut source)
    ctx: Context,  #770 (line in Coconut source)
    stream: Stream,  #771 (line in Coconut source)
    size: int,  #772 (line in Coconut source)
    body: bytes,  #773 (line in Coconut source)
    isLast: bool  #774 (line in Coconut source)
    ) -> STM[T.Any]:  #775 (line in Coconut source)
    incoming = await readTVar(stream.incoming)  #776 (line in Coconut source)
    arrived = incoming._replace(flow=_received(size, incoming.flow))  #777 (line in Coconut source)
    await writeTVar(stream.incoming, _with_chunk(body, isLast, arrived))  #778 (line in Coconut source)
    # what nobody is going to read, which includes padding, is as good as read
    unread = size if arrived.isDiscarding else size - len(body)  #780 (line in Coconut source)
    if unread:  #781 (line in Coconut source)
        await credit(ctx, stream, unread)  #782 (line in Coconut source)
    return endIncoming(ctx, stream, ident) if isLast else STM.__pure__(())  #783 (line in Coconut source)


# What's pushed to a client:



def _promise(ctx: Context, sid: StreamId, promised: StreamId, data: bytes) -> None:  #789 (line in Coconut source)
    if not data:  #790 (line in Coconut source)
        raise ConnectionErrorIsSent(  #791 (line in Coconut source)
            ProtocolError, sid, b"wrong header fragment for push promise")  #792 (line in Coconut source)
    headers = decodeHeaders(  #794 (line in Coconut source)
        ctx.decoder, promised, data, isValidRequest, b"illegal promise")  #795 (line in Coconut source)
    fields = headers[1]  #797 (line in Coconut source)
    table = unIO(readTVarIO(ctx.table))  #798 (line in Coconut source)
    limit = ctx.settings.maxConcurrentStreams  #799 (line in Coconut source)
    if (  #800 (line in Coconut source)
        _value(tokenAuthority, fields) != ctx.authority  #801 (line in Coconut source)
        or _value(tokenScheme, fields) != ctx.scheme):  #802 (line in Coconut source)
        raise StreamErrorIsSent(RefusedStream, promised, b"not for this server")  #804 (line in Coconut source)
    if (isinstance)(limit, Just) and theirStreams(ctx, table) >= limit.x:  #805 (line in Coconut source)
        raise StreamErrorIsSent(RefusedStream, promised, b"exceeds max concurrent")  #806 (line in Coconut source)
    key = ((b"" if (__coconut_none_coalesce_2__ := _value(tokenMethod, fields)) is None else __coconut_none_coalesce_2__), (b"" if (__coconut_none_coalesce_3__ := _value(tokenPath, fields)) is None else __coconut_none_coalesce_3__))  #807 (line in Coconut source)
    unIO(atomically(_promising(ctx, promised, key)))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_promise)  #789 (line in Coconut source)


@do  #811 (line in Coconut source)
@_coconut_lazy_annotated  #812 (line in Coconut source)
async def _promising(ctx: Context, sid: StreamId, key: (_coconut.typing.Tuple[bytes, bytes])) -> STM[T.Any]:  #812 (line in Coconut source)
    stream = await openStream(ctx, sid, False, True, key[0])  #813 (line in Coconut source)
    table = await readTVar(ctx.table)  #814 (line in Coconut source)
    pushed = {k: s for k, s in table.pushed.items() if k != key} | {key: stream}  #815 (line in Coconut source)
    size = len(pushed) - ctx.cacheLimit  #816 (line in Coconut source)
    isOld = [k for k in pushed][:max(0, size)]  #817 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(  #818 (line in Coconut source)
        pushed=frozendict({k: s for k, s in pushed.items() if k not in isOld})))  #819 (line in Coconut source)
    forgotten = [  #821 (line in Coconut source)
        s  #822 (line in Coconut source)
        for k, s in (*table.pushed.items(), (key, stream))  #823 (line in Coconut source)
        if k in isOld or (k == key and s is not stream)]  #824 (line in Coconut source)
    return reduce(  #826 (line in Coconut source)
        lambda before, s: before.__bind__(lambda _: closeStream(  #827 (line in Coconut source)
            ctx,  #828 (line in Coconut source)
            s,  #829 (line in Coconut source)
            StreamErrorIsSent(Cancel, s.streamNumber, b"nobody asked"),  #830 (line in Coconut source)
            Just(Cancel))),  #831 (line in Coconut source)
        forgotten,  #833 (line in Coconut source)
        STM.__pure__(()))  #834 (line in Coconut source)
