#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4358e88c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/Socket/Info.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Socket.Info (the network package): finding the addresses of names, and
the names of addresses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import socket as _socket  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Network.Socket.Types import AF_UNSPEC  #12 (line in Coconut source)
from prelude.Network.Socket.Types import Family  #12 (line in Coconut source)
from prelude.Network.Socket.Types import HostName  #12 (line in Coconut source)
from prelude.Network.Socket.Types import NoSocketType  #12 (line in Coconut source)
from prelude.Network.Socket.Types import ProtocolNumber  #12 (line in Coconut source)
from prelude.Network.Socket.Types import ServiceName  #12 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #12 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet  #12 (line in Coconut source)
from prelude.Network.Socket.Types import SocketType  #12 (line in Coconut source)
from prelude.Network.Socket.Types import _from_python  #12 (line in Coconut source)
from prelude.Network.Socket.Types import _to_python  #12 (line in Coconut source)
from prelude.Network.Socket.Types import defaultProtocol  #12 (line in Coconut source)


@deriving(Read)  #28 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AddrInfoFlag'))  #29 (line in Coconut source)
class _coconut_union_AddrInfoFlag(_coconut.union_base):  #29 (line in Coconut source)
    """
    data AddrInfoFlag
    -- AI_ADDRCONFIG: only kinds of addresses that this system has
    -- AI_ALL: with AI_V4MAPPED, IPv4 addresses as well as IPv6 ones
    -- AI_CANONNAME: find the host's official name
    -- AI_NUMERICHOST, AI_NUMERICSERV: don't look up the host, or the service
    -- AI_PASSIVE: without a host, an address for servers (which is any)
    -- AI_V4MAPPED: IPv4 addresses, written as IPv6 ones, if there are no others
    """  #38 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AI_ADDRCONFIG], _coconut.typing.Type[AI_ALL], _coconut.typing.Type[AI_CANONNAME], _coconut.typing.Type[AI_NUMERICHOST], _coconut.typing.Type[AI_NUMERICSERV], _coconut.typing.Type[AI_PASSIVE], _coconut.typing.Type[AI_V4MAPPED]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AddrInfoFlag]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('AI_ADDRCONFIG', 'AI_ALL', 'AI_CANONNAME', 'AI_NUMERICHOST', 'AI_NUMERICSERV', 'AI_PASSIVE', 'AI_V4MAPPED')  #29 (line in Coconut source)
class AI_ADDRCONFIG(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_ADDRCONFIG", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class AI_ALL(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_ALL", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class AI_CANONNAME(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_CANONNAME", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class AI_NUMERICHOST(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_NUMERICHOST", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class AI_NUMERICSERV(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_NUMERICSERV", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class AI_PASSIVE(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_PASSIVE", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class AI_V4MAPPED(_coconut_union_AddrInfoFlag, _coconut.collections.namedtuple("AI_V4MAPPED", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



if TYPE_CHECKING:  #29 (line in Coconut source)
    AddrInfoFlag: _coconut.typing.TypeAlias = AI_ADDRCONFIG | AI_ALL | AI_CANONNAME | AI_NUMERICHOST | AI_NUMERICSERV | AI_PASSIVE | AI_V4MAPPED  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_AddrInfoFlag.__union_variants__ = (AI_ADDRCONFIG, AI_ALL, AI_CANONNAME, AI_NUMERICHOST, AI_NUMERICSERV, AI_PASSIVE, AI_V4MAPPED)  #29 (line in Coconut source)
    _coconut_union_AddrInfoFlag.__union__ = _coconut_union_AddrInfoFlag  #29 (line in Coconut source)
    AddrInfoFlag = _coconut_union_AddrInfoFlag  #29 (line in Coconut source)

@deriving(Read)  #48 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('NameInfoFlag'))  #49 (line in Coconut source)
class _coconut_union_NameInfoFlag(_coconut.union_base):  #49 (line in Coconut source)
    """
    data NameInfoFlag
    -- NI_DGRAM: the service's name for datagrams
    -- NI_NAMEREQD: an error if the host has no name
    -- NI_NOFQDN: only the first part of the name of a local host
    -- NI_NUMERICHOST, NI_NUMERICSERV: don't look up the host, or the service
    """  #56 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NI_DGRAM], _coconut.typing.Type[NI_NAMEREQD], _coconut.typing.Type[NI_NOFQDN], _coconut.typing.Type[NI_NUMERICHOST], _coconut.typing.Type[NI_NUMERICSERV]], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NameInfoFlag]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('NI_DGRAM', 'NI_NAMEREQD', 'NI_NOFQDN', 'NI_NUMERICHOST', 'NI_NUMERICSERV')  #49 (line in Coconut source)
class NI_DGRAM(_coconut_union_NameInfoFlag, _coconut.collections.namedtuple("NI_DGRAM", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class NI_NAMEREQD(_coconut_union_NameInfoFlag, _coconut.collections.namedtuple("NI_NAMEREQD", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class NI_NOFQDN(_coconut_union_NameInfoFlag, _coconut.collections.namedtuple("NI_NOFQDN", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class NI_NUMERICHOST(_coconut_union_NameInfoFlag, _coconut.collections.namedtuple("NI_NUMERICHOST", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class NI_NUMERICSERV(_coconut_union_NameInfoFlag, _coconut.collections.namedtuple("NI_NUMERICSERV", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    NameInfoFlag: _coconut.typing.TypeAlias = NI_DGRAM | NI_NAMEREQD | NI_NOFQDN | NI_NUMERICHOST | NI_NUMERICSERV  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _coconut_union_NameInfoFlag.__union_variants__ = (NI_DGRAM, NI_NAMEREQD, NI_NOFQDN, NI_NUMERICHOST, NI_NUMERICSERV)  #49 (line in Coconut source)
    _coconut_union_NameInfoFlag.__union__ = _coconut_union_NameInfoFlag  #49 (line in Coconut source)
    NameInfoFlag = _coconut_union_NameInfoFlag  #49 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def _bit(flag: T.Any) -> int:  #64 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(_socket, type(flag).__name__, 0)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bit)  #64 (line in Coconut source)


def _bits(flags: _coconut.typing.Sequence[T.Any]) -> int:  #67 (line in Coconut source)
    return reduce((_coconut.operator.or_), map(_bit, flags), 0)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #67 (line in Coconut source)


def addrInfoFlagImplemented(flag: AddrInfoFlag) -> bool:  #70 (line in Coconut source)
    """
    addrInfoFlagImplemented :: AddrInfoFlag -> Bool
    """  #73 (line in Coconut source)
    return _bit(flag) != 0  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addrInfoFlagImplemented)  #70 (line in Coconut source)


class AddrInfo(_coconut.NamedTuple("AddrInfo", [("addrFlags", '_coconut.typing.Sequence[AddrInfoFlag]'), ("addrFamily", 'Family'), ("addrSocketType", 'SocketType'), ("addrProtocol", 'ProtocolNumber'), ("addrAddress", 'SockAddr'), ("addrCanonName", 'Maybe[str]')])):  #77 (line in Coconut source)
    """
    data AddrInfo = AddrInfo {addrFlags :: [AddrInfoFlag], addrFamily :: Family, addrSocketType :: SocketType,
                              addrProtocol :: ProtocolNumber, addrAddress :: SockAddr, addrCanonName :: Maybe String}
    -- what a socket has to be like to connect to an address, or what's
    --  wanted: AddrInfo(addrSocketType=Stream) is a hint
    """  #90 (line in Coconut source)


    #: defaultHints :: AddrInfo
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('addrFlags', 'addrFamily', 'addrSocketType', 'addrProtocol', 'addrAddress', 'addrCanonName')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        addrFlags: _coconut.typing.Sequence[AddrInfoFlag]  #77 (line in Coconut source)
        addrFamily: Family  #77 (line in Coconut source)
        addrSocketType: SocketType  #77 (line in Coconut source)
        addrProtocol: ProtocolNumber  #77 (line in Coconut source)
        addrAddress: SockAddr  #77 (line in Coconut source)
        addrCanonName: Maybe[str]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (addrFlags, addrFamily, addrSocketType, addrProtocol, addrAddress, addrCanonName,) = _coconut.data_field_getters(6)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    def __new__(cls,  #77 (line in Coconut source)
        addrFlags: _coconut.typing.Sequence[AddrInfoFlag]=(),  #78 (line in Coconut source)
        addrFamily: Family=AF_UNSPEC,  #79 (line in Coconut source)
        addrSocketType: SocketType=NoSocketType,  #80 (line in Coconut source)
        addrProtocol: ProtocolNumber=defaultProtocol,  #81 (line in Coconut source)
        addrAddress: SockAddr=SockAddrInet(0, 0),  #82 (line in Coconut source)
        addrCanonName: Maybe[str]=nothing):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (addrFlags, addrFamily, addrSocketType, addrProtocol, addrAddress, addrCanonName))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #77 (line in Coconut source)
        _field_defaults = {"addrFlags": __new__.__defaults__[0], "addrFamily": __new__.__defaults__[1], "addrSocketType": __new__.__defaults__[2], "addrProtocol": __new__.__defaults__[3], "addrAddress": __new__.__defaults__[4], "addrCanonName": __new__.__defaults__[5]}  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('addrFlags', 'addrFamily', 'addrSocketType', 'addrProtocol', 'addrAddress', 'addrCanonName'))  #77 (line in Coconut source)

defaultHints: AddrInfo = AddrInfo()  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def getAddrInfo(  #97 (line in Coconut source)
    hints: Maybe[AddrInfo],  #98 (line in Coconut source)
    host: Maybe[HostName],  #99 (line in Coconut source)
    service: Maybe[ServiceName]  #100 (line in Coconut source)
    ) -> IO[_coconut.typing.Sequence[AddrInfo]]:  #101 (line in Coconut source)
    """
    getAddrInfo :: Maybe AddrInfo -> Maybe HostName -> Maybe ServiceName -> IO [AddrInfo]
    -- the addresses of a service ("http" or "80") at a host, the best first.
    --  There's always one, or an exception. Without a host, it's this one, or
    --  any address of it with AI_PASSIVE
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _addresses(hints, _or_none(host), _or_none(service)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAddrInfo)  #97 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #111 (line in Coconut source)
    def _or_none(x: Maybe[_coconut_typevar_A_0]) -> _coconut.typing.Optional[_coconut_typevar_A_0]:  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #111 (line in Coconut source)
                pass  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(x)  #111 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #113 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #113 (line in Coconut source)
            return _coconut_case_x_0  #113 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #114 (line in Coconut source)
            return None  #114 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_match_params('1 x')  #111 (line in Coconut source)
    def _or_none(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #113 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #113 (line in Coconut source)
                        _coconut_match_check_0 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)

                return x  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #114 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #114 (line in Coconut source)
                        _coconut_match_check_0 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)

                return None  #114 (line in Coconut source)



        if not _coconut_match_check_0:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_none[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #111 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def _addresses(hints: Maybe[AddrInfo], host: _coconut.typing.Optional[str], service: _coconut.typing.Optional[str]) -> _coconut.typing.Sequence[AddrInfo]:  #117 (line in Coconut source)
    _coconut_case_match_to_0 = hints  #118 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #119 (line in Coconut source)
        _coconut_match_set_name_h = _coconut.unmatched  #119 (line in Coconut source)
        h = _coconut.unmatched  #119 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #119 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #119 (line in Coconut source)
            _coconut_match_set_name_h = _coconut_match_temp_4[0]  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
    if _coconut_case_match_check_0:  #119 (line in Coconut source)
        h = _coconut_match_set_name_h  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_looked_up)(h, host, service)  #120 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #121 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #121 (line in Coconut source)
                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
            return _coconut_tail_call_of(_looked_up)(defaultHints, host, service)  #122 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #118 (line in Coconut source)
                _coconut.match_already_handled()  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #118 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #118 (line in Coconut source)
            assert not _coconut.isinstance(hints, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addresses)  #117 (line in Coconut source)


def _looked_up(hints: AddrInfo, host: _coconut.typing.Optional[str], service: _coconut.typing.Optional[str]) -> _coconut.typing.Sequence[AddrInfo]:  #125 (line in Coconut source)
    found = _socket.getaddrinfo(  #126 (line in Coconut source)
        host,  #127 (line in Coconut source)
        service,  #128 (line in Coconut source)
        hints.addrFamily.number,  #129 (line in Coconut source)
        hints.addrSocketType.number,  #130 (line in Coconut source)
        hints.addrProtocol,  #131 (line in Coconut source)
        _bits(hints.addrFlags))  #132 (line in Coconut source)
    return [  #134 (line in Coconut source)
        AddrInfo(  #135 (line in Coconut source)
            hints.addrFlags,  #136 (line in Coconut source)
            Family(int(family)),  #137 (line in Coconut source)
            SocketType(int(kind)),  #138 (line in Coconut source)
            protocol,  #139 (line in Coconut source)
            _from_python(address),  #140 (line in Coconut source)
            Just(name) if name else nothing)  #141 (line in Coconut source)
        for family, kind, protocol, name, address in found]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looked_up)  #125 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def getNameInfo(  #147 (line in Coconut source)
    flags: _coconut.typing.Sequence[NameInfoFlag],  #148 (line in Coconut source)
    want_host: bool,  #149 (line in Coconut source)
    want_service: bool,  #150 (line in Coconut source)
    address: SockAddr  #151 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[HostName], Maybe[ServiceName]])]:  #152 (line in Coconut source)
    """
    getNameInfo :: [NameInfoFlag] -> Bool -> Bool -> SockAddr -> IO (Maybe HostName, Maybe ServiceName)
    -- the names of an address's host and service, or their numbers if they
    --  have none; whether each is wanted is said first
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _names(_bits(flags), want_host, want_service, address))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNameInfo)  #147 (line in Coconut source)


def _names(  #161 (line in Coconut source)
    flags: int,  #162 (line in Coconut source)
    want_host: bool,  #163 (line in Coconut source)
    want_service: bool,  #164 (line in Coconut source)
    address: SockAddr) -> (  #165 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[str], Maybe[str]]):  #166 (line in Coconut source)
    # (without looking up what isn't wanted)
    skipped = (0 if want_host else _socket.NI_NUMERICHOST) | (  #168 (line in Coconut source)
        0 if want_service else _socket.NI_NUMERICSERV)  #169 (line in Coconut source)
    host, service = _socket.getnameinfo(_to_python(address), flags | skipped)  #171 (line in Coconut source)
    return (  #172 (line in Coconut source)
        Just(host) if want_host else nothing, Just(service) if want_service else nothing)  #173 (line in Coconut source)


#: getHostName :: IO HostName
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #161 (line in Coconut source)


getHostName: IO[HostName] = IO(_socket.gethostname)  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #181 (line in Coconut source)

def _found(look: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #181 (line in Coconut source)
    try:  #182 (line in Coconut source)
        return Just(look())  #183 (line in Coconut source)
    except (OSError, OverflowError):  #184 (line in Coconut source)
        return nothing  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def ifNameToIndex(name: str) -> IO[Maybe[int]]:  #188 (line in Coconut source)
    """
    ifNameToIndex :: String -> IO (Maybe Int)
    -- the number of a network interface, for an address's scope
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _found(lambda: _socket.if_nametoindex(name)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifNameToIndex)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def ifIndexToName(index: int) -> IO[Maybe[str]]:  #196 (line in Coconut source)
    """
    ifIndexToName :: Int -> IO (Maybe String)
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _found(lambda: _socket.if_indextoname(index)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifIndexToName)  #196 (line in Coconut source)


__all__ = [  #203 (line in Coconut source)
    "AddrInfoFlag",  #204 (line in Coconut source)
    "AI_ADDRCONFIG",  #205 (line in Coconut source)
    "AI_ALL",  #206 (line in Coconut source)
    "AI_CANONNAME",  #207 (line in Coconut source)
    "AI_NUMERICHOST",  #208 (line in Coconut source)
    "AI_NUMERICSERV",  #209 (line in Coconut source)
    "AI_PASSIVE",  #210 (line in Coconut source)
    "AI_V4MAPPED",  #211 (line in Coconut source)
    "NameInfoFlag",  #212 (line in Coconut source)
    "NI_DGRAM",  #213 (line in Coconut source)
    "NI_NAMEREQD",  #214 (line in Coconut source)
    "NI_NOFQDN",  #215 (line in Coconut source)
    "NI_NUMERICHOST",  #216 (line in Coconut source)
    "NI_NUMERICSERV",  #217 (line in Coconut source)
    "addrInfoFlagImplemented",  #218 (line in Coconut source)
    "AddrInfo",  #219 (line in Coconut source)
    "defaultHints",  #220 (line in Coconut source)
    "getAddrInfo",  #221 (line in Coconut source)
    "getNameInfo",  #222 (line in Coconut source)
    "getHostName",  #223 (line in Coconut source)
    "ifNameToIndex",  #224 (line in Coconut source)
    "ifIndexToName"]  #225 (line in Coconut source)
