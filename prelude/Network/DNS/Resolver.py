#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f58f9ba

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/DNS/Resolver.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.Resolver (the dns package): what's known about the servers that
are asked, and the answers that are kept.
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



import os as _os  #6 (line in Coconut source)
import secrets as _secrets  #7 (line in Coconut source)
import time as _time  #8 (line in Coconut source)

import prelude.Data.OrdPSQ as _PSQ  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import readFile  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.windows import dns_servers  #15 (line in Coconut source)
from prelude.Control.Exception import throwIO  #16 (line in Coconut source)
from prelude.Control.Reaper import Reaper  #17 (line in Coconut source)
from prelude.Control.Reaper import ReaperSettings  #17 (line in Coconut source)
from prelude.Control.Reaper import mkReaper  #17 (line in Coconut source)
from prelude.Network.DNS.Types import TTL  #18 (line in Coconut source)
from prelude.Network.DNS.Types import TYPE  #18 (line in Coconut source)
from prelude.Network.DNS.Types import BadConfiguration  #18 (line in Coconut source)
from prelude.Network.DNS.Types import DNSError  #18 (line in Coconut source)
from prelude.Network.DNS.Types import Domain  #18 (line in Coconut source)
from prelude.Network.DNS.Types import Identifier  #18 (line in Coconut source)
from prelude.Network.DNS.Types import QueryControls  #18 (line in Coconut source)
from prelude.Network.DNS.Types import RData  #18 (line in Coconut source)
from prelude.Network.Socket.Info import AI_ADDRCONFIG  #28 (line in Coconut source)
from prelude.Network.Socket.Info import AI_NUMERICHOST  #28 (line in Coconut source)
from prelude.Network.Socket.Info import AI_NUMERICSERV  #28 (line in Coconut source)
from prelude.Network.Socket.Info import AI_PASSIVE  #28 (line in Coconut source)
from prelude.Network.Socket.Info import AddrInfo  #28 (line in Coconut source)
from prelude.Network.Socket.Info import defaultHints  #28 (line in Coconut source)
from prelude.Network.Socket.Info import getAddrInfo  #28 (line in Coconut source)
from prelude.Network.Socket.Types import Datagram  #37 (line in Coconut source)
from prelude.Network.Socket.Types import HostName  #37 (line in Coconut source)
from prelude.Network.Socket.Types import PortNumber  #37 (line in Coconut source)


class _coconut_union_FileOrNumericHost(_coconut.union_base):  #40 (line in Coconut source)
    """
    data FileOrNumericHost
        = RCFilePath FilePath               -- a file like /etc/resolv.conf
        | RCHostName HostName               -- the address of a server
        | RCHostNames [HostName]
        | RCHostPort HostName PortNumber
    -- where to find servers. (On Windows, RCFilePath's are the system's servers,
    --  whatever the file is)
    """  #49 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RCFilePath], _coconut.typing.Type[RCHostName], _coconut.typing.Type[RCHostNames], _coconut.typing.Type[RCHostPort]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FileOrNumericHost]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('RCFilePath', 'RCHostName', 'RCHostNames', 'RCHostPort')  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FileOrNumericHost = _coconut.class_named(_coconut_py_str('FileOrNumericHost'))(_coconut_union_FileOrNumericHost)  #40 (line in Coconut source)
class RCFilePath(_coconut_union_FileOrNumericHost, _coconut.NamedTuple("RCFilePath", [("path", 'str')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('path',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        path: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #50 (line in Coconut source)

class RCHostName(_coconut_union_FileOrNumericHost, _coconut.NamedTuple("RCHostName", [("host", 'HostName')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('host',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        host: HostName  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host',))  #52 (line in Coconut source)

class RCHostNames(_coconut_union_FileOrNumericHost, _coconut.NamedTuple("RCHostNames", [("hosts", '_coconut.typing.Sequence[HostName]')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('hosts',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        hosts: _coconut.typing.Sequence[HostName]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hosts,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hosts',))  #54 (line in Coconut source)

class RCHostPort(_coconut_union_FileOrNumericHost, _coconut.NamedTuple("RCHostPort", [("host", 'HostName'), ("port", 'PortNumber')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('host', 'port')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        host: HostName  #56 (line in Coconut source)
        port: PortNumber  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #56 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    FileOrNumericHost: _coconut.typing.TypeAlias = RCFilePath | RCHostName | RCHostNames | RCHostPort  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_FileOrNumericHost.__union_variants__ = (RCFilePath, RCHostName, RCHostNames, RCHostPort)  #40 (line in Coconut source)
    _coconut_union_FileOrNumericHost.__union__ = _coconut_union_FileOrNumericHost  #40 (line in Coconut source)
    FileOrNumericHost = _coconut_union_FileOrNumericHost  #40 (line in Coconut source)

class CacheConf(_coconut.NamedTuple("CacheConf", [("maximumTTL", 'TTL'), ("pruningDelay", 'int')])):  #59 (line in Coconut source)
    """
    data CacheConf = CacheConf
        { maximumTTL :: TTL    -- in seconds: nothing is kept for longer
        , pruningDelay :: Int  -- the seconds between throwing old answers away
        }
    """  #65 (line in Coconut source)


    #: defaultCacheConf :: CacheConf
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('maximumTTL', 'pruningDelay')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        maximumTTL: TTL  #59 (line in Coconut source)
        pruningDelay: int  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maximumTTL, pruningDelay,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls, maximumTTL: TTL=300, pruningDelay: int=10):  #59 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maximumTTL, pruningDelay))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #59 (line in Coconut source)
        _field_defaults = {"maximumTTL": __new__.__defaults__[0], "pruningDelay": __new__.__defaults__[1]}  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maximumTTL', 'pruningDelay'))  #59 (line in Coconut source)

defaultCacheConf: CacheConf = CacheConf()  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


class ResolvConf(_coconut.NamedTuple("ResolvConf", [("resolvInfo", 'FileOrNumericHost'), ("resolvTimeout", 'int'), ("resolvRetry", 'int'), ("resolvConcurrent", 'bool'), ("resolvCache", 'Maybe[CacheConf]'), ("resolvQueryControls", 'QueryControls')])):  #72 (line in Coconut source)
    """
    data ResolvConf = ResolvConf
        { resolvInfo :: FileOrNumericHost
        , resolvTimeout :: Int       -- in microseconds
        , resolvRetry :: Int         -- how many times to ask a server
        , resolvConcurrent :: Bool   -- whether to ask all of the servers at once
        , resolvCache :: Maybe CacheConf
        , resolvQueryControls :: QueryControls
        }
    """  #89 (line in Coconut source)


    #: defaultResolvConf :: ResolvConf
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('resolvInfo', 'resolvTimeout', 'resolvRetry', 'resolvConcurrent', 'resolvCache', 'resolvQueryControls')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        resolvInfo: FileOrNumericHost  #72 (line in Coconut source)
        resolvTimeout: int  #72 (line in Coconut source)
        resolvRetry: int  #72 (line in Coconut source)
        resolvConcurrent: bool  #72 (line in Coconut source)
        resolvCache: Maybe[CacheConf]  #72 (line in Coconut source)
        resolvQueryControls: QueryControls  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resolvInfo, resolvTimeout, resolvRetry, resolvConcurrent, resolvCache, resolvQueryControls,) = _coconut.data_field_getters(6)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    def __new__(cls,  #72 (line in Coconut source)
        resolvInfo: FileOrNumericHost=RCFilePath("/etc/resolv.conf"),  #73 (line in Coconut source)
        resolvTimeout: int=3000000,  #74 (line in Coconut source)
        resolvRetry: int=3,  #75 (line in Coconut source)
        resolvConcurrent: bool=False,  #76 (line in Coconut source)
        resolvCache: Maybe[CacheConf]=nothing,  #77 (line in Coconut source)
        resolvQueryControls: QueryControls=QueryControls()):  #78 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (resolvInfo, resolvTimeout, resolvRetry, resolvConcurrent, resolvCache, resolvQueryControls))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #72 (line in Coconut source)
        _field_defaults = {"resolvInfo": __new__.__defaults__[0], "resolvTimeout": __new__.__defaults__[1], "resolvRetry": __new__.__defaults__[2], "resolvConcurrent": __new__.__defaults__[3], "resolvCache": __new__.__defaults__[4], "resolvQueryControls": __new__.__defaults__[5]}  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resolvInfo', 'resolvTimeout', 'resolvRetry', 'resolvConcurrent', 'resolvCache', 'resolvQueryControls'))  #72 (line in Coconut source)

defaultResolvConf: ResolvConf = ResolvConf()  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


class ResolvSeed(_coconut.NamedTuple("ResolvSeed", [("resolvconf", 'ResolvConf'), ("nameservers", '_coconut.typing.Sequence[AddrInfo]')])):  #96 (line in Coconut source)
    """
    data ResolvSeed
    -- a configuration whose servers have been found
    """  #100 (line in Coconut source)


    # The cache:


    #: type Key = (ByteString, TYPE)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('resolvconf', 'nameservers')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        resolvconf: ResolvConf  #96 (line in Coconut source)
        nameservers: _coconut.typing.Sequence[AddrInfo]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resolvconf, nameservers,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resolvconf', 'nameservers'))  #96 (line in Coconut source)

if TYPE_CHECKING:  #107 (line in Coconut source)
    Key = _coconut.TypeAliasType("Key", '(_coconut.typing.Tuple[Domain, TYPE])')  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    Key = _coconut_type_alias('Key', '(_coconut.typing.Tuple[Domain, TYPE])', _coconut.globals())  #107 (line in Coconut source)


#: type Entry = Either DNSError [RData]
if TYPE_CHECKING:  #110 (line in Coconut source)
    Entry = _coconut.TypeAliasType("Entry", 'Either[DNSError, _coconut.typing.Sequence[RData]]')  # type: _coconut.typing.TypeAlias  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    Entry = _coconut_type_alias('Entry', 'Either[DNSError, _coconut.typing.Sequence[RData]]', _coconut.globals())  #110 (line in Coconut source)


#: type Cache = Reaper DB (Key, Prio, Entry)
#: -- a queue of what's been found, by when it has to go (in seconds)
if TYPE_CHECKING:  #114 (line in Coconut source)
    Cache = _coconut.TypeAliasType("Cache", 'Reaper[_Queue, (_coconut.typing.Tuple[Key, float, Entry])]')  # type: _coconut.typing.TypeAlias  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    Cache = _coconut_type_alias('Cache', 'Reaper[_Queue, (_coconut.typing.Tuple[Key, float, Entry])]', _coconut.globals())  #114 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    _Queue = _coconut.TypeAliasType("_Queue", '_PSQ.OrdPSQ[Key, float, Entry]')  # type: _coconut.typing.TypeAlias  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _Queue = _coconut_type_alias('_Queue', '_PSQ.OrdPSQ[Key, float, Entry]', _coconut.globals())  #116 (line in Coconut source)



@_coconut_tco  #119 (line in Coconut source)
def _insert(item: (_coconut.typing.Tuple[Key, float, Entry]), queue: _Queue) -> _Queue:  #119 (line in Coconut source)
    return _coconut_tail_call_of(_PSQ.insert)(item[0], item[1], item[2], queue)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #119 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def newCache(delay: int) -> IO[Cache]:  #123 (line in Coconut source)
    """
    newCache :: Int -> IO Cache
    -- which throws old entries away after that many seconds
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(mkReaper)(  #128 (line in Coconut source)
        ReaperSettings(  #129 (line in Coconut source)
            _prune,  #130 (line in Coconut source)
            delay * 1000000,  #131 (line in Coconut source)
            _insert,  #132 (line in Coconut source)
            _PSQ.null,  #133 (line in Coconut source)
            _PSQ.empty,  #134 (line in Coconut source)
            "DNS cache"))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCache)  #123 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _prune(old: _Queue) -> IO[_coconut.typing.Callable[[_Queue], _Queue]]:  #140 (line in Coconut source)
    """Throws away what's too old, and says how to add what has come since."""  #141 (line in Coconut source)
    _coconut_where_kept_0 = _coconut_base_compose(_coconut_complex_partial(_PSQ.atMostView, {1: old}, 2, ()), (_coconut.operator.itemgetter((1)), 0, False))  #145 (line in Coconut source)


    return _coconut_tail_call_of(IO(_time.monotonic).__fmap__)(  #142 (line in Coconut source)
        lambda now: lambda new: reduce(flip(_insert), _PSQ.toList(new), _coconut_where_kept_0(now)))  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prune)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def lookupCache(key: Key, cache: Cache) -> IO[Maybe[(_coconut.typing.Tuple[float, Entry])]]:  #148 (line in Coconut source)
    """
    lookupCache :: Key -> Cache -> IO (Maybe (Prio, Entry))
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(cache.reaperRead.__fmap__)(_coconut_partial(_PSQ.lookup, key))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupCache)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def insertCache(key: Key, ttl: TTL, entry: Entry, cache: Cache) -> IO[Unit]:  #155 (line in Coconut source)
    """
    insertCache :: Key -> TTL -> Entry -> Cache -> IO ()
    -- for that many seconds
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(IO(_time.monotonic).__bind__)(lambda now: cache.reaperAdd((key, now + ttl, entry)))  #160 (line in Coconut source)


# Resolvers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCache)  #155 (line in Coconut source)


class Resolver(_coconut.NamedTuple("Resolver", [("resolvseed", 'ResolvSeed'), ("genIds", 'IO[Identifier]'), ("cache", 'Maybe[Cache]')])):  #166 (line in Coconut source)
    """
    data Resolver
    -- what can be asked, by any number of threads at once
    """  #170 (line in Coconut source)


    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('resolvseed', 'genIds', 'cache')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        resolvseed: ResolvSeed  #166 (line in Coconut source)
        genIds: IO[Identifier]  #166 (line in Coconut source)
        cache: Maybe[Cache]  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resolvseed, genIds, cache,) = _coconut.data_field_getters(3)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resolvseed', 'genIds', 'cache'))  #166 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def makeResolvSeed(conf: ResolvConf) -> IO[ResolvSeed]:  #173 (line in Coconut source)
    """
    makeResolvSeed :: ResolvConf -> IO ResolvSeed
    -- finds the servers: BadConfiguration if there are none
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_servers(conf.resolvInfo).__fmap__)(_coconut_partial(ResolvSeed, conf))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeResolvSeed)  #173 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _servers(info: FileOrNumericHost) -> IO[_coconut.typing.Sequence[AddrInfo]]:  #181 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #181 (line in Coconut source)
            if _coconut.isinstance(info, RCHostName) or _coconut.isinstance(info, RCHostPort) or _coconut.isinstance(info, RCHostNames) or _coconut.isinstance(info, RCFilePath):  #181 (line in Coconut source)
                pass  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                _coconut.match_must_be_total(info)  #181 (line in Coconut source)
        if _coconut.isinstance(info, RCHostName):  #183 (line in Coconut source)
            _coconut_case_host_0 = info.host  #183 (line in Coconut source)
            return mapM(_coconut_complex_partial(_address, {1: "53"}, 2, ()), [_coconut_case_host_0,])  #183 (line in Coconut source)
        if _coconut.isinstance(info, RCHostPort):  #184 (line in Coconut source)
            _coconut_case_host_1 = info.host  #184 (line in Coconut source)
            port = info.port  #184 (line in Coconut source)
            return mapM(_coconut_complex_partial(_address, {1: str(port)}, 2, ()), [_coconut_case_host_1,])  #184 (line in Coconut source)
        if _coconut.isinstance(info, RCHostNames) and _coconut.isinstance(info.hosts, _coconut.abc.Sequence) and not _coconut.isinstance(info.hosts, (_coconut.str, _coconut.bytes)) and _coconut.len(info.hosts) == 0 and _coconut.bool():  #185 (line in Coconut source)
            return throwIO(BadConfiguration())  #185 (line in Coconut source)
        if _coconut.isinstance(info, RCHostNames):  #186 (line in Coconut source)
            hosts = info.hosts  #186 (line in Coconut source)
            return mapM(_coconut_complex_partial(_address, {1: "53"}, 2, ()), hosts)  #186 (line in Coconut source)
        if _coconut.isinstance(info, RCFilePath):  #187 (line in Coconut source)
            path = info.path  #187 (line in Coconut source)
            return (getDefaultDnsServers(path).__bind__(_coconut_base_compose(RCHostNames, (_servers, 0, False))))  #188 (line in Coconut source)


        raise _coconut.NotImplementedError  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('1 info', {"info": 'FileOrNumericHost', "return": 'IO[_coconut.typing.Sequence[AddrInfo]]'})  #181 (line in Coconut source)
    def _servers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not _coconut_match_check_0:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, RCHostName):  #183 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is RCHostName and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, RCHostName, 'RCHostName', 1)  #183 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_1[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                host = _coconut_match_set_name_host  #183 (line in Coconut source)

                return _coconut_tail_call_of(mapM)(_coconut_complex_partial(_address, {1: "53"}, 2, ()), [host,])  #183 (line in Coconut source)

        if not _coconut_match_check_0:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, RCHostPort):  #184 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is RCHostPort and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, RCHostPort, 'RCHostPort', 2)  #184 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_3[0]  #184 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_3[1]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)
                host = _coconut_match_set_name_host  #184 (line in Coconut source)
                port = _coconut_match_set_name_port  #184 (line in Coconut source)

                return _coconut_tail_call_of(mapM)(_coconut_complex_partial(_address, {1: str(port)}, 2, ()), [host,])  #184 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            if not TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], RCHostNames)) if _coconut_match_args_len == 1 else False  #185 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #185 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, RCHostNames)):  #185 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is RCHostNames and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, RCHostNames, 'RCHostNames', 1)  #185 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #185 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #185 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #185 (line in Coconut source)
                                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                    _coconut_match_check_0 = True  #185 (line in Coconut source)
                if _coconut_match_check_0:  #185 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #185 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(RCHostNames([]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(BadConfiguration())  #185 (line in Coconut source)

        if not _coconut_match_check_0:  #186 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #186 (line in Coconut source)
                if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #186 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, RCHostNames)):  #186 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is RCHostNames and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, RCHostNames, 'RCHostNames', 1)  #186 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #186 (line in Coconut source)
                            _coconut_match_set_name_hosts = _coconut_match_temp_8[0]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_0 = True  #186 (line in Coconut source)
                if _coconut_match_check_0:  #186 (line in Coconut source)
                    hosts = _coconut_match_set_name_hosts  #186 (line in Coconut source)

                    return _coconut_tail_call_of(mapM)(_coconut_complex_partial(_address, {1: "53"}, 2, ()), hosts)  #186 (line in Coconut source)

        if not _coconut_match_check_0:  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, RCFilePath):  #187 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is RCFilePath and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, RCFilePath, 'RCFilePath', 1)  #187 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                path = _coconut_match_set_name_path  #187 (line in Coconut source)

                return _coconut_tail_call_of(getDefaultDnsServers(path).__bind__)(_coconut_base_compose(RCHostNames, (_servers, 0, False)))  #188 (line in Coconut source)



        if _coconut_match_check_0 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _servers', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




@_coconut_tco  #192 (line in Coconut source)
def _address(host: HostName, port: str) -> IO[AddrInfo]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(getAddrInfo(  #193 (line in Coconut source)
        Just(  #194 (line in Coconut source)
            defaultHints._replace(  #195 (line in Coconut source)
                addrFlags=[AI_ADDRCONFIG, AI_NUMERICHOST, AI_NUMERICSERV, AI_PASSIVE],  #196 (line in Coconut source)
                addrSocketType=Datagram)),  #197 (line in Coconut source)
        Just(host),  #200 (line in Coconut source)
        Just(port)  #201 (line in Coconut source)
        ).__fmap__)(_coconut.operator.itemgetter((0)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #192 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def getDefaultDnsServers(path: str) -> IO[_coconut.typing.Sequence[HostName]]:  #205 (line in Coconut source)
    """
    getDefaultDnsServers :: FilePath -> IO [String]
    -- those in a file like /etc/resolv.conf, or the system's on Windows
    """  #209 (line in Coconut source)
    if _os.name == "nt":  #210 (line in Coconut source)
        return _coconut_tail_call_of(IO)(dns_servers)  #210 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(  #210 (line in Coconut source)
        lambda contents: [  #211 (line in Coconut source)
            words[1]  #212 (line in Coconut source)
            for words in map(str.split, contents.splitlines())  #213 (line in Coconut source)
            if words[:1] == ["nameserver",] and len(words) > 1])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDefaultDnsServers)  #205 (line in Coconut source)


@do  #219 (line in Coconut source)
@_coconut_lazy_annotated  #220 (line in Coconut source)
async def _new_resolver(seed: ResolvSeed) -> IO[Resolver]:  #220 (line in Coconut source)
    cache = await maybe(  #221 (line in Coconut source)
        IO.__pure__(nothing),  #222 (line in Coconut source)
        lambda conf: newCache(conf.pruningDelay).__fmap__(Just),  #223 (line in Coconut source)
        seed.resolvconf.resolvCache)  #224 (line in Coconut source)
    return IO.__pure__(Resolver(seed, IO(lambda: _secrets.randbits(16)), cache))  #226 (line in Coconut source)



_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def withResolver(seed: ResolvSeed, func: _coconut.typing.Callable[[Resolver], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #229 (line in Coconut source)
    """
    withResolver :: ResolvSeed -> (Resolver -> IO a) -> IO a
    -- makeResolvSeed(defaultResolvConf) `bind` (seed => withResolver(seed, lookupA$(?, "example.com")))
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(_new_resolver(seed).__bind__)(func)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResolver)  #229 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def withResolvers(seeds: _coconut.typing.Iterable[ResolvSeed], func: _coconut.typing.Callable[[_coconut.typing.Sequence[Resolver]], IO[_coconut_typevar_R_1]]) -> IO[_coconut_typevar_R_1]:  #237 (line in Coconut source)
    """
    withResolvers :: [ResolvSeed] -> ([Resolver] -> IO a) -> IO a
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(mapM(_new_resolver, seeds).__bind__)(func)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResolvers)  #237 (line in Coconut source)


__all__ = [  #244 (line in Coconut source)
    "FileOrNumericHost",  #245 (line in Coconut source)
    "RCFilePath",  #246 (line in Coconut source)
    "RCHostName",  #247 (line in Coconut source)
    "RCHostNames",  #248 (line in Coconut source)
    "RCHostPort",  #249 (line in Coconut source)
    "CacheConf",  #250 (line in Coconut source)
    "defaultCacheConf",  #251 (line in Coconut source)
    "ResolvConf",  #252 (line in Coconut source)
    "defaultResolvConf",  #253 (line in Coconut source)
    "ResolvSeed",  #254 (line in Coconut source)
    "makeResolvSeed",  #255 (line in Coconut source)
    "Resolver",  #256 (line in Coconut source)
    "withResolver",  #257 (line in Coconut source)
    "withResolvers",  #258 (line in Coconut source)
    "Cache",  #259 (line in Coconut source)
    "Key",  #260 (line in Coconut source)
    "Entry",  #261 (line in Coconut source)
    "newCache",  #262 (line in Coconut source)
    "lookupCache",  #263 (line in Coconut source)
    "insertCache",  #264 (line in Coconut source)
    "getDefaultDnsServers"]  #265 (line in Coconut source)
