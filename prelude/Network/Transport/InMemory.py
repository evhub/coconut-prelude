#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63eab212

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Network/Transport/InMemory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Transport.InMemory (the network-transport-inmemory package): end points
that are all in this program, for tests, and for processes on one machine.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #12 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
from prelude.Network.Transport import Connection  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectErrorCode  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectFailed  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectHints  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectionClosed  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectionId  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectionOpened  #18 (line in Coconut source)
from prelude.Network.Transport import ConnectNotFound  #18 (line in Coconut source)
from prelude.Network.Transport import EndPoint  #18 (line in Coconut source)
from prelude.Network.Transport import EndPointAddress  #18 (line in Coconut source)
from prelude.Network.Transport import EndPointClosed  #18 (line in Coconut source)
from prelude.Network.Transport import ErrorEvent  #18 (line in Coconut source)
from prelude.Network.Transport import Event  #18 (line in Coconut source)
from prelude.Network.Transport import EventConnectionLost  #18 (line in Coconut source)
from prelude.Network.Transport import NewEndPointErrorCode  #18 (line in Coconut source)
from prelude.Network.Transport import NewEndPointFailed  #18 (line in Coconut source)
from prelude.Network.Transport import Received  #18 (line in Coconut source)
from prelude.Network.Transport import Reliability  #18 (line in Coconut source)
from prelude.Network.Transport import ReliableOrdered  #18 (line in Coconut source)
from prelude.Network.Transport import SendClosed  #18 (line in Coconut source)
from prelude.Network.Transport import SendErrorCode  #18 (line in Coconut source)
from prelude.Network.Transport import SendFailed  #18 (line in Coconut source)
from prelude.Network.Transport import Transport  #18 (line in Coconut source)
from prelude.Network.Transport import TransportError  #18 (line in Coconut source)


class _coconut_union__Status(_coconut.union_base):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Open], _coconut.typing.Type[_Closed], _coconut.typing.Type[_Failed]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Status]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('_Open', '_Closed', '_Failed')  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Status = _coconut.class_named(_coconut_py_str('_Status'))(_coconut_union__Status)  #46 (line in Coconut source)
class _Open(_coconut_union__Status, _coconut.collections.namedtuple("_Open", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class _Closed(_coconut_union__Status, _coconut.collections.namedtuple("_Closed", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class _Failed(_coconut_union__Status, _coconut.collections.namedtuple("_Failed", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)



if TYPE_CHECKING:  #46 (line in Coconut source)
    _Status: _coconut.typing.TypeAlias = _Open | _Closed | _Failed  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union__Status.__union_variants__ = (_Open, _Closed, _Failed)  #46 (line in Coconut source)
    _coconut_union__Status.__union__ = _coconut_union__Status  #46 (line in Coconut source)
    _Status = _coconut_union__Status  #46 (line in Coconut source)

class _Conn(_coconut.NamedTuple("_Conn", [("number", 'ConnectionId'), ("theirs", '_End'), ("status", 'TVar[_Status]')])):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('number', 'theirs', 'status')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        number: ConnectionId  #52 (line in Coconut source)
        theirs: _End  #52 (line in Coconut source)
        status: TVar[_Status]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, theirs, status,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'theirs', 'status'))  #52 (line in Coconut source)


# (is_open, the connections that this end made, and the number of the last one made to it)
class _End(_coconut.NamedTuple("_End", [("address", 'EndPointAddress'), ("events", 'TQueue[Event]'), ("is_open", 'TVar[bool]'), ("outgoing", 'TVar[T.Tuple[_Conn, ...]]'), ("last", 'TVar[int]')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('address', 'events', 'is_open', 'outgoing', 'last')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        address: EndPointAddress  #56 (line in Coconut source)
        events: TQueue[Event]  #56 (line in Coconut source)
        is_open: TVar[bool]  #56 (line in Coconut source)
        outgoing: TVar[T.Tuple[_Conn, ...]]  #56 (line in Coconut source)
        last: TVar[int]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address, events, is_open, outgoing, last,) = _coconut.data_field_getters(5)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #63 (line in Coconut source)
        return self is other  #63 (line in Coconut source)

    def __hash__(self) -> int:  #64 (line in Coconut source)
        return id(self)  #64 (line in Coconut source)


    # (the end points, by their addresses, or None once the transport is closed)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address', 'events', 'is_open', 'outgoing', 'last'))  #64 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    _Ends = _coconut.TypeAliasType("_Ends", 'TVar[_coconut.typing.Optional[T.Mapping[EndPointAddress, _End]]]')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    _Ends = _coconut_type_alias('_Ends', 'TVar[_coconut.typing.Optional[T.Mapping[EndPointAddress, _End]]]', _coconut.globals())  #68 (line in Coconut source)



class TransportInternals(_coconut.NamedTuple("TransportInternals", [("ends", '_Ends'), ("last", 'TVar[int]')])):  #71 (line in Coconut source)
    """
    newtype TransportInternals
    """  #74 (line in Coconut source)


    #: createTransport :: IO Transport
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('ends', 'last')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        ends: _Ends  #71 (line in Coconut source)
        last: TVar[int]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ends, last,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ends', 'last'))  #71 (line in Coconut source)

createTransport: IO[Transport] = newTVarIO(frozendict()).__bind__(  #78 (line in Coconut source)
    lambda ends: newTVarIO(0).__fmap__(lambda last: _transport(ends, last)))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


#: createTransportExposeInternals :: IO (Transport, TransportInternals)
#: -- with what breakConnection needs, to see what a program does about it
createTransportExposeInternals: IO[(_coconut.typing.Tuple[Transport, TransportInternals])] = (  #85 (line in Coconut source)
    newTVarIO(frozendict()).__bind__(  #86 (line in Coconut source)
        lambda ends: newTVarIO(0).__fmap__(  #87 (line in Coconut source)
            lambda last: (_transport(ends, last), TransportInternals(ends, last)))))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _transport(ends: _Ends, last: TVar[int]) -> Transport:  #94 (line in Coconut source)
    return _coconut_tail_call_of(Transport)(  #94 (line in Coconut source)
        newEndPoint=atomically(_new_end(ends, last)),  #95 (line in Coconut source)
        closeTransport=atomically(_close_all(ends)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transport)  #94 (line in Coconut source)


@do  #100 (line in Coconut source)
@_coconut_lazy_annotated  #101 (line in Coconut source)
async def _close_all(ends: _Ends) -> STM[Unit]:  #101 (line in Coconut source)
    known = await readTVar(ends)  #102 (line in Coconut source)
    await mapM_(_coconut_partial(_close_end, ends), (({} if known is None else known)).values())  #103 (line in Coconut source)
    return writeTVar(ends, None)  #104 (line in Coconut source)



@do  #107 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
async def _new_end(  #108 (line in Coconut source)
    ends: _Ends,  #109 (line in Coconut source)
    last: TVar[int]  #110 (line in Coconut source)
    ) -> STM[Either[TransportError[NewEndPointErrorCode], EndPoint]]:  #111 (line in Coconut source)
    known = await readTVar(ends)  #112 (line in Coconut source)
    if known is None:  #113 (line in Coconut source)
        return STM.__pure__(  #114 (line in Coconut source)
            Left(TransportError(NewEndPointFailed(), "Transport closed")))  #115 (line in Coconut source)
    number = await readTVar(last)  #117 (line in Coconut source)
    await writeTVar(last, number + 1)  #118 (line in Coconut source)
    end = _End(  #119 (line in Coconut source)
        EndPointAddress(str(number + 1).encode()),  #120 (line in Coconut source)
        await newTQueue,  #121 (line in Coconut source)
        await newTVar(True),  #122 (line in Coconut source)
        await newTVar(()),  #123 (line in Coconut source)
        await newTVar(0))  #124 (line in Coconut source)
    await writeTVar(ends, frozendict({**known, end.address: end}))  #126 (line in Coconut source)
    return STM.__pure__(Right(EndPoint(  #127 (line in Coconut source)
        receive=atomically((orElse)(readTQueue(end.events), _if_closed(end))),  #128 (line in Coconut source)
        address=end.address,  #129 (line in Coconut source)
        connect=lambda address, reliability, hints: (  #130 (line in Coconut source)
            atomically(_connect(ends, end, address, reliability, hints))),  #131 (line in Coconut source)
        closeEndPoint=atomically(_close_end(ends, end)))))  #133 (line in Coconut source)



@do  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
async def _if_closed(end: _End) -> STM[T.Any]:  #138 (line in Coconut source)
    is_open = await readTVar(end.is_open)  #139 (line in Coconut source)
    return STM.__empty__() if is_open else throwSTM(OSError("Channel is closed."))  #140 (line in Coconut source)



@do  #143 (line in Coconut source)
@_coconut_lazy_annotated  #144 (line in Coconut source)
async def _close_end(ends: _Ends, end: _End) -> STM[Unit]:  #144 (line in Coconut source)
    if not await readTVar(end.is_open):  #145 (line in Coconut source)
        return STM.__pure__(())  #146 (line in Coconut source)
    await writeTVar(end.is_open, False)  #147 (line in Coconut source)
    await mapM_(_close, await readTVar(end.outgoing))  #148 (line in Coconut source)
    await writeTQueue(end.events, EndPointClosed())  #149 (line in Coconut source)
    known = await readTVar(ends)  #150 (line in Coconut source)
    return writeTVar(ends, frozendict(  #151 (line in Coconut source)
        ((address, e) for address, e in (({} if known is None else known)).items() if e is not end)))  #152 (line in Coconut source)



@do  #156 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
async def _connect(  #157 (line in Coconut source)
    ends: _Ends,  #158 (line in Coconut source)
    ours: _End,  #159 (line in Coconut source)
    address: EndPointAddress,  #160 (line in Coconut source)
    _reliability: Reliability,  #161 (line in Coconut source)
    _hints: ConnectHints  #162 (line in Coconut source)
    ) -> STM[Either[TransportError[ConnectErrorCode], Connection]]:  #163 (line in Coconut source)
    known = await readTVar(ends)  #164 (line in Coconut source)
    if known is None or not await readTVar(ours.is_open):  #165 (line in Coconut source)
        return STM.__pure__(Left(TransportError(ConnectFailed(), "Endpoint closed")))  #166 (line in Coconut source)
    theirs = known.get(address)  #167 (line in Coconut source)
    if theirs is None:  #168 (line in Coconut source)
        return STM.__pure__(  #169 (line in Coconut source)
            Left(TransportError(ConnectNotFound(), "Endpoint not found")))  #170 (line in Coconut source)
    number = (await readTVar(theirs.last)) + 1  #172 (line in Coconut source)
    await writeTVar(theirs.last, number)  #173 (line in Coconut source)
    conn = _Conn(number, theirs, await newTVar(_Open()))  #174 (line in Coconut source)
    await writeTVar(ours.outgoing, (*await readTVar(ours.outgoing), conn))  #175 (line in Coconut source)
    await writeTQueue(  #176 (line in Coconut source)
        theirs.events, ConnectionOpened(number, ReliableOrdered(), ours.address))  #177 (line in Coconut source)
    return STM.__pure__(Right(Connection(  #179 (line in Coconut source)
        send=lambda payload: atomically(_send(conn, list(payload))),  #180 (line in Coconut source)
        close=atomically(_close_one(ours, conn)))))  #181 (line in Coconut source)



@do  #185 (line in Coconut source)
@_coconut_lazy_annotated  #186 (line in Coconut source)
async def _send(  #186 (line in Coconut source)
    conn: _Conn,  #187 (line in Coconut source)
    payload: _coconut.typing.Sequence[bytes]  #188 (line in Coconut source)
    ) -> STM[Either[TransportError[SendErrorCode], Unit]]:  #189 (line in Coconut source)
    status = await readTVar(conn.status)  #190 (line in Coconut source)
    if status == _Closed():  #191 (line in Coconut source)
        return STM.__pure__(Left(TransportError(SendClosed(), "Connection closed")))  #192 (line in Coconut source)
    if status == _Failed() or not await readTVar(conn.theirs.is_open):  #193 (line in Coconut source)
        return STM.__pure__(Left(TransportError(SendFailed(), "Endpoint closed")))  #194 (line in Coconut source)
    return writeTQueue(conn.theirs.events, Received(conn.number, payload)).__fmap__(  #195 (line in Coconut source)
        Right)  #196 (line in Coconut source)



@do  #200 (line in Coconut source)
@_coconut_lazy_annotated  #201 (line in Coconut source)
async def _close(conn: _Conn) -> STM[Unit]:  #201 (line in Coconut source)
    if await readTVar(conn.status) != _Open():  #202 (line in Coconut source)
        return STM.__pure__(())  #203 (line in Coconut source)
    await writeTVar(conn.status, _Closed())  #204 (line in Coconut source)
    return writeTQueue(conn.theirs.events, ConnectionClosed(conn.number))  #205 (line in Coconut source)



@do  #208 (line in Coconut source)
@_coconut_lazy_annotated  #209 (line in Coconut source)
async def _close_one(ours: _End, conn: _Conn) -> STM[Unit]:  #209 (line in Coconut source)
    await _close(conn)  #210 (line in Coconut source)
    known = await readTVar(ours.outgoing)  #211 (line in Coconut source)
    return writeTVar(ours.outgoing, tuple((c for c in known if c is not conn)))  #212 (line in Coconut source)



@_coconut_tco  #215 (line in Coconut source)
def breakConnection(  #215 (line in Coconut source)
    internals: TransportInternals,  #216 (line in Coconut source)
    us: EndPointAddress,  #217 (line in Coconut source)
    them: EndPointAddress,  #218 (line in Coconut source)
    message: str  #219 (line in Coconut source)
    ) -> IO[Unit]:  #220 (line in Coconut source)
    """
    breakConnection :: TransportInternals -> EndPointAddress -> EndPointAddress -> String -> IO ()
    -- lose the connections between two end points, as a network might
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_break(internals, us, them, message))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakConnection)  #215 (line in Coconut source)


@do  #228 (line in Coconut source)
@_coconut_lazy_annotated  #229 (line in Coconut source)
async def _break(  #229 (line in Coconut source)
    internals: TransportInternals,  #230 (line in Coconut source)
    us: EndPointAddress,  #231 (line in Coconut source)
    them: EndPointAddress,  #232 (line in Coconut source)
    message: str  #233 (line in Coconut source)
    ) -> STM[Unit]:  #234 (line in Coconut source)
    known = ({} if (__coconut_none_coalesce_0__ := (await readTVar(internals.ends))) is None else __coconut_none_coalesce_0__)  #235 (line in Coconut source)
    return mapM_(lambda pair: _break_one(known[pair[0]], pair[1], message), [  #236 (line in Coconut source)
        (a, b) for a, b in [(us, them), (them, us)] if a in known and us != them])  #237 (line in Coconut source)



@do  #241 (line in Coconut source)
@_coconut_lazy_annotated  #242 (line in Coconut source)
async def _break_one(end: _End, them: EndPointAddress, message: str) -> STM[Unit]:  #242 (line in Coconut source)
    outgoing = await readTVar(end.outgoing)  #243 (line in Coconut source)
    await mapM_(  #244 (line in Coconut source)
        lambda conn: writeTVar(conn.status, _Failed()),  #245 (line in Coconut source)
        [conn for conn in outgoing if conn.theirs.address == them])  #246 (line in Coconut source)
    await writeTVar(end.outgoing, tuple((c for c in outgoing if c.theirs.address != them)))  #248 (line in Coconut source)
    return writeTQueue(  #249 (line in Coconut source)
        end.events, ErrorEvent(TransportError(EventConnectionLost(them), message)))  #250 (line in Coconut source)



__all__ = [  #254 (line in Coconut source)
    "createTransport",  #255 (line in Coconut source)
    "createTransportExposeInternals",  #256 (line in Coconut source)
    "breakConnection",  #257 (line in Coconut source)
    "TransportInternals"]  #258 (line in Coconut source)
