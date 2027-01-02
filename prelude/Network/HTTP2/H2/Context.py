#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4c9838e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Context.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Context: what's known about a connection and its streams,
and everything that changes it.

A Table has the streams that are open, and an Outgoing what the sender still
has to write. Each stream has an Incoming, for whoever reads its message, and
a Progress, for whoever writes one. They are in TVars of their own, so that a
thread is only woken by what it waits for.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #16 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #16 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #16 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #16 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import registerDelay  #23 (line in Coconut source)
from prelude.Control.Exception import finally_  #24 (line in Coconut source)
from prelude.Control.Exception import mask_  #24 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #25 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #25 (line in Coconut source)
from prelude.Control.Monad.STM import check  #25 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #25 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #25 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #25 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #25 (line in Coconut source)
from prelude.Data.IORef import IORef  #38 (line in Coconut source)
from prelude.Data.IORef import newIORef  #38 (line in Coconut source)
from prelude.Network.Control.Flow import FCTWindowUpdate  #39 (line in Coconut source)
from prelude.Network.Control.Flow import RxFlow  #39 (line in Coconut source)
from prelude.Network.Control.Flow import WindowSize  #39 (line in Coconut source)
from prelude.Network.Control.Flow import maybeOpenRxWindow  #39 (line in Coconut source)
from prelude.Network.Control.Flow import newRxFlow  #39 (line in Coconut source)
from prelude.Network.Control.Rate import Rate  #42 (line in Coconut source)
from prelude.Network.Control.Rate import newRate  #42 (line in Coconut source)
from prelude.Network.HPACK.Table import DynamicTable  #43 (line in Coconut source)
from prelude.Network.HPACK.Table import defaultDynamicTableSize  #43 (line in Coconut source)
from prelude.Network.HPACK.Table import newDynamicTableForDecoding  #43 (line in Coconut source)
from prelude.Network.HPACK.Table import newDynamicTableForEncoding  #43 (line in Coconut source)
from prelude.Network.HPACK.Table import setHeaderListSizeLimit  #43 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import RequestGivenUp  #50 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderList  #51 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #51 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import InpObj  #52 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamCancelled  #52 (line in Coconut source)
from prelude.Network.HTTP2.Frame import EncodeInfo  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ErrorCode  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePayload  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import GoAwayFrame  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PingFrame  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RSTStreamFrame  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsFrame  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamId  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import WindowUpdateFrame  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import connectionPreface  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import defaultPayloadLength  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import defaultWindowSize  #53 (line in Coconut source)
from prelude.Network.HTTP2.Frame import encodeFrame  #53 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Config  #68 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Settings  #68 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import baseSettings  #68 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import headerListSizeLimit  #68 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import toSettingsList  #68 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import Watchdog  #71 (line in Coconut source)


#: how something ended
if TYPE_CHECKING:  #75 (line in Coconut source)
    End = _coconut.TypeAliasType("End", 'Maybe[Either[BaseException, Unit]]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    End = _coconut_type_alias('End', 'Maybe[Either[BaseException, Unit]]', _coconut.globals())  #75 (line in Coconut source)



class Incoming(_coconut.NamedTuple("Incoming", [("flow", 'RxFlow'), ("isOpen", 'bool'), ("hasHeaders", 'bool'), ("message", 'Maybe[Either[BaseException, InpObj]]'), ("length", '_coconut.typing.Optional[int]'), ("got", 'int'), ("chunks", '_coconut.typing.Sequence[bytes]'), ("end", 'End'), ("isDiscarding", 'bool')])):  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    """What has come on a stream."""  #89 (line in Coconut source)


    __slots__ = ()  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    _coconut_is_data = True  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    __match_args__ = ('flow', 'isOpen', 'hasHeaders', 'message', 'length', 'got', 'chunks', 'end', 'isDiscarding')  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    def __eq__(self, other):  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    def __hash__(self):  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        flow: RxFlow  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        isOpen: bool  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        hasHeaders: bool  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        message: Maybe[Either[BaseException, InpObj]]  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        length: _coconut.typing.Optional[int]  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        got: int  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        chunks: _coconut.typing.Sequence[bytes]  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        end: End  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        isDiscarding: bool  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flow, isOpen, hasHeaders, message, length, got, chunks, end, isDiscarding,) = _coconut.data_field_getters(9)  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        flow: RxFlow,  #79 (line in Coconut source)
        isOpen: bool=True,  # whether the other side may send more  #80 (line in Coconut source)
        hasHeaders: bool=False,  #81 (line in Coconut source)
        message: Maybe[Either[BaseException, InpObj]]=nothing,  #82 (line in Coconut source)
        length: _coconut.typing.Optional[int]=None,  # what content-length says  #83 (line in Coconut source)
        got: int=0,  #84 (line in Coconut source)
        chunks: _coconut.typing.Sequence[bytes]=(),  #85 (line in Coconut source)
        end: End=nothing,  # how it ends, after the chunks  #86 (line in Coconut source)
        isDiscarding: bool=False):  # whether nobody reads it any more  #87 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (flow, isOpen, hasHeaders, message, length, got, chunks, end, isDiscarding))  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
        _field_defaults = {"isOpen": __new__.__defaults__[0], "hasHeaders": __new__.__defaults__[1], "message": __new__.__defaults__[2], "length": __new__.__defaults__[3], "got": __new__.__defaults__[4], "chunks": __new__.__defaults__[5], "end": __new__.__defaults__[6], "isDiscarding": __new__.__defaults__[7]}  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flow', 'isOpen', 'hasHeaders', 'message', 'length', 'got', 'chunks', 'end', 'isDiscarding'))  # whether the other side may send more  # what content-length says  # how it ends, after the chunks  # whether nobody reads it any more  #78 (line in Coconut source)

class Progress(_coconut.NamedTuple("Progress", [("queued", 'int'), ("end", 'End')])):  #92 (line in Coconut source)
    """How far a stream's message has been sent."""  #93 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('queued', 'end')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        queued: int  #92 (line in Coconut source)
        end: End  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queued, end,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    def __new__(cls, queued: int=0, end: End=nothing):  #92 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (queued, end))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #92 (line in Coconut source)
        _field_defaults = {"queued": __new__.__defaults__[0], "end": __new__.__defaults__[1]}  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queued', 'end'))  #92 (line in Coconut source)

class Stream(_coconut.NamedTuple("Stream", [("streamNumber", 'StreamId'), ("incoming", 'TVar[Incoming]'), ("progress", 'TVar[Progress]'), ("giveUp", 'TVar[STM[T.Any]]'), ("trailers", 'IORef[Maybe[TokenHeaderTable]]'), ("method", '_coconut.typing.Optional[bytes]')])):  # of a client's request  #96 (line in Coconut source)
    """A stream."""  #104 (line in Coconut source)


    __slots__ = ()  # of a client's request  #96 (line in Coconut source)
    _coconut_is_data = True  # of a client's request  #96 (line in Coconut source)
    __match_args__ = ('streamNumber', 'incoming', 'progress', 'giveUp', 'trailers', 'method')  # of a client's request  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # of a client's request  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # of a client's request  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # of a client's request  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # of a client's request  #96 (line in Coconut source)
    def __eq__(self, other):  # of a client's request  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # of a client's request  #96 (line in Coconut source)
    def __hash__(self):  # of a client's request  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # of a client's request  #96 (line in Coconut source)
    if not TYPE_CHECKING:  # of a client's request  #96 (line in Coconut source)
        streamNumber: StreamId  # of a client's request  #96 (line in Coconut source)
        incoming: TVar[Incoming]  # of a client's request  #96 (line in Coconut source)
        progress: TVar[Progress]  # of a client's request  #96 (line in Coconut source)
        giveUp: TVar[STM[T.Any]]  # of a client's request  #96 (line in Coconut source)
        trailers: IORef[Maybe[TokenHeaderTable]]  # of a client's request  #96 (line in Coconut source)
        method: _coconut.typing.Optional[bytes]  # of a client's request  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # of a client's request  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # of a client's request  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # of a client's request  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # of a client's request  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # of a client's request  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (streamNumber, incoming, progress, giveUp, trailers, method,) = _coconut.data_field_getters(6)  # of a client's request  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # of a client's request  #96 (line in Coconut source)
    def __new__(cls,  #96 (line in Coconut source)
        streamNumber: StreamId,  #97 (line in Coconut source)
        incoming: TVar[Incoming],  #98 (line in Coconut source)
        progress: TVar[Progress],  #99 (line in Coconut source)
        giveUp: TVar[STM[T.Any]],  #100 (line in Coconut source)
        trailers: IORef[Maybe[TokenHeaderTable]],  #101 (line in Coconut source)
        method: _coconut.typing.Optional[bytes]=None):  # of a client's request  #102 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (streamNumber, incoming, progress, giveUp, trailers, method))  # of a client's request  #96 (line in Coconut source)
    if not TYPE_CHECKING:  # of a client's request  #96 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  # of a client's request  #96 (line in Coconut source)
        _field_defaults = {"method": __new__.__defaults__[0]}  # of a client's request  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('streamNumber', 'incoming', 'progress', 'giveUp', 'trailers', 'method'))  # of a client's request  #96 (line in Coconut source)

class Table(_coconut.NamedTuple("Table", [("next", 'StreamId'), ("streams", 'frozendict[StreamId, Stream]'), ("peer", 'Settings'), ("last", 'StreamId'), ("admitted", 'StreamId'), ("theirGoAway", 'Maybe[StreamId]'), ("myGoAway", 'Maybe[StreamId]'), ("resets", '_coconut.typing.Sequence[StreamId]'), ("pushed", 'frozendict[(_coconut.typing.Tuple[bytes, bytes]), Stream]'), ("running", 'int'), ("isStopping", 'bool'), ("end", 'Maybe[BaseException]')])):  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    """The streams of a connection."""  #121 (line in Coconut source)


    __slots__ = ()  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    _coconut_is_data = True  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    __match_args__ = ('next', 'streams', 'peer', 'last', 'admitted', 'theirGoAway', 'myGoAway', 'resets', 'pushed', 'running', 'isStopping', 'end')  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    def __eq__(self, other):  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    def __hash__(self):  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    if not TYPE_CHECKING:  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        next: StreamId  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        streams: frozendict[StreamId, Stream]  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        peer: Settings  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        last: StreamId  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        admitted: StreamId  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        theirGoAway: Maybe[StreamId]  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        myGoAway: Maybe[StreamId]  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        resets: _coconut.typing.Sequence[StreamId]  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        pushed: frozendict[(_coconut.typing.Tuple[bytes, bytes]), Stream]  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        running: int  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        isStopping: bool  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        end: Maybe[BaseException]  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next, streams, peer, last, admitted, theirGoAway, myGoAway, resets, pushed, running, isStopping, end,) = _coconut.data_field_getters(12)  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    def __new__(cls,  #107 (line in Coconut source)
        next: StreamId,  # this side's next stream  #108 (line in Coconut source)
        streams: frozendict[StreamId, Stream]=_coconut_frozendict(),  #109 (line in Coconut source)
        peer: Settings=baseSettings,  #110 (line in Coconut source)
        last: StreamId=0,  # the other side's last stream  #111 (line in Coconut source)
        admitted: StreamId=0,  # and the last that got to an application  #112 (line in Coconut source)
        theirGoAway: Maybe[StreamId]=nothing,  #113 (line in Coconut source)
        myGoAway: Maybe[StreamId]=nothing,  #114 (line in Coconut source)
        resets: _coconut.typing.Sequence[StreamId]=(),  # the last streams that this side has reset  #115 (line in Coconut source)
        pushed: frozendict[(_coconut.typing.Tuple[bytes, bytes]), Stream]=_coconut_frozendict(),  # by their requests' methods and paths  #116 (line in Coconut source)
        running: int=0,  # how many of a client's requests are being dealt with  #117 (line in Coconut source)
        isStopping: bool=False,  #118 (line in Coconut source)
        end: Maybe[BaseException]=nothing):  #119 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (next, streams, peer, last, admitted, theirGoAway, myGoAway, resets, pushed, running, isStopping, end))  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    if not TYPE_CHECKING:  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7], 9: __new__.__defaults__[8], 10: __new__.__defaults__[9], 11: __new__.__defaults__[10]}  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
        _field_defaults = {"streams": __new__.__defaults__[0], "peer": __new__.__defaults__[1], "last": __new__.__defaults__[2], "admitted": __new__.__defaults__[3], "theirGoAway": __new__.__defaults__[4], "myGoAway": __new__.__defaults__[5], "resets": __new__.__defaults__[6], "pushed": __new__.__defaults__[7], "running": __new__.__defaults__[8], "isStopping": __new__.__defaults__[9], "end": __new__.__defaults__[10]}  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next', 'streams', 'peer', 'last', 'admitted', 'theirGoAway', 'myGoAway', 'resets', 'pushed', 'running', 'isStopping', 'end'))  # this side's next stream  # the other side's last stream  # and the last that got to an application  # the last streams that this side has reset  # by their requests' methods and paths  # how many of a client's requests are being dealt with  #107 (line in Coconut source)

class Body(_coconut.NamedTuple("Body", [("window", 'WindowSize'), ("chunks", '_coconut.typing.Sequence[T.Any]'), ("trailers", 'Maybe[TokenHeaderList]')])):  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    """What's to be sent on a stream after its header."""  #129 (line in Coconut source)


    __slots__ = ()  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    _coconut_is_data = True  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    __match_args__ = ('window', 'chunks', 'trailers')  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    def __eq__(self, other):  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    def __hash__(self):  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    if not TYPE_CHECKING:  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        window: WindowSize  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        chunks: _coconut.typing.Sequence[T.Any]  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        trailers: Maybe[TokenHeaderList]  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (window, chunks, trailers,) = _coconut.data_field_getters(3)  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    def __new__(cls,  #124 (line in Coconut source)
        window: WindowSize,  #125 (line in Coconut source)
        chunks: _coconut.typing.Sequence[T.Any]=(),  # bytes, or views of them  #126 (line in Coconut source)
        trailers: Maybe[TokenHeaderList]=nothing):  # if that's all  #127 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (window, chunks, trailers))  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    if not TYPE_CHECKING:  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
        _field_defaults = {"chunks": __new__.__defaults__[0], "trailers": __new__.__defaults__[1]}  # bytes, or views of them  # if that's all  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('window', 'chunks', 'trailers'))  # bytes, or views of them  # if that's all  #124 (line in Coconut source)

class Fields(_coconut.NamedTuple("Fields", [("streamId", 'StreamId'), ("fields", 'TokenHeaderList'), ("isLast", 'bool'), ("isFirst", 'bool'), ("parent", 'Maybe[StreamId]')])):  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    """A header to send."""  #139 (line in Coconut source)


    __slots__ = ()  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    _coconut_is_data = True  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    __match_args__ = ('streamId', 'fields', 'isLast', 'isFirst', 'parent')  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    def __eq__(self, other):  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    def __hash__(self):  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        streamId: StreamId  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        fields: TokenHeaderList  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        isLast: bool  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        isFirst: bool  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        parent: Maybe[StreamId]  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (streamId, fields, isLast, isFirst, parent,) = _coconut.data_field_getters(5)  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    def __new__(cls,  #132 (line in Coconut source)
        streamId: StreamId,  #133 (line in Coconut source)
        fields: TokenHeaderList,  #134 (line in Coconut source)
        isLast: bool=False,  #135 (line in Coconut source)
        isFirst: bool=False,  # whether the stream starts with them  #136 (line in Coconut source)
        parent: Maybe[StreamId]=nothing):  # where they're promised  #137 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (streamId, fields, isLast, isFirst, parent))  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
        _field_defaults = {"isLast": __new__.__defaults__[0], "isFirst": __new__.__defaults__[1], "parent": __new__.__defaults__[2]}  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('streamId', 'fields', 'isLast', 'isFirst', 'parent'))  # whether the stream starts with them  # where they're promised  #132 (line in Coconut source)

class Outgoing(_coconut.NamedTuple("Outgoing", [("controls", '_coconut.typing.Sequence[bytes]'), ("fields", '_coconut.typing.Sequence[Fields]'), ("bodies", 'frozendict[StreamId, Body]'), ("window", 'WindowSize'), ("maxFrame", 'int'), ("encoderLimit", 'Maybe[int]'), ("isDone", 'bool')])):  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    """What's to be sent, in this order."""  #151 (line in Coconut source)


    __slots__ = ()  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    _coconut_is_data = True  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    __match_args__ = ('controls', 'fields', 'bodies', 'window', 'maxFrame', 'encoderLimit', 'isDone')  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    def __eq__(self, other):  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    def __hash__(self):  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    if not TYPE_CHECKING:  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        controls: _coconut.typing.Sequence[bytes]  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        fields: _coconut.typing.Sequence[Fields]  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        bodies: frozendict[StreamId, Body]  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        window: WindowSize  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        maxFrame: int  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        encoderLimit: Maybe[int]  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        isDone: bool  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (controls, fields, bodies, window, maxFrame, encoderLimit, isDone,) = _coconut.data_field_getters(7)  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    def __new__(cls,  #142 (line in Coconut source)
        controls: _coconut.typing.Sequence[bytes]=(),  #143 (line in Coconut source)
        fields: _coconut.typing.Sequence[Fields]=(),  #144 (line in Coconut source)
        bodies: frozendict[StreamId, Body]=_coconut_frozendict(),  #145 (line in Coconut source)
        window: WindowSize=defaultWindowSize,  #146 (line in Coconut source)
        maxFrame: int=defaultPayloadLength,  #147 (line in Coconut source)
        encoderLimit: Maybe[int]=nothing,  # if there's a new one  #148 (line in Coconut source)
        isDone: bool=False):  # whether the connection is over once all of it is sent  #149 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (controls, fields, bodies, window, maxFrame, encoderLimit, isDone))  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    if not TYPE_CHECKING:  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
        _field_defaults = {"controls": __new__.__defaults__[0], "fields": __new__.__defaults__[1], "bodies": __new__.__defaults__[2], "window": __new__.__defaults__[3], "maxFrame": __new__.__defaults__[4], "encoderLimit": __new__.__defaults__[5], "isDone": __new__.__defaults__[6]}  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('controls', 'fields', 'bodies', 'window', 'maxFrame', 'encoderLimit', 'isDone'))  # if there's a new one  # whether the connection is over once all of it is sent  #142 (line in Coconut source)

class Workers(_coconut.NamedTuple("Workers", [("threads", 'TVar[frozendict[ThreadId, Unit]]'), ("count", 'TVar[int]'), ("isOver", 'TVar[bool]')])):  #154 (line in Coconut source)
    """The threads of applications."""  #159 (line in Coconut source)


    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('threads', 'count', 'isOver')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        threads: TVar[frozendict[ThreadId, Unit]]  #154 (line in Coconut source)
        count: TVar[int]  #154 (line in Coconut source)
        isOver: TVar[bool]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (threads, count, isOver,) = _coconut.data_field_getters(3)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('threads', 'count', 'isOver'))  #154 (line in Coconut source)

class Rates(_coconut.NamedTuple("Rates", [("pings", 'Rate'), ("settings", 'Rate'), ("empties", 'Rate'), ("resets", 'IORef[(_coconut.typing.Tuple[float, float])]')])):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('pings', 'settings', 'empties', 'resets')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        pings: Rate  #162 (line in Coconut source)
        settings: Rate  #162 (line in Coconut source)
        empties: Rate  #162 (line in Coconut source)
        resets: IORef[(_coconut.typing.Tuple[float, float])]  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pings, settings, empties, resets,) = _coconut.data_field_getters(4)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pings', 'settings', 'empties', 'resets'))  #162 (line in Coconut source)


_NEVER: STM[T.Any] = STM.__empty__()  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


class Context(_coconut.NamedTuple("Context", [("isServer", 'bool'), ("config", 'Config'), ("settings", 'Settings'), ("table", 'TVar[Table]'), ("outgoing", 'TVar[Outgoing]'), ("rxFlow", 'TVar[RxFlow]'), ("decoder", 'DynamicTable'), ("encoder", 'DynamicTable'), ("rates", 'Rates'), ("watchdog", 'Watchdog'), ("workers", 'Workers'), ("pingAcked", 'TVar[bytes]'), ("abandoned", 'TVar[bool]'), ("isAcked", 'IORef[bool]'), ("launch", '_coconut.typing.Callable[[Context, Stream, InpObj], None]'), ("scheme", 'bytes'), ("authority", 'bytes'), ("cacheLimit", 'int'), ("giveUp", 'STM[T.Any]')])):  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    """A connection."""  #189 (line in Coconut source)


    __slots__ = ()  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    _coconut_is_data = True  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    __match_args__ = ('isServer', 'config', 'settings', 'table', 'outgoing', 'rxFlow', 'decoder', 'encoder', 'rates', 'watchdog', 'workers', 'pingAcked', 'abandoned', 'isAcked', 'launch', 'scheme', 'authority', 'cacheLimit', 'giveUp')  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    def __eq__(self, other):  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    def __hash__(self):  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        isServer: bool  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        config: Config  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        settings: Settings  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        table: TVar[Table]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        outgoing: TVar[Outgoing]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        rxFlow: TVar[RxFlow]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        decoder: DynamicTable  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        encoder: DynamicTable  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        rates: Rates  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        watchdog: Watchdog  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        workers: Workers  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        pingAcked: TVar[bytes]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        abandoned: TVar[bool]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        isAcked: IORef[bool]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        launch: _coconut.typing.Callable[[Context, Stream, InpObj], None]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        scheme: bytes  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        authority: bytes  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        cacheLimit: int  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        giveUp: STM[T.Any]  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isServer, config, settings, table, outgoing, rxFlow, decoder, encoder, rates, watchdog, workers, pingAcked, abandoned, isAcked, launch, scheme, authority, cacheLimit, giveUp,) = _coconut.data_field_getters(19)  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    def __new__(cls,  #168 (line in Coconut source)
        isServer: bool,  #169 (line in Coconut source)
        config: Config,  #170 (line in Coconut source)
        settings: Settings,  #171 (line in Coconut source)
        table: TVar[Table],  #172 (line in Coconut source)
        outgoing: TVar[Outgoing],  #173 (line in Coconut source)
        rxFlow: TVar[RxFlow],  #174 (line in Coconut source)
        decoder: DynamicTable,  #175 (line in Coconut source)
        encoder: DynamicTable,  #176 (line in Coconut source)
        rates: Rates,  #177 (line in Coconut source)
        watchdog: Watchdog,  #178 (line in Coconut source)
        workers: Workers,  #179 (line in Coconut source)
        pingAcked: TVar[bytes],  #180 (line in Coconut source)
        abandoned: TVar[bool],  #181 (line in Coconut source)
        isAcked: IORef[bool],  # whether the other side knows the settings  #182 (line in Coconut source)
        launch: _coconut.typing.Callable[[Context, Stream, InpObj], None],  #183 (line in Coconut source)
        scheme: bytes=b"",  # a client's  #184 (line in Coconut source)
        authority: bytes=b"",  #185 (line in Coconut source)
        cacheLimit: int=0,  #186 (line in Coconut source)
        giveUp: STM[T.Any]=_NEVER):  # which ends it at once  #187 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (isServer, config, settings, table, outgoing, rxFlow, decoder, encoder, rates, watchdog, workers, pingAcked, abandoned, isAcked, launch, scheme, authority, cacheLimit, giveUp))  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    if not TYPE_CHECKING:  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        _coconut_data_defaults = {15: __new__.__defaults__[0], 16: __new__.__defaults__[1], 17: __new__.__defaults__[2], 18: __new__.__defaults__[3]}  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
        _field_defaults = {"scheme": __new__.__defaults__[0], "authority": __new__.__defaults__[1], "cacheLimit": __new__.__defaults__[2], "giveUp": __new__.__defaults__[3]}  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isServer', 'config', 'settings', 'table', 'outgoing', 'rxFlow', 'decoder', 'encoder', 'rates', 'watchdog', 'workers', 'pingAcked', 'abandoned', 'isAcked', 'launch', 'scheme', 'authority', 'cacheLimit', 'giveUp'))  # whether the other side knows the settings  # a client's  # which ends it at once  #168 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def frame(  #192 (line in Coconut source)
    payload: FramePayload,  #193 (line in Coconut source)
    streamId: StreamId=0,  #194 (line in Coconut source)
    flags: int=0  #195 (line in Coconut source)
    ) -> bytes:  #196 (line in Coconut source)
    return _coconut_tail_call_of(encodeFrame)(  #196 (line in Coconut source)
        EncodeInfo(flags, streamId, nothing), payload)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame)  #192 (line in Coconut source)


def newContext(  #201 (line in Coconut source)
    isServer: bool,  #202 (line in Coconut source)
    config: Config,  #203 (line in Coconut source)
    settings: Settings,  #204 (line in Coconut source)
    connectionWindow: WindowSize,  #205 (line in Coconut source)
    watchdog: Watchdog,  #206 (line in Coconut source)
    launch: _coconut.typing.Callable[[Context, Stream, InpObj], None],  #207 (line in Coconut source)
    **client: T.Any  #208 (line in Coconut source)
    ) -> Context:  #209 (line in Coconut source)
    decoder = unIO(newDynamicTableForDecoding(  #210 (line in Coconut source)
        max(defaultDynamicTableSize, settings.headerTableSize)))  #211 (line in Coconut source)
    unIO(setHeaderListSizeLimit(Just(headerListSizeLimit(settings)), decoder))  #213 (line in Coconut source)
    window = max(defaultWindowSize, connectionWindow)  #214 (line in Coconut source)
    return Context(  #215 (line in Coconut source)
        isServer,  #216 (line in Coconut source)
        config,  #217 (line in Coconut source)
        settings,  #218 (line in Coconut source)
        unIO(newTVarIO(Table(next=2 if isServer else 1))),  #219 (line in Coconut source)
        unIO(newTVarIO(Outgoing(controls=_greeting(isServer, settings, window)))),  #220 (line in Coconut source)
        unIO(newTVarIO(newRxFlow(window))),  #221 (line in Coconut source)
        decoder,  #222 (line in Coconut source)
        unIO(newDynamicTableForEncoding(defaultDynamicTableSize)),  #223 (line in Coconut source)
        Rates(  #224 (line in Coconut source)
            unIO(newRate), unIO(newRate), unIO(newRate), unIO(newIORef((-1.0, 0.0)))),  #225 (line in Coconut source)
        watchdog,  #227 (line in Coconut source)
        Workers(unIO(newTVarIO(_coconut_frozendict())), unIO(newTVarIO(0)), unIO(newTVarIO(False))),  #228 (line in Coconut source)
        unIO(newTVarIO(b"")),  #229 (line in Coconut source)
        unIO(newTVarIO(False)),  #230 (line in Coconut source)
        unIO(newIORef(False)),  #231 (line in Coconut source)
        launch,  #232 (line in Coconut source)
        **client)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newContext)  #201 (line in Coconut source)


def _greeting(isServer: bool, settings: Settings, window: WindowSize) -> _coconut.typing.Sequence[bytes]:  #237 (line in Coconut source)
    return (*(() if isServer else (connectionPreface,)),  #238 (line in Coconut source)
        frame(SettingsFrame(toSettingsList(settings, baseSettings))), *(  #239 (line in Coconut source)
            (frame(WindowUpdateFrame(window - defaultWindowSize)),)  #241 (line in Coconut source)
            if window > defaultWindowSize  #242 (line in Coconut source)
            else ()))  #243 (line in Coconut source)


# What's sent:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greeting)  #237 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def control(ctx: Context, *frames: bytes) -> STM[Unit]:  #251 (line in Coconut source)
    """Sends frames before anything else."""  #252 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(ctx.outgoing, lambda o: o._replace(controls=(*o.controls, *frames)))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(control)  #251 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def sendFields(ctx: Context, fields: Fields) -> STM[Unit]:  #256 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(ctx.outgoing, lambda o: o._replace(fields=(*o.fields, fields)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFields)  #256 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def sendPing(ctx: Context, opaque: bytes) -> STM[Unit]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(control)(  #260 (line in Coconut source)
        ctx, frame(PingFrame(opaque)))  #261 (line in Coconut source)


#: how much of a body waits to be sent, before whoever makes it waits too
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendPing)  #260 (line in Coconut source)


_QUEUED = 65536  #266 (line in Coconut source)


@do  #269 (line in Coconut source)
@_coconut_lazy_annotated  #270 (line in Coconut source)
async def _unless_ended(ctx: Context, stream: Stream) -> STM[Progress]:  #270 (line in Coconut source)
    """A stream's progress, or the exception that it ended with."""  #271 (line in Coconut source)
    progress = await readTVar(stream.progress)  #272 (line in Coconut source)
    _coconut_case_match_to_0 = progress.end  #273 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #274 (line in Coconut source)
    if TYPE_CHECKING:  #274 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #274 (line in Coconut source)
        err = _coconut.unmatched  #274 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #274 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #274 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #274 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #274 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #274 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_2[0]  #274 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #274 (line in Coconut source)
    if _coconut_case_match_check_0:  #274 (line in Coconut source)
        err = _coconut_match_set_name_err  #274 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #274 (line in Coconut source)
        return throwSTM(err)  #275 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #276 (line in Coconut source)
        return STM.__pure__(progress)  #277 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #281 (line in Coconut source)

@do  #280 (line in Coconut source)
@_coconut_lazy_annotated  #281 (line in Coconut source)
async def orGiveUp(stream: Stream, stm: STM[_coconut_typevar_A_0]) -> STM[_coconut_typevar_A_0]:  #281 (line in Coconut source)
    """A transaction, or a RequestGivenUp if it's given up first."""  #282 (line in Coconut source)
    giveUp = await readTVar(stream.giveUp)  #283 (line in Coconut source)
    return (orElse)(stm, giveUp.__bind__(lambda _: throwSTM(RequestGivenUp())))  #284 (line in Coconut source)



@do  #287 (line in Coconut source)
@_coconut_lazy_annotated  #288 (line in Coconut source)
async def sendChunk(ctx: Context, stream: Stream, chunk: bytes) -> STM[Unit]:  #288 (line in Coconut source)
    """Adds to a stream's body, once there's room."""  #289 (line in Coconut source)
    progress = await _unless_ended(ctx, stream)  #290 (line in Coconut source)
    await check(progress.queued < _QUEUED)  #291 (line in Coconut source)
    await writeTVar(  #292 (line in Coconut source)
        stream.progress, progress._replace(queued=progress.queued + len(chunk)))  #293 (line in Coconut source)
    return modifyTVar(ctx.outgoing, _coconut_partial(_with_chunk, stream.streamNumber, chunk))  #295 (line in Coconut source)



@_coconut_tco  #298 (line in Coconut source)
def _with_chunk(sid: StreamId, chunk: bytes, out: Outgoing) -> Outgoing:  #298 (line in Coconut source)
    if sid not in out.bodies:  #299 (line in Coconut source)
        return out  #300 (line in Coconut source)
    body = out.bodies[sid]  #301 (line in Coconut source)
    return _coconut_tail_call_of(out._replace)(  #302 (line in Coconut source)
        bodies=out.bodies | {sid: body._replace(chunks=(*body.chunks, chunk))})  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_chunk)  #298 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def endBody(ctx: Context, stream: Stream, trailers: TokenHeaderList) -> STM[Unit]:  #307 (line in Coconut source)
    """Ends a stream's body."""  #308 (line in Coconut source)
    return _coconut_tail_call_of(_unless_ended(ctx, stream).__bind__)(  #309 (line in Coconut source)
        lambda _: modifyTVar(ctx.outgoing, _coconut_partial(_with_end, stream.streamNumber, trailers)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBody)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def _with_end(sid: StreamId, trailers: TokenHeaderList, out: Outgoing) -> Outgoing:  #314 (line in Coconut source)
    if sid in out.bodies:  #318 (line in Coconut source)
        return _coconut_tail_call_of(out._replace)(  #315 (line in Coconut source)
                bodies=out.bodies | {sid: out.bodies[sid]._replace(trailers=Just(trailers))})  #316 (line in Coconut source)
    return out  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_end)  #314 (line in Coconut source)


@do  #323 (line in Coconut source)
@_coconut_lazy_annotated  #324 (line in Coconut source)
async def untilSent(ctx: Context, stream: Stream) -> STM[Unit]:  #324 (line in Coconut source)
    """Waits until all of a stream's message is sent."""  #325 (line in Coconut source)
    progress = await _unless_ended(ctx, stream)  #326 (line in Coconut source)
    return check((isinstance)(progress.end, Just))  #327 (line in Coconut source)


# Windows:



if TYPE_CHECKING:  #333 (line in Coconut source)
    def _window_update(sid: StreamId, more: Maybe[int]) -> _coconut.typing.Sequence[bytes]:  #333 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #333 (line in Coconut source)
            if _coconut.isinstance(more, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(more, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #333 (line in Coconut source)
                pass  #333 (line in Coconut source)
            else:  #333 (line in Coconut source)
                _coconut.match_must_be_total(more)  #333 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #335 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        if _coconut.isinstance(more, Just):  #335 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(more))[0]  #335 (line in Coconut source)
            return (frame(WindowUpdateFrame(n), sid),)  #335 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #336 (line in Coconut source)
        if _coconut.is_instance(more, _coconut_case_instance_0):  #336 (line in Coconut source)
            return ()  #336 (line in Coconut source)


        raise _coconut.NotImplementedError  #333 (line in Coconut source)
else:  #333 (line in Coconut source)
    @_coconut_match_params('2 sid, more', {"sid": 'StreamId', "more": 'Maybe[int]', "return": '_coconut.typing.Sequence[bytes]'})  #333 (line in Coconut source)
    def _window_update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        if not _coconut_match_check_0:  #335 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sid" not in _coconut_match_kwargs):  #335 (line in Coconut source)
                _coconut_match_set_name_sid = _coconut_match_args[0]  #335 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #335 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #335 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_4[0]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_0 = True  #335 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #335 (line in Coconut source)
                        _coconut_match_check_0 = None  #335 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #335 (line in Coconut source)
            if _coconut_match_check_0:  #335 (line in Coconut source)
                sid = _coconut_match_set_name_sid  #335 (line in Coconut source)
                n = _coconut_match_set_name_n  #335 (line in Coconut source)

                return (frame(WindowUpdateFrame(n), sid),)  #335 (line in Coconut source)

        if not _coconut_match_check_0:  #336 (line in Coconut source)
            if _coconut_match_args_len == 2:  #336 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #336 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_0 = True  #336 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #336 (line in Coconut source)
                        _coconut_match_check_0 = None  #336 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #336 (line in Coconut source)
            if _coconut_match_check_0:  #336 (line in Coconut source)

                return ()  #336 (line in Coconut source)



        if not _coconut_match_check_0:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _window_update', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #333 (line in Coconut source)




@do  #339 (line in Coconut source)
@_coconut_lazy_annotated  #340 (line in Coconut source)
async def creditConnection(ctx: Context, n: int) -> STM[Unit]:  #340 (line in Coconut source)
    """Lets the other side send as much more, on any stream."""  #341 (line in Coconut source)
    flow = await readTVar(ctx.rxFlow)  #342 (line in Coconut source)
    new, more = maybeOpenRxWindow(n, FCTWindowUpdate(), flow)  #343 (line in Coconut source)
    await writeTVar(ctx.rxFlow, new)  #344 (line in Coconut source)
    return (  #345 (line in Coconut source)
        control(ctx, *_window_update(0, more))  #346 (line in Coconut source)
        if (isinstance)(more, Just)  #347 (line in Coconut source)
        else STM.__pure__(()))  #348 (line in Coconut source)



def isCreditedOnArrival(ctx: Context, stream: Stream) -> bool:  #352 (line in Coconut source)
    """
    Whether what comes on a stream doesn't count against the connection's
    window: a pushed one, that maybe nobody reads.
    """  #356 (line in Coconut source)
    return not ctx.isServer and stream.streamNumber % 2 == 0  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCreditedOnArrival)  #352 (line in Coconut source)


@do  #360 (line in Coconut source)
@_coconut_lazy_annotated  #361 (line in Coconut source)
async def credit(ctx: Context, stream: Stream, n: int) -> STM[Unit]:  #361 (line in Coconut source)
    """Lets the other side send as much more, on a stream."""  #362 (line in Coconut source)
    incoming = await readTVar(stream.incoming)  #363 (line in Coconut source)
    new, more = maybeOpenRxWindow(n, FCTWindowUpdate(), incoming.flow)  #364 (line in Coconut source)
    if incoming.isOpen:  #365 (line in Coconut source)
        await writeTVar(stream.incoming, incoming._replace(flow=new))  #366 (line in Coconut source)
        if (isinstance)(more, Just):  #367 (line in Coconut source)
            await control(ctx, *_window_update(stream.streamNumber, more))  #368 (line in Coconut source)
    return (  #369 (line in Coconut source)
        STM.__pure__(())  #370 (line in Coconut source)
        if isCreditedOnArrival(ctx, stream)  #371 (line in Coconut source)
        else creditConnection(ctx, n))  #372 (line in Coconut source)


# Streams:



@do  #379 (line in Coconut source)
@_coconut_lazy_annotated  #380 (line in Coconut source)
async def openStream(  #380 (line in Coconut source)
    ctx: Context,  #381 (line in Coconut source)
    sid: StreamId,  #382 (line in Coconut source)
    sends: bool,  #383 (line in Coconut source)
    receives: bool,  #384 (line in Coconut source)
    method: _coconut.typing.Optional[bytes]=None  #385 (line in Coconut source)
    ) -> STM[Stream]:  #386 (line in Coconut source)
    table = await readTVar(ctx.table)  #387 (line in Coconut source)
    flow = newRxFlow(ctx.settings.initialWindowSize)  #388 (line in Coconut source)
    stream = Stream(  #389 (line in Coconut source)
        sid,  #390 (line in Coconut source)
        await newTVar(Incoming(flow, isOpen=receives)),  #391 (line in Coconut source)
        await newTVar(Progress(end=nothing if sends else Just(Right(())))),  #392 (line in Coconut source)
        await newTVar(STM.__empty__()),  #393 (line in Coconut source)
        IORef(nothing),  #394 (line in Coconut source)
        method)  #395 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(streams=table.streams | {sid: stream}))  #397 (line in Coconut source)
    if sends:  #398 (line in Coconut source)
        await modifyTVar(  #399 (line in Coconut source)
            ctx.outgoing, _coconut_partial(_with_body, sid, Body(table.peer.initialWindowSize)))  #400 (line in Coconut source)
    return STM.__pure__(stream)  #402 (line in Coconut source)



@_coconut_tco  #405 (line in Coconut source)
def _with_body(sid: StreamId, body: Body, out: Outgoing) -> Outgoing:  #405 (line in Coconut source)
    return _coconut_tail_call_of(out._replace)(  #405 (line in Coconut source)
        bodies=out.bodies | {sid: body})  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #405 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def without(table: Table, sid: StreamId) -> Table:  #410 (line in Coconut source)
    return _coconut_tail_call_of(table._replace)(  #410 (line in Coconut source)
        streams=frozendict({n: s for n, s in table.streams.items() if n != sid}))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(without)  #410 (line in Coconut source)


@do  #415 (line in Coconut source)
@_coconut_lazy_annotated  #416 (line in Coconut source)
async def endIncoming(  #416 (line in Coconut source)
    ctx: Context,  #417 (line in Coconut source)
    stream: Stream,  #418 (line in Coconut source)
    change: _coconut.typing.Callable[[Incoming], Incoming]  #419 (line in Coconut source)
    ) -> STM[Unit]:  #420 (line in Coconut source)
    """What a stream's last frame changes."""  #421 (line in Coconut source)
    await modifyTVar(stream.incoming, lambda i: change(i)._replace(isOpen=False))  #422 (line in Coconut source)
    out = await readTVar(ctx.outgoing)  #423 (line in Coconut source)
    return (  #424 (line in Coconut source)
        STM.__pure__(())  #425 (line in Coconut source)
        if stream.streamNumber in out.bodies  #426 (line in Coconut source)
        else modifyTVar(ctx.table, _coconut_complex_partial(without, {1: stream.streamNumber}, 2, ())))  #427 (line in Coconut source)


#: how many streams that were reset are remembered

_RESETS = 1000  #432 (line in Coconut source)


@do  #435 (line in Coconut source)
@_coconut_lazy_annotated  #436 (line in Coconut source)
async def closeStream(  #436 (line in Coconut source)
    ctx: Context,  #437 (line in Coconut source)
    stream: Stream,  #438 (line in Coconut source)
    err: BaseException,  #439 (line in Coconut source)
    reset: Maybe[ErrorCode]  #440 (line in Coconut source)
    ) -> STM[Unit]:  #441 (line in Coconut source)
    """Ends both sides of a stream, if it isn't over, and maybe tells the other side."""  #442 (line in Coconut source)
    sid = stream.streamNumber  #443 (line in Coconut source)
    table = await readTVar(ctx.table)  #444 (line in Coconut source)
    if sid not in table.streams:  #445 (line in Coconut source)
        return STM.__pure__(())  #446 (line in Coconut source)
    out = await readTVar(ctx.outgoing)  #447 (line in Coconut source)
    await writeTVar(ctx.table, without(table, sid)._replace(  #448 (line in Coconut source)
        resets=(*table.resets, sid)[-_RESETS:]  #449 (line in Coconut source)
        if (isinstance)(reset, Just)  #450 (line in Coconut source)
        else table.resets))  #451 (line in Coconut source)
    await writeTVar(ctx.outgoing, _cancelled(out, sid, reset))  #453 (line in Coconut source)
    await modifyTVar(stream.incoming, _coconut_partial(_failed, err))  #454 (line in Coconut source)
    await modifyTVar(stream.progress, _coconut_partial(_stopped, err))  #455 (line in Coconut source)
    return closeStreams(ctx, [  #456 (line in Coconut source)
        table.streams[fields.streamId]  #457 (line in Coconut source)
        for fields in out.fields  #458 (line in Coconut source)
        if fields.parent == Just(sid) and fields.streamId in table.streams]  #459 (line in Coconut source)
        , err)  #460 (line in Coconut source)



def closeStreams(ctx: Context, streams: _coconut.typing.Sequence[Stream], err: BaseException) -> STM[Unit]:  #463 (line in Coconut source)
    """Ends streams without telling the other side."""  #464 (line in Coconut source)
    return reduce(  #465 (line in Coconut source)
        lambda before, stream: before.__bind__(lambda _: closeStream(ctx, stream, err, nothing)),  #466 (line in Coconut source)
        streams,  #467 (line in Coconut source)
        STM.__pure__(()))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeStreams)  #463 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _failed(err: BaseException, incoming: Incoming) -> Incoming:  #472 (line in Coconut source)
    return _coconut_tail_call_of(incoming._replace)(  #472 (line in Coconut source)
        isOpen=False,  #473 (line in Coconut source)
        message=Just(  #474 (line in Coconut source)
            Left(err)  #475 (line in Coconut source)
        ) if (isinstance)(incoming.message, Nothing) else incoming.message,  #476 (line in Coconut source)
        end=Just(Left(err)) if (isinstance)(incoming.end, Nothing) else incoming.end)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #472 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def _stopped(err: BaseException, progress: Progress) -> Progress:  #481 (line in Coconut source)
    if (isinstance)(progress.end, Nothing):  #483 (line in Coconut source)
        return _coconut_tail_call_of(progress._replace)(end=Just(Left(err)))  #482 (line in Coconut source)
    return progress  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _cancelled(out: Outgoing, sid: StreamId, reset: Maybe[ErrorCode]) -> Outgoing:  #488 (line in Coconut source)
    isUnknown = any([fields.streamId == sid and fields.isFirst for fields in out.fields])  #489 (line in Coconut source)
    return _coconut_tail_call_of(out._replace)(  #490 (line in Coconut source)
        controls=(  #491 (line in Coconut source)
            (*out.controls, frame(RSTStreamFrame(reset.x), sid))  #492 (line in Coconut source)
            if (isinstance)(reset, Just) and not isUnknown  #493 (line in Coconut source)
            else out.controls),  #494 (line in Coconut source)
        fields=[  #496 (line in Coconut source)
            fields  #497 (line in Coconut source)
            for fields in out.fields  #498 (line in Coconut source)
            if fields.streamId != sid and fields.parent != Just(sid)],  #499 (line in Coconut source)
        bodies=frozendict({n: body for n, body in out.bodies.items() if n != sid}))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cancelled)  #488 (line in Coconut source)


@do  #505 (line in Coconut source)
@_coconut_lazy_annotated  #506 (line in Coconut source)
async def endStreams(ctx: Context, err: BaseException) -> STM[Unit]:  #506 (line in Coconut source)
    """Ends everything, for everybody who waits for it."""  #507 (line in Coconut source)
    table = await readTVar(ctx.table)  #508 (line in Coconut source)
    await closeStreams(ctx, list(table.streams.values()), err)  #509 (line in Coconut source)
    return modifyTVar(  #510 (line in Coconut source)
        ctx.table,  #511 (line in Coconut source)
        lambda t: t._replace(  #512 (line in Coconut source)
            end=Just(err) if (isinstance)(t.end, Nothing) else t.end, isStopping=True))  #513 (line in Coconut source)


# Reading a message:



@do  #521 (line in Coconut source)
@_coconut_lazy_annotated  #522 (line in Coconut source)
async def nextChunk(ctx: Context, stream: Stream) -> STM[(_coconut.typing.Tuple[bytes, bool])]:  #522 (line in Coconut source)
    """The next piece of a stream's body, and whether it's the last."""  #523 (line in Coconut source)
    incoming = await readTVar(stream.incoming)  #524 (line in Coconut source)
    if incoming.chunks:  #525 (line in Coconut source)
        chunk, rest = incoming.chunks[0], incoming.chunks[1:]  #526 (line in Coconut source)
        await writeTVar(stream.incoming, incoming._replace(chunks=rest))  #527 (line in Coconut source)
        await credit(ctx, stream, len(chunk))  #528 (line in Coconut source)
        return STM.__pure__((chunk, not rest and incoming.end == Just(Right(()))))  #529 (line in Coconut source)
    _coconut_case_match_to_1 = incoming.end  #530 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_sentinel  #531 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #531 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #531 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #531 (line in Coconut source)
        if TYPE_CHECKING:  #531 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #531 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #531 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #531 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #531 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_temp_7[0]  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #531 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #531 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #531 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #531 (line in Coconut source)
        return STM.__pure__((b"", True))  #532 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #533 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #533 (line in Coconut source)
            if TYPE_CHECKING:  #533 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #533 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #533 (line in Coconut source)
                err = _coconut.unmatched  #533 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #533 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #533 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #533 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10[0]  #533 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #533 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #533 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #533 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_12[0]  #533 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #533 (line in Coconut source)
            if _coconut_case_match_check_1:  #533 (line in Coconut source)
                err = _coconut_match_set_name_err  #533 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #533 (line in Coconut source)
            return throwSTM(err)  #534 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #535 (line in Coconut source)
        if TYPE_CHECKING:  #535 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #535 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #535 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #535 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #535 (line in Coconut source)
                _coconut_case_match_check_1 = True  #535 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #535 (line in Coconut source)
            return STM.__empty__()  #536 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #530 (line in Coconut source)
        if TYPE_CHECKING:  #530 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #530 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #530 (line in Coconut source)
                _coconut.match_already_handled()  #530 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #530 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #530 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #530 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #530 (line in Coconut source)
                    _coconut.match_already_handled()  #530 (line in Coconut source)
                else:  #530 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #530 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #530 (line in Coconut source)
            else:  #530 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #530 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #530 (line in Coconut source)
            assert not _coconut.isinstance(incoming.end, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #530 (line in Coconut source)


@do  #539 (line in Coconut source)
@_coconut_lazy_annotated  #540 (line in Coconut source)
async def stopReading(ctx: Context, stream: Stream) -> STM[Unit]:  #540 (line in Coconut source)
    """Throws away what's left of a stream's body, now and when it comes."""  #541 (line in Coconut source)
    incoming = await readTVar(stream.incoming)  #542 (line in Coconut source)
    await writeTVar(stream.incoming, incoming._replace(  #543 (line in Coconut source)
        chunks=(),  #544 (line in Coconut source)
        isDiscarding=True,  #545 (line in Coconut source)
        end=Just(  #546 (line in Coconut source)
            Left(StreamCancelled())  #547 (line in Coconut source)
        ) if (isinstance)(incoming.end, Nothing) else incoming.end))  #548 (line in Coconut source)
    return credit(ctx, stream, sum([len(chunk) for chunk in incoming.chunks]))  #550 (line in Coconut source)


# Threads:



def spawn(ctx: Context, action: IO[T.Any]) -> None:  #556 (line in Coconut source)
    """Runs an action of an application's, as long as the connection lasts."""  #557 (line in Coconut source)
    unIO(atomically(modifyTVar(ctx.workers.count, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #558 (line in Coconut source)
    unIO(mask_(forkIOWithUnmask(  #559 (line in Coconut source)
        lambda unmask:  #560 (line in Coconut source)
        (finally_)(  #561 (line in Coconut source)
        _working(ctx.workers, unmask(action)),  #560 (line in Coconut source)
        atomically(modifyTVar(ctx.workers.count, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))))))))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #556 (line in Coconut source)


@do  #565 (line in Coconut source)
@_coconut_lazy_annotated  #566 (line in Coconut source)
async def _working(workers: Workers, action: IO[T.Any]) -> IO[T.Any]:  #566 (line in Coconut source)
    me = await myThreadId  #567 (line in Coconut source)
    isOver = await atomically(_registered(workers, me))  #568 (line in Coconut source)
    return (  #569 (line in Coconut source)
        IO.__pure__(())  #570 (line in Coconut source)
        if isOver  #571 (line in Coconut source)
        else (finally_)(action, atomically(modifyTVar(workers.threads, _coconut_partial(_less, me)))))  #572 (line in Coconut source)



@do  #576 (line in Coconut source)
@_coconut_lazy_annotated  #577 (line in Coconut source)
async def _registered(workers: Workers, me: ThreadId) -> STM[bool]:  #577 (line in Coconut source)
    await modifyTVar(workers.threads, lambda threads: threads | {me: ()})  #578 (line in Coconut source)
    return readTVar(workers.isOver)  #579 (line in Coconut source)



@_coconut_tco  #582 (line in Coconut source)
def _less(  #582 (line in Coconut source)
    me: ThreadId,  #583 (line in Coconut source)
    threads: frozendict[ThreadId, Unit]  #584 (line in Coconut source)
    ) -> frozendict[ThreadId, Unit]:  #585 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({thread: () for thread in threads if thread != me})  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_less)  #582 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def within(microseconds: int, stm: STM[T.Any]) -> bool:  #590 (line in Coconut source)
    """Waits for a transaction, but not for longer, and says whether it was in time."""  #591 (line in Coconut source)
    late = unIO(registerDelay(microseconds))  #592 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(  #593 (line in Coconut source)
        (orElse)(  #595 (line in Coconut source)
        stm.__fmap__(const(True)),  #594 (line in Coconut source)
        readTVar(late).__bind__(check).__fmap__(const(False)))))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #590 (line in Coconut source)


def stopWorkers(ctx: Context) -> None:  #599 (line in Coconut source)
    """Gives applications a second to end by themselves, and then ends them."""  #600 (line in Coconut source)
    over = readTVar(ctx.workers.count).__bind__(lambda n: check(n == 0))  #601 (line in Coconut source)
    if unIO(atomically(readTVar(ctx.workers.count))) == 0 or within(1000000, over):  #602 (line in Coconut source)
        return  #603 (line in Coconut source)
    unIO(atomically(writeTVar(ctx.workers.isOver, True)))  #604 (line in Coconut source)
    # (each from a thread of its own, since killThread waits until it's done)
    consume(  #606 (line in Coconut source)
        (unIO(forkIO(killThread(thread)))  #607 (line in Coconut source)
        for thread in unIO(atomically(readTVar(ctx.workers.threads)))))  #608 (line in Coconut source)
    within(5000000, over)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopWorkers)  #599 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def goAway(  #613 (line in Coconut source)
    ctx: Context,  #614 (line in Coconut source)
    last: StreamId,  #615 (line in Coconut source)
    code: ErrorCode,  #616 (line in Coconut source)
    message: bytes  #617 (line in Coconut source)
    ) -> bytes:  #618 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #618 (line in Coconut source)
        GoAwayFrame(last, code, message))  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(goAway)  #613 (line in Coconut source)
