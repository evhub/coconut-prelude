#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf532295e

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/URI/ByteString.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
URI.ByteString: parsing, normalizing, and writing URIs, as bytes (the uri-bytestring
package).

    parsed = parseURI(strictURIParserOptions, b"http://www.example.org/foo?bar=baz%20quux#x")
    parsed.__fmap__(.uriQuery) == Right(Query([(b"bar", b"baz quux")]))
    parsed.__fmap__(.uriPath) == Right(b"/foo")

A URI is taken apart further than by Network.URI: its query is pairs, and the %-encoded
bytes in its parts are decoded. A name that ends with _ gives bytes, and the one without it
a Builder:

    parsed.__fmap__(serializeURIRef_) == Right(b"http://www.example.org/foo?bar=baz%20quux#x")

normalizeURIRef_(httpNormalization, uri) writes URIs that mean the same in the same way.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import re  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import liftA2  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.deriving import Bounded  #22 (line in Coconut source)
from prelude.base.deriving import deriving  #22 (line in Coconut source)
from prelude.base.deriving import Enum  #22 (line in Coconut source)
from prelude.base.deriving import Ord  #22 (line in Coconut source)
from prelude.base.deriving import Read  #22 (line in Coconut source)
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.show import show  #24 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #26 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import endOfInput  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import inClass  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import many_  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import match_  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import option  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Parser  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import parseOnly  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import peekWord8  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import satisfy  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import sepBy  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import string  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeTill  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeWhile1  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import word8  #27 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import decimal  #43 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #44 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #44 (line in Coconut source)

# Types:


@deriving(Ord, Read)  #49 (line in Coconut source)
class Scheme(_coconut.NamedTuple("Scheme", [("schemeBS", 'bytes')])):  #50 (line in Coconut source)
    """
    newtype Scheme = Scheme {schemeBS :: ByteString}
    """  #53 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('schemeBS',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        schemeBS: bytes  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schemeBS,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schemeBS',))  #50 (line in Coconut source)

@deriving(Ord, Read)  #56 (line in Coconut source)
class Host(_coconut.NamedTuple("Host", [("hostBS", 'bytes')])):  #57 (line in Coconut source)
    """
    newtype Host = Host {hostBS :: ByteString}
    -- a name or an address. (An IPv6 address is without its brackets, as in Haskell)
    """  #61 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('hostBS',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        hostBS: bytes  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostBS,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostBS',))  #57 (line in Coconut source)

@deriving(Ord, Read)  #64 (line in Coconut source)
class Port(_coconut.NamedTuple("Port", [("portNumber", 'int')])):  #65 (line in Coconut source)
    """
    newtype Port = Port {portNumber :: Int}
    """  #68 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('portNumber',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        portNumber: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (portNumber,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('portNumber',))  #65 (line in Coconut source)

@deriving(Ord, Read)  #71 (line in Coconut source)
class UserInfo(_coconut.NamedTuple("UserInfo", [("uiUsername", 'bytes'), ("uiPassword", 'bytes')])):  #72 (line in Coconut source)
    """
    data UserInfo = UserInfo {uiUsername, uiPassword :: ByteString}
    """  #75 (line in Coconut source)


    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('uiUsername', 'uiPassword')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        uiUsername: bytes  #72 (line in Coconut source)
        uiPassword: bytes  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uiUsername, uiPassword,) = _coconut.data_field_getters(2)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uiUsername', 'uiPassword'))  #72 (line in Coconut source)

@deriving(Ord, Read)  #78 (line in Coconut source)
class Authority(_coconut.NamedTuple("Authority", [("authorityUserInfo", 'Maybe[UserInfo]'), ("authorityHost", 'Host'), ("authorityPort", 'Maybe[Port]')])):  #79 (line in Coconut source)
    """
    data Authority = Authority
      {authorityUserInfo :: Maybe UserInfo, authorityHost :: Host, authorityPort :: Maybe Port}
    """  #87 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('authorityUserInfo', 'authorityHost', 'authorityPort')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        authorityUserInfo: Maybe[UserInfo]  #79 (line in Coconut source)
        authorityHost: Host  #79 (line in Coconut source)
        authorityPort: Maybe[Port]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authorityUserInfo, authorityHost, authorityPort,) = _coconut.data_field_getters(3)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authorityUserInfo', 'authorityHost', 'authorityPort'))  #79 (line in Coconut source)

@deriving(Ord, Read)  #90 (line in Coconut source)
class Query(_coconut.NamedTuple("Query", [("queryPairs", 'T.List[(_coconut.typing.Tuple[bytes, bytes])]')])):  #91 (line in Coconut source)
    """
    newtype Query = Query {queryPairs :: [(ByteString, ByteString)]}
    """  #94 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('queryPairs',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        queryPairs: T.List[(_coconut.typing.Tuple[bytes, bytes])]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queryPairs,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    @_coconut_tco  #96 (line in Coconut source)
    def __mappend__(self, other: Query) -> Query:  #96 (line in Coconut source)
        return _coconut_tail_call_of(Query)(  #96 (line in Coconut source)
            [*self.queryPairs, *other.queryPairs])  #97 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __mempty__() -> Query:  #101 (line in Coconut source)
        return _coconut_tail_call_of(Query)([])  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queryPairs',))  #101 (line in Coconut source)

@deriving(Ord, Read)  #104 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('URIRef'))  #105 (line in Coconut source)
class _coconut_union_URIRef(_coconut.union_base):  #105 (line in Coconut source)
    """
    data URIRef a where
      URI :: {uriScheme :: Scheme, uriAuthority :: Maybe Authority, uriPath :: ByteString,
              uriQuery :: Query, uriFragment :: Maybe ByteString} -> URIRef Absolute
      RelativeRef :: {rrAuthority :: Maybe Authority, rrPath :: ByteString, rrQuery :: Query,
                      rrFragment :: Maybe ByteString} -> URIRef Relative
    -- the types URIRef Absolute and URIRef Relative are the variants themselves here
    """  #113 (line in Coconut source)

    __slots__ = ()  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[URI], _coconut.typing.Type[RelativeRef]], ...]]'  #105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_URIRef]]'  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_union_variants = ('URI', 'RelativeRef')  #105 (line in Coconut source)
class URI(_coconut_union_URIRef, _coconut.NamedTuple("URI", [("uriScheme", 'Scheme'), ("uriAuthority", 'Maybe[Authority]'), ("uriPath", 'bytes'), ("uriQuery", 'Query'), ("uriFragment", 'Maybe[bytes]')]), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('uriScheme', 'uriAuthority', 'uriPath', 'uriQuery', 'uriFragment')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        uriScheme: Scheme  #115 (line in Coconut source)
        uriAuthority: Maybe[Authority]  #115 (line in Coconut source)
        uriPath: bytes  #115 (line in Coconut source)
        uriQuery: Query  #115 (line in Coconut source)
        uriFragment: Maybe[bytes]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uriScheme, uriAuthority, uriPath, uriQuery, uriFragment,) = _coconut.data_field_getters(5)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uriScheme', 'uriAuthority', 'uriPath', 'uriQuery', 'uriFragment'))  #115 (line in Coconut source)

class RelativeRef(_coconut_union_URIRef, _coconut.NamedTuple("RelativeRef", [("rrAuthority", 'Maybe[Authority]'), ("rrPath", 'bytes'), ("rrQuery", 'Query'), ("rrFragment", 'Maybe[bytes]')]), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('rrAuthority', 'rrPath', 'rrQuery', 'rrFragment')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        rrAuthority: Maybe[Authority]  #123 (line in Coconut source)
        rrPath: bytes  #123 (line in Coconut source)
        rrQuery: Query  #123 (line in Coconut source)
        rrFragment: Maybe[bytes]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rrAuthority, rrPath, rrQuery, rrFragment,) = _coconut.data_field_getters(4)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rrAuthority', 'rrPath', 'rrQuery', 'rrFragment'))  #123 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    URIRef: _coconut.typing.TypeAlias = URI | RelativeRef  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _coconut_union_URIRef.__union_variants__ = (URI, RelativeRef)  #105 (line in Coconut source)
    _coconut_union_URIRef.__union__ = _coconut_union_URIRef  #105 (line in Coconut source)
    URIRef = _coconut_union_URIRef  #105 (line in Coconut source)

class URIParserOptions(_coconut.NamedTuple("URIParserOptions", [("upoLaxQueryParsing", 'bool')])):  #131 (line in Coconut source)
    """
    data URIParserOptions = URIParserOptions {upoLaxQueryParsing :: Bool}
    """  #134 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('upoLaxQueryParsing',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        upoLaxQueryParsing: bool  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (upoLaxQueryParsing,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    __record_syntax__ = True  #135 (line in Coconut source)


    #: strictURIParserOptions :: URIParserOptions -- only what RFC 3986 allows
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('upoLaxQueryParsing',))  #135 (line in Coconut source)

strictURIParserOptions = URIParserOptions(upoLaxQueryParsing=False)  #139 (line in Coconut source)

#: laxURIParserOptions :: URIParserOptions
#: -- also other characters in queries, such as the brackets in ?list[]=1, which are common
laxURIParserOptions = URIParserOptions(upoLaxQueryParsing=True)  #143 (line in Coconut source)


@deriving(Read, Enum, Bounded)  #146 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SchemaError'))  #147 (line in Coconut source)
class _coconut_union_SchemaError(_coconut.union_base):  #147 (line in Coconut source)
    """
    data SchemaError = NonAlphaLeading | InvalidChars | MissingColon
    """  #150 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NonAlphaLeading], _coconut.typing.Type[InvalidChars], _coconut.typing.Type[MissingColon]], ...]]'  #147 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SchemaError]]'  #147 (line in Coconut source)
    else:  #147 (line in Coconut source)
        _coconut_union_variants = ('NonAlphaLeading', 'InvalidChars', 'MissingColon')  #147 (line in Coconut source)
class NonAlphaLeading(_coconut_union_SchemaError, _coconut.collections.namedtuple("NonAlphaLeading", ()), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ()  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)

class InvalidChars(_coconut_union_SchemaError, _coconut.collections.namedtuple("InvalidChars", ()), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ()  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

class MissingColon(_coconut_union_SchemaError, _coconut.collections.namedtuple("MissingColon", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)



if TYPE_CHECKING:  #147 (line in Coconut source)
    SchemaError: _coconut.typing.TypeAlias = NonAlphaLeading | InvalidChars | MissingColon  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    _coconut_union_SchemaError.__union_variants__ = (NonAlphaLeading, InvalidChars, MissingColon)  #147 (line in Coconut source)
    _coconut_union_SchemaError.__union__ = _coconut_union_SchemaError  #147 (line in Coconut source)
    SchemaError = _coconut_union_SchemaError  #147 (line in Coconut source)

@deriving(Read)  #156 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('URIParseError'))  #157 (line in Coconut source)
class _coconut_union_URIParseError(_coconut.union_base):  #157 (line in Coconut source)
    """
    data URIParseError
      = MalformedScheme SchemaError | MalformedUserInfo | MalformedQuery | MalformedFragment
      | MalformedHost | MalformedPort | MalformedPath | OtherError String
    """  #162 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MalformedScheme], _coconut.typing.Type[MalformedUserInfo], _coconut.typing.Type[MalformedQuery], _coconut.typing.Type[MalformedFragment], _coconut.typing.Type[MalformedHost], _coconut.typing.Type[MalformedPort], _coconut.typing.Type[MalformedPath], _coconut.typing.Type[OtherError]], ...]]'  #157 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_URIParseError]]'  #157 (line in Coconut source)
    else:  #157 (line in Coconut source)
        _coconut_union_variants = ('MalformedScheme', 'MalformedUserInfo', 'MalformedQuery', 'MalformedFragment', 'MalformedHost', 'MalformedPort', 'MalformedPath', 'OtherError')  #157 (line in Coconut source)
class MalformedScheme(_coconut_union_URIParseError, _coconut.NamedTuple("MalformedScheme", [("why", 'SchemaError')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('why',)  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        why: SchemaError  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (why,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('why',))  #163 (line in Coconut source)
class MalformedUserInfo(_coconut_union_URIParseError, _coconut.collections.namedtuple("MalformedUserInfo", ()), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ()  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

class MalformedQuery(_coconut_union_URIParseError, _coconut.collections.namedtuple("MalformedQuery", ()), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ()  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)

class MalformedFragment(_coconut_union_URIParseError, _coconut.collections.namedtuple("MalformedFragment", ()), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ()  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)

class MalformedHost(_coconut_union_URIParseError, _coconut.collections.namedtuple("MalformedHost", ()), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ()  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)

class MalformedPort(_coconut_union_URIParseError, _coconut.collections.namedtuple("MalformedPort", ()), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ()  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)

class MalformedPath(_coconut_union_URIParseError, _coconut.collections.namedtuple("MalformedPath", ()), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ()  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)

class OtherError(_coconut_union_URIParseError, _coconut.NamedTuple("OtherError", [("message", 'str')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('message',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        message: str  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #170 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    URIParseError: _coconut.typing.TypeAlias = MalformedScheme | MalformedUserInfo | MalformedQuery | MalformedFragment | MalformedHost | MalformedPort | MalformedPath | OtherError  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    _coconut_union_URIParseError.__union_variants__ = (MalformedScheme, MalformedUserInfo, MalformedQuery, MalformedFragment, MalformedHost, MalformedPort, MalformedPath, OtherError)  #157 (line in Coconut source)
    _coconut_union_URIParseError.__union__ = _coconut_union_URIParseError  #157 (line in Coconut source)
    URIParseError = _coconut_union_URIParseError  #157 (line in Coconut source)

def toAbsolute(scheme: Scheme, ref: URIRef) -> URI:  #173 (line in Coconut source)
    """
    toAbsolute :: Scheme -> URIRef a -> URIRef Absolute
    -- a relative reference with a scheme (a URI keeps the one that it has)
    """  #177 (line in Coconut source)
    return URI(scheme, *ref) if (_coconut.isinstance)(ref, RelativeRef) else ref  #178 (line in Coconut source)


# Parsing:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAbsolute)  #173 (line in Coconut source)


_ALPHA = "a-zA-Z"  #183 (line in Coconut source)
_UNRESERVED = _ALPHA + "0-9~._-"  #184 (line in Coconut source)
_SUB_DELIMS = "!$&'()*+,;="  #185 (line in Coconut source)
_PATH_CHARS = _SUB_DELIMS + ":@" + _UNRESERVED  #186 (line in Coconut source)
_QUERY_CHARS = "?/" + _PATH_CHARS.replace("=", "").replace("&", "")  #187 (line in Coconut source)

#: -- the errors that a parser can fail with, by how they're shown
_ERRORS: T.Mapping[str, URIParseError] = {  #190 (line in Coconut source)
    show(error): error  #191 (line in Coconut source)
    for error in (  #192 (line in Coconut source)
        MalformedScheme(NonAlphaLeading()), MalformedScheme(InvalidChars()),  #193 (line in Coconut source)
        MalformedScheme(MissingColon()), MalformedUserInfo(), MalformedQuery(),  #194 (line in Coconut source)
        MalformedFragment(), MalformedHost(), MalformedPort(), MalformedPath())}  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def _or_fail(p: Parser[_coconut_typevar_A_0], error: URIParseError) -> Parser[_coconut_typevar_A_0]:  #200 (line in Coconut source)
    return _coconut_tail_call_of(p.__alt__)(Parser.__fail__(show(error)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_fail)  #200 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def _maybe(p: Parser[_coconut_typevar_A_1]) -> Parser[Maybe[_coconut_typevar_A_1]]:  #204 (line in Coconut source)
    return _coconut_tail_call_of(option)(nothing, p.__fmap__(Just))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #204 (line in Coconut source)


def _byte(high: int, low: int) -> bytes:  #207 (line in Coconut source)
    return bytes([int(bytes([high, low]), 16),])  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byte)  #207 (line in Coconut source)


_hex_digit = satisfy(inClass("0-9a-fA-F"))  #210 (line in Coconut source)

#: -- a byte that's written as % and two digits
_encoded: Parser[bytes] = string(b"%").__bind__(  #213 (line in Coconut source)
    lambda _: _hex_digit.__bind__(lambda high: _hex_digit.__fmap__(_coconut_partial(_byte, high))))  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _some(chars: _coconut.typing.Callable[[int], bool]) -> Parser[bytes]:  #218 (line in Coconut source)
    return _coconut_tail_call_of(takeWhile1(chars).__alt__)(_encoded)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #218 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _text(chars: str) -> Parser[bytes]:  #221 (line in Coconut source)
    return _coconut_tail_call_of(_text_of)(inClass(chars))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _text_of(chars: _coconut.typing.Callable[[int], bool]) -> Parser[bytes]:  #224 (line in Coconut source)
    return _coconut_tail_call_of(many_(_some(chars)).__fmap__)(  #224 (line in Coconut source)
        b"".join)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #224 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _text1(chars: str) -> Parser[bytes]:  #229 (line in Coconut source)
    """Text with at least one character."""  #230 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)((_coconut.operator.add), _some(inClass(chars)), _text(chars))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text1)  #229 (line in Coconut source)


@do  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
async def _scheme() -> Parser[Scheme]:  #235 (line in Coconut source)
    first = await _or_fail(satisfy(inClass(_ALPHA)), MalformedScheme(NonAlphaLeading()))  #236 (line in Coconut source)
    rest = await option(b"", takeWhile1(inClass("-+." + _ALPHA + "0-9")))  #237 (line in Coconut source)
    return pure(Scheme(bytes([first,]) + rest))  #238 (line in Coconut source)



@do  #241 (line in Coconut source)
@_coconut_lazy_annotated  #242 (line in Coconut source)
async def _user_info() -> Parser[UserInfo]:  #242 (line in Coconut source)
    name = await _text(_SUB_DELIMS + _UNRESERVED)  #243 (line in Coconut source)
    password = await option(  #244 (line in Coconut source)
        b"", string(b":").__bind__(lambda _: _text(_SUB_DELIMS + ":" + _UNRESERVED)))  #245 (line in Coconut source)
    await word8(ord("@"))  #247 (line in Coconut source)
    return pure(UserInfo(name, password))  #248 (line in Coconut source)



@_coconut_tco  #251 (line in Coconut source)
def _octet(text: bytes) -> Parser[bytes]:  #251 (line in Coconut source)
    if len(text) <= 3 and int(text) <= 255:  #253 (line in Coconut source)
        return _coconut_tail_call_of(Parser.__pure__)(text)  #252 (line in Coconut source)
    return _coconut_tail_call_of(Parser.__fail__)("an octet")  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_octet)  #251 (line in Coconut source)


@do  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
async def _ip_v4() -> Parser[bytes]:  #259 (line in Coconut source)
    octet = takeWhile1(inClass("0-9")).__bind__(_octet)  #260 (line in Coconut source)
    first = await octet  #261 (line in Coconut source)
    rest = await match_(string(b".").__bind__(lambda _: octet))  #262 (line in Coconut source)
    third = await match_(string(b".").__bind__(lambda _: octet))  #263 (line in Coconut source)
    fourth = await match_(string(b".").__bind__(lambda _: octet))  #264 (line in Coconut source)
    return pure(first + rest[0] + third[0] + fourth[0])  #265 (line in Coconut source)



@do  #268 (line in Coconut source)
@_coconut_lazy_annotated  #269 (line in Coconut source)
async def _ip_v6() -> Parser[bytes]:  #269 (line in Coconut source)
    group = takeWhile1(inClass("0-9a-fA-F"))  #270 (line in Coconut source)
    colon = word8(ord(":"))  #271 (line in Coconut source)
    leading = await sepBy(group, colon)  #272 (line in Coconut source)
    elided = await option([], string(b"::").__fmap__(const([b"",])))  #273 (line in Coconut source)
    trailing = await many_(  #274 (line in Coconut source)
        takeTill((_coconut_complex_partial(_coconut.operator.eq, {1: ord(":")}, 2, ()))).__bind__(lambda xs: colon.__fmap__(const(xs))))  #275 (line in Coconut source)
    # (an IPv4 address at the end takes the place of two groups)
    length, final = await option(  #278 (line in Coconut source)
        (0, []),  #279 (line in Coconut source)
        _ip_v4().__fmap__(lambda ip: (2, [ip,])).__alt__(group.__fmap__(lambda last: (1, [last,]))))  #280 (line in Coconut source)
    if len(leading) + len(trailing) + length > 8:  #282 (line in Coconut source)
        return Parser.__fail__("too many digits in an IPv6 address")  #283 (line in Coconut source)
    # (nothing after the :: is an empty part)
    ending = [*trailing, *final] or elided  #285 (line in Coconut source)
    return pure(b":".join([b":".join(leading), *elided, *ending]))  #286 (line in Coconut source)



@do  #289 (line in Coconut source)
@_coconut_lazy_annotated  #290 (line in Coconut source)
async def _ip_future() -> Parser[bytes]:  #290 (line in Coconut source)
    await string(b"v")  #291 (line in Coconut source)
    version = await takeWhile1(inClass("0-9a-fA-F"))  #292 (line in Coconut source)
    await string(b".")  #293 (line in Coconut source)
    rest = await takeWhile1(inClass(_SUB_DELIMS + ":" + _UNRESERVED))  #294 (line in Coconut source)
    return pure(b"v" + version + b"." + rest)  #295 (line in Coconut source)



@do  #298 (line in Coconut source)
@_coconut_lazy_annotated  #299 (line in Coconut source)
async def _bracketed() -> Parser[bytes]:  #299 (line in Coconut source)
    await string(b"[")  #300 (line in Coconut source)
    address = await _ip_future().__alt__(_ip_v6())  #301 (line in Coconut source)
    await string(b"]")  #302 (line in Coconut source)
    return pure(address)  #303 (line in Coconut source)



@do  #306 (line in Coconut source)
@_coconut_lazy_annotated  #307 (line in Coconut source)
async def _authority() -> Parser[Authority]:  #307 (line in Coconut source)
    user = await _maybe(_user_info())  #308 (line in Coconut source)
    host = await _or_fail(  #309 (line in Coconut source)
        _bracketed().__alt__(_text1(_SUB_DELIMS + _UNRESERVED)), MalformedHost())  #310 (line in Coconut source)
    port = await _maybe(  #312 (line in Coconut source)
        string(b":").__bind__(lambda _: _or_fail(decimal, MalformedPort())).__fmap__(Port))  #313 (line in Coconut source)
    return pure(Authority(user, Host(host), port))  #315 (line in Coconut source)



_segments: Parser[bytes] = many_(  #318 (line in Coconut source)
    string(b"/").__bind__(lambda _: _text(_PATH_CHARS)).__fmap__((_coconut_left_section(_coconut.operator.add, b"/")))  #319 (line in Coconut source)
    ).__fmap__(b"".join)  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)


@do  #323 (line in Coconut source)
@_coconut_lazy_annotated  #324 (line in Coconut source)
async def _after_scheme(first: str) -> Parser[(_coconut.typing.Tuple[Maybe[Authority], bytes])]:  #324 (line in Coconut source)
    """
    An authority and a path. A path without either a / or an authority before it starts with
    a segment of some characters.
    """  #328 (line in Coconut source)
    start = await option(b"", string(b"//"))  #329 (line in Coconut source)
    authority = await (_maybe(_authority()) if start else Parser.__pure__(nothing))  #330 (line in Coconut source)
    beginning = await (Parser.__pure__(b"") if start else option(b"", _text1(first)))  #331 (line in Coconut source)
    rest = await _segments  #332 (line in Coconut source)
    return pure((authority, beginning + rest))  #333 (line in Coconut source)



@_coconut_tco  #336 (line in Coconut source)
def _query_item(options: URIParserOptions) -> Parser[(_coconut.typing.Tuple[bytes, bytes])]:  #336 (line in Coconut source)
    chars = _text_of(  #337 (line in Coconut source)
        (lambda c: c not in b"&#=%") if options.upoLaxQueryParsing else inClass(_QUERY_CHARS))  #338 (line in Coconut source)

    @do  #341 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parser": lambda: not TYPE_CHECKING and Parser, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes})  #342 (line in Coconut source)
    async def item() -> Parser[(_coconut.typing.Tuple[bytes, bytes])]:  #342 (line in Coconut source)
        key = await chars  #343 (line in Coconut source)
        if not key:  #344 (line in Coconut source)
            return pure((b"", b""))  #345 (line in Coconut source)
        value = await option(b"", string(b"=").__bind__(lambda _: chars))  #346 (line in Coconut source)
        return pure((key, value))  #347 (line in Coconut source)


    return _coconut_tail_call_of(_or_fail)(item(), MalformedQuery())  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_item)  #336 (line in Coconut source)


@do  #352 (line in Coconut source)
@_coconut_lazy_annotated  #353 (line in Coconut source)
async def _query(options: URIParserOptions) -> Parser[Query]:  #353 (line in Coconut source)
    char = await peekWord8  #354 (line in Coconut source)
    if char == Just(ord("?")):  #355 (line in Coconut source)
        await string(b"?")  #356 (line in Coconut source)
        items = await sepBy(_query_item(options), word8(ord("&")))  #357 (line in Coconut source)
        return pure(Query([(key, value) for key, value in items if key]))  #358 (line in Coconut source)
    return pure(Query([])) if char in (nothing, Just(ord("#"))) else (  #359 (line in Coconut source)
        Parser.__fail__(show(MalformedPath())))  #360 (line in Coconut source)



@do  #364 (line in Coconut source)
@_coconut_lazy_annotated  #365 (line in Coconut source)
async def _query_and_fragment(  #365 (line in Coconut source)
    options: URIParserOptions  #366 (line in Coconut source)
    ) -> Parser[(_coconut.typing.Tuple[Query, Maybe[bytes]])]:  #367 (line in Coconut source)
    query = await _query(options)  #368 (line in Coconut source)
    fragment = await _maybe(string(b"#").__bind__(lambda _: _text("?/" + _PATH_CHARS)))  #369 (line in Coconut source)
    await _or_fail(  #370 (line in Coconut source)
        endOfInput, MalformedQuery() if fragment == nothing else MalformedFragment())  #371 (line in Coconut source)
    return pure((query, fragment))  #373 (line in Coconut source)



@do  #376 (line in Coconut source)
@_coconut_lazy_annotated  #377 (line in Coconut source)
async def uriParser(options: URIParserOptions) -> Parser[URI]:  #377 (line in Coconut source)
    """
    uriParser :: URIParserOptions -> Parser (URIRef Absolute)
    -- for Data.Attoparsec.ByteString. It has to be the last thing in the input
    """  #381 (line in Coconut source)
    scheme = await _scheme()  #382 (line in Coconut source)
    await _or_fail(string(b":"), MalformedScheme(MissingColon()))  #383 (line in Coconut source)
    authority, path = await _after_scheme(_PATH_CHARS)  #384 (line in Coconut source)
    query, fragment = await _query_and_fragment(options)  #385 (line in Coconut source)
    return pure(URI(scheme, authority, path, query, fragment))  #386 (line in Coconut source)



@do  #389 (line in Coconut source)
@_coconut_lazy_annotated  #390 (line in Coconut source)
async def relativeRefParser(options: URIParserOptions) -> Parser[RelativeRef]:  #390 (line in Coconut source)
    """
    relativeRefParser :: URIParserOptions -> Parser (URIRef Relative)
    -- (a : before the first / would look like a scheme's)
    """  #394 (line in Coconut source)
    authority, path = await _after_scheme(_SUB_DELIMS + "@" + _UNRESERVED)  #395 (line in Coconut source)
    query, fragment = await _query_and_fragment(options)  #396 (line in Coconut source)
    return pure(RelativeRef(authority, path, query, fragment))  #397 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def _parsed(p: Parser[_coconut_typevar_A_2], text: bytes) -> Either[URIParseError, _coconut_typevar_A_2]:  #400 (line in Coconut source)
    _coconut_case_match_to_0 = parseOnly(  #400 (line in Coconut source)
        p, text)  #401 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #403 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #403 (line in Coconut source)
        x = _coconut_sentinel  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #403 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #403 (line in Coconut source)
            _coconut_case_match_check_0 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_0:  #403 (line in Coconut source)
        x = _coconut_match_set_name_x  #403 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #403 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #403 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #404 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #404 (line in Coconut source)
            message = _coconut_sentinel  #404 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #404 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #404 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_1[0]  #404 (line in Coconut source)
                _coconut_case_match_check_0 = True  #404 (line in Coconut source)
        if _coconut_case_match_check_0:  #404 (line in Coconut source)
            message = _coconut_match_set_name_message  #404 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #404 (line in Coconut source)
            return _coconut_tail_call_of(Left)(_error(re.sub("^Failed reading: ", "", message)))  #404 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #400 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #400 (line in Coconut source)
                _coconut.match_already_handled()  #400 (line in Coconut source)
            else:  #400 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #400 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #400 (line in Coconut source)

    raise _coconut_MatchError('def _parsed[A](p: Parser[A], text: bytes) -> Either[URIParseError, A] = match parseOnly(p, text):', _coconut_case_match_to_0)  #400 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #400 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _error(message: str) -> URIParseError:  #407 (line in Coconut source)
    return _coconut_tail_call_of(_ERRORS.get)(message, OtherError(message))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error)  #407 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def parseURI(options: URIParserOptions, text: bytes) -> Either[URIParseError, URI]:  #410 (line in Coconut source)
    """
    parseURI :: URIParserOptions -> ByteString -> Either URIParseError (URIRef Absolute)
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(uriParser(options), text)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURI)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def parseRelativeRef(  #417 (line in Coconut source)
    options: URIParserOptions,  #418 (line in Coconut source)
    text: bytes  #419 (line in Coconut source)
    ) -> Either[URIParseError, RelativeRef]:  #420 (line in Coconut source)
    """
    parseRelativeRef :: URIParserOptions -> ByteString -> Either URIParseError (URIRef Relative)
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(relativeRefParser(options), text)  #424 (line in Coconut source)


# Normalizing:

#: httpDefaultPorts :: Map Scheme Port
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelativeRef)  #417 (line in Coconut source)


httpDefaultPorts: T.Mapping[Scheme, Port] = frozendict(  #430 (line in Coconut source)
    {Scheme(b"http"): Port(80), Scheme(b"https"): Port(443)})  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #430 (line in Coconut source)


class URINormalizationOptions(_coconut.NamedTuple("URINormalizationOptions", [("unoDowncaseScheme", 'bool'), ("unoDowncaseHost", 'bool'), ("unoDropDefPort", 'bool'), ("unoSlashEmptyPath", 'bool'), ("unoDropExtraSlashes", 'bool'), ("unoSortParameters", 'bool'), ("unoRemoveDotSegments", 'bool'), ("unoDefaultPorts", 'T.Mapping[Scheme, Port]')])):  #435 (line in Coconut source)
    """
    data URINormalizationOptions = URINormalizationOptions
      {unoDowncaseScheme, unoDowncaseHost, unoDropDefPort, unoSlashEmptyPath,
       unoDropExtraSlashes, unoSortParameters, unoRemoveDotSegments :: Bool,
       unoDefaultPorts :: Map Scheme Port}
    """  #450 (line in Coconut source)
    __slots__ = ()  #435 (line in Coconut source)
    _coconut_is_data = True  #435 (line in Coconut source)
    __match_args__ = ('unoDowncaseScheme', 'unoDowncaseHost', 'unoDropDefPort', 'unoSlashEmptyPath', 'unoDropExtraSlashes', 'unoSortParameters', 'unoRemoveDotSegments', 'unoDefaultPorts')  #435 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #435 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #435 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #435 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #435 (line in Coconut source)
    def __eq__(self, other):  #435 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #435 (line in Coconut source)
    def __hash__(self):  #435 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #435 (line in Coconut source)
    if not TYPE_CHECKING:  #435 (line in Coconut source)
        unoDowncaseScheme: bool  #435 (line in Coconut source)
        unoDowncaseHost: bool  #435 (line in Coconut source)
        unoDropDefPort: bool  #435 (line in Coconut source)
        unoSlashEmptyPath: bool  #435 (line in Coconut source)
        unoDropExtraSlashes: bool  #435 (line in Coconut source)
        unoSortParameters: bool  #435 (line in Coconut source)
        unoRemoveDotSegments: bool  #435 (line in Coconut source)
        unoDefaultPorts: T.Mapping[Scheme, Port]  #435 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #435 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #435 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #435 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #435 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #435 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unoDowncaseScheme, unoDowncaseHost, unoDropDefPort, unoSlashEmptyPath, unoDropExtraSlashes, unoSortParameters, unoRemoveDotSegments, unoDefaultPorts,) = _coconut.data_field_getters(8)  #435 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #435 (line in Coconut source)
    def __new__(cls,  #435 (line in Coconut source)
        unoDowncaseScheme: bool=False,  #436 (line in Coconut source)
        unoDowncaseHost: bool=False,  #437 (line in Coconut source)
        unoDropDefPort: bool=False,  #438 (line in Coconut source)
        unoSlashEmptyPath: bool=False,  #439 (line in Coconut source)
        unoDropExtraSlashes: bool=False,  #440 (line in Coconut source)
        unoSortParameters: bool=False,  #441 (line in Coconut source)
        unoRemoveDotSegments: bool=False,  #442 (line in Coconut source)
        unoDefaultPorts: T.Mapping[Scheme, Port]=httpDefaultPorts):  #443 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unoDowncaseScheme, unoDowncaseHost, unoDropDefPort, unoSlashEmptyPath, unoDropExtraSlashes, unoSortParameters, unoRemoveDotSegments, unoDefaultPorts))  #435 (line in Coconut source)
    if not TYPE_CHECKING:  #435 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #435 (line in Coconut source)
        _field_defaults = {"unoDowncaseScheme": __new__.__defaults__[0], "unoDowncaseHost": __new__.__defaults__[1], "unoDropDefPort": __new__.__defaults__[2], "unoSlashEmptyPath": __new__.__defaults__[3], "unoDropExtraSlashes": __new__.__defaults__[4], "unoSortParameters": __new__.__defaults__[5], "unoRemoveDotSegments": __new__.__defaults__[6], "unoDefaultPorts": __new__.__defaults__[7]}  #435 (line in Coconut source)
    __record_syntax__ = True  #451 (line in Coconut source)


    #: noNormalization :: URINormalizationOptions
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unoDowncaseScheme', 'unoDowncaseHost', 'unoDropDefPort', 'unoSlashEmptyPath', 'unoDropExtraSlashes', 'unoSortParameters', 'unoRemoveDotSegments', 'unoDefaultPorts'))  #451 (line in Coconut source)

noNormalization = URINormalizationOptions()  #455 (line in Coconut source)

#: rfc3986Normalization :: URINormalizationOptions -- what's the same for every scheme
rfc3986Normalization = URINormalizationOptions(  #458 (line in Coconut source)
    unoDowncaseScheme=True, unoDowncaseHost=True, unoRemoveDotSegments=True)  #459 (line in Coconut source)

#: httpNormalization :: URINormalizationOptions -- what's the same for HTTP
httpNormalization = rfc3986Normalization._replace(  #463 (line in Coconut source)
    unoDropDefPort=True, unoSlashEmptyPath=True)  #464 (line in Coconut source)

#: aggressiveNormalization :: URINormalizationOptions -- all of it, which can change what a URI means
aggressiveNormalization = httpNormalization._replace(  #468 (line in Coconut source)
    unoDropExtraSlashes=True, unoSortParameters=True)  #469 (line in Coconut source)


# (// after a dot segment is the start of an empty one, which .. would remove)
if TYPE_CHECKING:  #474 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    def _without_dots(path: bytes, kept: T.Tuple[bytes, ...]) -> bytes:  #474 (line in Coconut source)
        """RFC 3986's removal of . and .. from a path, given what's been kept so far."""  #474 (line in Coconut source)

        _coconut_case_item_0 = path  #477 (line in Coconut source)
        if _coconut.bool():  #477 (line in Coconut source)
            return b"".join(kept)  #477 (line in Coconut source)
        _coconut_case_item_1 = path  #478 (line in Coconut source)
        if _coconut.bool():  #478 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #478 (line in Coconut source)
            return _without_dots(_coconut_case_rest_0, kept)  #478 (line in Coconut source)
        _coconut_case_item_2 = path  #479 (line in Coconut source)
        if _coconut.bool():  #479 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #479 (line in Coconut source)
            return _without_dots(_coconut_case_rest_1, kept)  #479 (line in Coconut source)
        _coconut_case_item_3 = path  #480 (line in Coconut source)
        if _coconut.bool():  #480 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #480 (line in Coconut source)
            return _without_dots(b"/" + _coconut_case_rest_2, kept)  #480 (line in Coconut source)
        if _coconut.bool():  #481 (line in Coconut source)
            return _without_dots(b"/", kept)  #481 (line in Coconut source)
        _coconut_case_item_4 = path  #482 (line in Coconut source)
        if _coconut.bool():  #482 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #482 (line in Coconut source)
            return _without_dots(b"/" + _coconut_case_rest_3, kept[:-1])  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            return _without_dots(b"/", kept[:-1])  #483 (line in Coconut source)
        found = T.cast(re.Match[bytes], re.match(br"/?[^/]*", path))  #485 (line in Coconut source)
        return _without_dots(path[found.end():], (*kept, found[0]))  #486 (line in Coconut source)


else:  #474 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    @_coconut_match_params('0 path, kept', {"path": 'bytes', "kept": 'T.Tuple[bytes, ...]', "return": 'bytes'})  #474 (line in Coconut source)
    def _without_dots(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #474 (line in Coconut source)
        """RFC 3986's removal of . and .. from a path, given what's been kept so far."""  #474 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #474 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #474 (line in Coconut source)
        while True:  #474 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #474 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #474 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #474 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #474 (line in Coconut source)
            if not _coconut_match_check_0:  #477 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #477 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #477 (line in Coconut source)
                    _coconut_match_set_name_kept = _coconut_match_temp_3  #477 (line in Coconut source)
                    if not _coconut_match_kwargs:  #477 (line in Coconut source)
                        _coconut_match_check_0 = True  #477 (line in Coconut source)
                if _coconut_match_check_0:  #477 (line in Coconut source)
                    _coconut_match_check_0 = False  #477 (line in Coconut source)
                    if not _coconut_match_check_0:  #477 (line in Coconut source)
                        if _coconut_match_temp_2 == b"":  #477 (line in Coconut source)
                            _coconut_match_check_0 = True  #477 (line in Coconut source)

                    if not _coconut_match_check_0:  #477 (line in Coconut source)
                        if _coconut_match_temp_2 == b".":  #477 (line in Coconut source)
                            _coconut_match_check_0 = True  #477 (line in Coconut source)

                    if not _coconut_match_check_0:  #477 (line in Coconut source)
                        if _coconut_match_temp_2 == b"..":  #477 (line in Coconut source)
                            _coconut_match_check_0 = True  #477 (line in Coconut source)

                if _coconut_match_check_0:  #477 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #477 (line in Coconut source)

                    return b"".join(kept)  #477 (line in Coconut source)

            if not _coconut_match_check_0:  #478 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.bytes)) and (_coconut.len(_coconut_match_args[0]) >= 3) and (_coconut_match_args[0].startswith(b"../")):  #478 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #478 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0][3:]  #478 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_4  #478 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_5  #478 (line in Coconut source)
                        if not _coconut_match_kwargs:  #478 (line in Coconut source)
                            _coconut_match_check_0 = True  #478 (line in Coconut source)
                if _coconut_match_check_0:  #478 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #478 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #478 (line in Coconut source)

                    try:  #478 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #478 (line in Coconut source)
                    except _coconut.NameError:  #478 (line in Coconut source)
                        _coconut_tre_check_0 = False  #478 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #478 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, kept)  #478 (line in Coconut source)
                        continue  #478 (line in Coconut source)
                    else:  #478 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(rest, kept)  #478 (line in Coconut source)


            if not _coconut_match_check_0:  #479 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #479 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.bytes)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith(b"./")):  #479 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #479 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0][2:]  #479 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_6  #479 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_7  #479 (line in Coconut source)
                        if not _coconut_match_kwargs:  #479 (line in Coconut source)
                            _coconut_match_check_0 = True  #479 (line in Coconut source)
                if _coconut_match_check_0:  #479 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #479 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #479 (line in Coconut source)

                    try:  #479 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #479 (line in Coconut source)
                    except _coconut.NameError:  #479 (line in Coconut source)
                        _coconut_tre_check_0 = False  #479 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #479 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, kept)  #479 (line in Coconut source)
                        continue  #479 (line in Coconut source)
                    else:  #479 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(rest, kept)  #479 (line in Coconut source)


            if not _coconut_match_check_0:  #480 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.bytes)) and (_coconut.len(_coconut_match_args[0]) >= 3) and (_coconut_match_args[0].startswith(b"/./")):  #480 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #480 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0][3:]  #480 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_8  #480 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9  #480 (line in Coconut source)
                        if not _coconut_match_kwargs:  #480 (line in Coconut source)
                            _coconut_match_check_0 = True  #480 (line in Coconut source)
                if _coconut_match_check_0:  #480 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #480 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #480 (line in Coconut source)

                    try:  #480 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #480 (line in Coconut source)
                    except _coconut.NameError:  #480 (line in Coconut source)
                        _coconut_tre_check_0 = False  #480 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #480 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(b"/" + rest, kept)  #480 (line in Coconut source)
                        continue  #480 (line in Coconut source)
                    else:  #480 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(b"/" + rest, kept)  #480 (line in Coconut source)


            if not _coconut_match_check_0:  #481 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                    if _coconut_match_args[0] == b"/.":  #481 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #481 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_10  #481 (line in Coconut source)
                        if not _coconut_match_kwargs:  #481 (line in Coconut source)
                            _coconut_match_check_0 = True  #481 (line in Coconut source)
                if _coconut_match_check_0:  #481 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #481 (line in Coconut source)

                    try:  #481 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #481 (line in Coconut source)
                    except _coconut.NameError:  #481 (line in Coconut source)
                        _coconut_tre_check_0 = False  #481 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #481 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(b"/", kept)  #481 (line in Coconut source)
                        continue  #481 (line in Coconut source)
                    else:  #481 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(b"/", kept)  #481 (line in Coconut source)


            if not _coconut_match_check_0:  #482 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.bytes)) and (_coconut.len(_coconut_match_args[0]) >= 4) and (_coconut_match_args[0].startswith(b"/../")):  #482 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #482 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0][4:]  #482 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_11  #482 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #482 (line in Coconut source)
                        if not _coconut_match_kwargs:  #482 (line in Coconut source)
                            _coconut_match_check_0 = True  #482 (line in Coconut source)
                if _coconut_match_check_0:  #482 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #482 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #482 (line in Coconut source)

                    try:  #482 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #482 (line in Coconut source)
                    except _coconut.NameError:  #482 (line in Coconut source)
                        _coconut_tre_check_0 = False  #482 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #482 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(b"/" + rest, kept[:-1])  #482 (line in Coconut source)
                        continue  #482 (line in Coconut source)
                    else:  #482 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(b"/" + rest, kept[:-1])  #482 (line in Coconut source)


            if not _coconut_match_check_0:  #483 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                    if _coconut_match_args[0] == b"/..":  #483 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #483 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_13  #483 (line in Coconut source)
                        if not _coconut_match_kwargs:  #483 (line in Coconut source)
                            _coconut_match_check_0 = True  #483 (line in Coconut source)
                if _coconut_match_check_0:  #483 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #483 (line in Coconut source)

                    try:  #483 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #483 (line in Coconut source)
                    except _coconut.NameError:  #483 (line in Coconut source)
                        _coconut_tre_check_0 = False  #483 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #483 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(b"/", kept[:-1])  #483 (line in Coconut source)
                        continue  #483 (line in Coconut source)
                    else:  #483 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(b"/", kept[:-1])  #483 (line in Coconut source)


            if not _coconut_match_check_0:  #484 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #484 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kept" in _coconut_match_kwargs)):  #484 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #484 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kept")  #484 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_14  #484 (line in Coconut source)
                    _coconut_match_set_name_kept = _coconut_match_temp_15  #484 (line in Coconut source)
                    if not _coconut_match_kwargs:  #484 (line in Coconut source)
                        _coconut_match_check_0 = True  #484 (line in Coconut source)
                if _coconut_match_check_0:  #484 (line in Coconut source)
                    path = _coconut_match_set_name_path  #484 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #484 (line in Coconut source)

                    found = T.cast(re.Match[bytes], re.match(br"/?[^/]*", path))  #485 (line in Coconut source)
                    try:  #486 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #486 (line in Coconut source)
                    except _coconut.NameError:  #486 (line in Coconut source)
                        _coconut_tre_check_0 = False  #486 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #486 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(path[found.end():], (*kept, found[0]))  #486 (line in Coconut source)
                        continue  #486 (line in Coconut source)
                    else:  #486 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(path[found.end():], (*kept, found[0]))  #486 (line in Coconut source)




            if _coconut_match_check_0 is False:  #474 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _without_dots', _coconut_match_args, _coconut_match_kwargs)  #474 (line in Coconut source)
            return None  #474 (line in Coconut source)

    _coconut_recursive_func_0 = _without_dots  #474 (line in Coconut source)



@_coconut_tco  #489 (line in Coconut source)
def urlEncode(unreserved: _coconut.typing.Iterable[int], text: bytes) -> Builder:  #489 (line in Coconut source)
    """
    urlEncode :: [Word8] -> ByteString -> Builder
    -- %-encodes all but letters, digits, and the bytes that are given
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(_encode(bytes(unreserved), text))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncode)  #489 (line in Coconut source)


def _encode(unreserved: bytes, text: bytes) -> bytes:  #497 (line in Coconut source)
    return b"".join(  #498 (line in Coconut source)
        (bytes([c,]) if bytes([c,]).isalnum() or c in unreserved else b"%%%02X" % c  #499 (line in Coconut source)
        for c in text))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def _encode_query(text: bytes) -> bytes:  #504 (line in Coconut source)
    return _coconut_tail_call_of(_encode)(b"~._-", text)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_query)  #504 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _encode_path(text: bytes) -> bytes:  #507 (line in Coconut source)
    return _coconut_tail_call_of(_encode)(b"~._-:@&=+$,", text)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_path)  #507 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def urlEncodeQuery(text: bytes) -> Builder:  #510 (line in Coconut source)
    """
    urlEncodeQuery :: ByteString -> Builder
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(_encode_query(text))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeQuery)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def urlEncodePath(text: bytes) -> Builder:  #517 (line in Coconut source)
    """
    urlEncodePath :: ByteString -> Builder
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(_encode_path(text))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodePath)  #517 (line in Coconut source)


def _written_path(options: URINormalizationOptions, path: bytes) -> bytes:  #524 (line in Coconut source)
    if options.unoSlashEmptyPath and not path:  #525 (line in Coconut source)
        return b"/"  #526 (line in Coconut source)
    kept = _without_dots(path, ()) if options.unoRemoveDotSegments else path  #527 (line in Coconut source)
    first, *rest = kept.split(b"/")  #528 (line in Coconut source)
    segments = [first, *(filter(bool, rest) if options.unoDropExtraSlashes else rest)]  #529 (line in Coconut source)
    return b"/" if kept and segments == [b"",] else b"/".join(map(_encode_path, segments))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written_path)  #524 (line in Coconut source)


def serializeQuery_(options: URINormalizationOptions, query: Query) -> bytes:  #533 (line in Coconut source)
    """
    serializeQuery' :: URINormalizationOptions -> Query -> ByteString
    """  #536 (line in Coconut source)
    _coconut_where_pairs_0 = (  #540 (line in Coconut source)
        sorted(query.queryPairs, key=_coconut.operator.itemgetter((0)))  #541 (line in Coconut source)
        if options.unoSortParameters  #542 (line in Coconut source)
        else query.queryPairs)  #543 (line in Coconut source)


    return b"?" + b"&".join(  #537 (line in Coconut source)
        (_encode_query(key) + b"=" + _encode_query(value) for key, value in _coconut_where_pairs_0)) if _coconut_where_pairs_0 else b""  #538 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeQuery_)  #533 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def serializeFragment_(fragment: Maybe[bytes]) -> bytes:  #547 (line in Coconut source)
    """
    serializeFragment' :: Maybe ByteString -> ByteString
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(b"", _coconut_forward_compose(_encode_query, (_coconut_left_section(_coconut.operator.add, b"#"))), fragment)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeFragment_)  #547 (line in Coconut source)


def serializeUserInfo_(user: UserInfo) -> bytes:  #554 (line in Coconut source)
    """
    serializeUserInfo' :: UserInfo -> ByteString
    -- (what isn't allowed in a name or a password is %-encoded, which Haskell forgets)
    """  #558 (line in Coconut source)
    return _encode_user(user.uiUsername) + b":" + _encode_user(user.uiPassword) + b"@"  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeUserInfo_)  #554 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def _encode_user(text: bytes) -> bytes:  #562 (line in Coconut source)
    return _coconut_tail_call_of(_encode)(b"~._-!$&'()*+,;=", text)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_user)  #562 (line in Coconut source)


def serializeAuthority_(  #565 (line in Coconut source)
    options: URINormalizationOptions,  #566 (line in Coconut source)
    scheme: Maybe[Scheme],  #567 (line in Coconut source)
    authority: Authority  #568 (line in Coconut source)
    ) -> bytes:  #569 (line in Coconut source)
    """
    serializeAuthority' :: URINormalizationOptions -> Maybe Scheme -> Authority -> ByteString
    """  #572 (line in Coconut source)
    host = authority.authorityHost.hostBS  #573 (line in Coconut source)
    default = scheme.__bind__(lambda name: _lookup(name, options.unoDefaultPorts))  #574 (line in Coconut source)
    is_default = options.unoDropDefPort and authority.authorityPort == default  #575 (line in Coconut source)
    return b"".join([  #576 (line in Coconut source)
            b"//",  #578 (line in Coconut source)
            maybe(b"", serializeUserInfo_, authority.authorityUserInfo),  #579 (line in Coconut source)
            _in_brackets(host.lower() if options.unoDowncaseHost else host),  #580 (line in Coconut source)
            b"" if is_default else maybe(  #581 (line in Coconut source)
                b"", lambda port: b":%d" % port.portNumber, authority.authorityPort)])  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeAuthority_)  #565 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def _lookup(scheme: Scheme, ports: T.Mapping[Scheme, Port]) -> Maybe[Port]:  #588 (line in Coconut source)
    if scheme in ports:  #589 (line in Coconut source)
        return _coconut_tail_call_of(Just)(ports[scheme])  #589 (line in Coconut source)
    return nothing  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #588 (line in Coconut source)


def _in_brackets(host: bytes) -> bytes:  #592 (line in Coconut source)
    """An IPv6 address needs its brackets back, which Haskell forgets."""  #593 (line in Coconut source)
    return b"[" + host + b"]" if b":" in host else host  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_brackets)  #592 (line in Coconut source)


if TYPE_CHECKING:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    def normalizeURIRef_(options: URINormalizationOptions, ref: URIRef) -> bytes:  #597 (line in Coconut source)
        """
    normalizeURIRef' :: URINormalizationOptions -> URIRef a -> ByteString
    """  #597 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #597 (line in Coconut source)
            if _coconut.isinstance(ref, URI) or _coconut.isinstance(ref, RelativeRef):  #597 (line in Coconut source)
                pass  #597 (line in Coconut source)
            else:  #597 (line in Coconut source)
                _coconut.match_must_be_total(ref)  #597 (line in Coconut source)
        if _coconut.isinstance(ref, URI):  #602 (line in Coconut source)
            scheme = ref.uriScheme  #602 (line in Coconut source)
            _coconut_case_authority_0 = ref.uriAuthority  #602 (line in Coconut source)
            _coconut_case_path_0 = ref.uriPath  #602 (line in Coconut source)
            _coconut_case_query_0 = ref.uriQuery  #602 (line in Coconut source)
            _coconut_case_fragment_0 = ref.uriFragment  #602 (line in Coconut source)
            name = scheme.schemeBS.lower() if options.unoDowncaseScheme else scheme.schemeBS  #603 (line in Coconut source)
            return (  #604 (line in Coconut source)
                name  #605 (line in Coconut source)
                + b":"  #606 (line in Coconut source)
                + _written(options, Just(Scheme(name)), _coconut_case_authority_0, _coconut_case_path_0, _coconut_case_query_0, _coconut_case_fragment_0))  #607 (line in Coconut source)
        if _coconut.isinstance(ref, RelativeRef):  #609 (line in Coconut source)
            _coconut_case_authority_1 = ref.rrAuthority  #609 (line in Coconut source)
            _coconut_case_path_1 = ref.rrPath  #609 (line in Coconut source)
            _coconut_case_query_1 = ref.rrQuery  #609 (line in Coconut source)
            _coconut_case_fragment_1 = ref.rrFragment  #609 (line in Coconut source)
            return _written(  #609 (line in Coconut source)
                options, nothing, _coconut_case_authority_1, _coconut_case_path_1, _coconut_case_query_1, _coconut_case_fragment_1)  #610 (line in Coconut source)


        raise _coconut.NotImplementedError  #597 (line in Coconut source)
else:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    @_coconut_match_params('2 options, ref', {"options": 'URINormalizationOptions', "ref": 'URIRef', "return": 'bytes'})  #597 (line in Coconut source)
    def normalizeURIRef_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)
        """
    normalizeURIRef' :: URINormalizationOptions -> URIRef a -> ByteString
    """  #597 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #597 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #597 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #597 (line in Coconut source)
        if not _coconut_match_check_1:  #602 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #602 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #602 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #602 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, URI):  #602 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, URI, 'URI', 5)  #602 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #602 (line in Coconut source)
                        _coconut_match_set_name_scheme = _coconut_match_temp_17[0]  #602 (line in Coconut source)
                        _coconut_match_set_name_authority = _coconut_match_temp_17[1]  #602 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17[2]  #602 (line in Coconut source)
                        _coconut_match_set_name_query = _coconut_match_temp_17[3]  #602 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_17[4]  #602 (line in Coconut source)
                        if not _coconut_match_kwargs:  #602 (line in Coconut source)
                            _coconut_match_check_1 = True  #602 (line in Coconut source)
            if _coconut_match_check_1:  #602 (line in Coconut source)
                options = _coconut_match_set_name_options  #602 (line in Coconut source)
                scheme = _coconut_match_set_name_scheme  #602 (line in Coconut source)
                authority = _coconut_match_set_name_authority  #602 (line in Coconut source)
                path = _coconut_match_set_name_path  #602 (line in Coconut source)
                query = _coconut_match_set_name_query  #602 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #602 (line in Coconut source)

                name = scheme.schemeBS.lower() if options.unoDowncaseScheme else scheme.schemeBS  #603 (line in Coconut source)
                return (name  #605 (line in Coconut source)
                    + b":"  #606 (line in Coconut source)
                    + _written(options, Just(Scheme(name)), authority, path, query, fragment))  #607 (line in Coconut source)

        if not _coconut_match_check_1:  #609 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #609 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #609 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #609 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, RelativeRef):  #609 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, RelativeRef, 'RelativeRef', 4)  #609 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #609 (line in Coconut source)
                        _coconut_match_set_name_authority = _coconut_match_temp_19[0]  #609 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_19[1]  #609 (line in Coconut source)
                        _coconut_match_set_name_query = _coconut_match_temp_19[2]  #609 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_19[3]  #609 (line in Coconut source)
                        if not _coconut_match_kwargs:  #609 (line in Coconut source)
                            _coconut_match_check_1 = True  #609 (line in Coconut source)
            if _coconut_match_check_1:  #609 (line in Coconut source)
                options = _coconut_match_set_name_options  #609 (line in Coconut source)
                authority = _coconut_match_set_name_authority  #609 (line in Coconut source)
                path = _coconut_match_set_name_path  #609 (line in Coconut source)
                query = _coconut_match_set_name_query  #609 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #609 (line in Coconut source)

                return _coconut_tail_call_of(_written)(  #609 (line in Coconut source)
                    options, nothing, authority, path, query, fragment)  #610 (line in Coconut source)



        if _coconut_match_check_1 is False:  #597 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def normalizeURIRef_', _coconut_match_args, _coconut_match_kwargs)  #597 (line in Coconut source)




def _written(  #614 (line in Coconut source)
    options: URINormalizationOptions,  #615 (line in Coconut source)
    scheme: Maybe[Scheme],  #616 (line in Coconut source)
    authority: Maybe[Authority],  #617 (line in Coconut source)
    path: bytes,  #618 (line in Coconut source)
    query: Query,  #619 (line in Coconut source)
    fragment: Maybe[bytes]  #620 (line in Coconut source)
    ) -> bytes:  #621 (line in Coconut source)
    return b"".join([  #622 (line in Coconut source)
            maybe(b"", _coconut_partial(serializeAuthority_, options, scheme), authority),  #624 (line in Coconut source)
            _written_path(options, path),  #625 (line in Coconut source)
            serializeQuery_(options, query),  #626 (line in Coconut source)
            serializeFragment_(fragment)])  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #614 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def normalizeURIRef(options: URINormalizationOptions, ref: URIRef) -> Builder:  #632 (line in Coconut source)
    """
    normalizeURIRef :: URINormalizationOptions -> URIRef a -> Builder
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(normalizeURIRef_(options, ref))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeURIRef)  #632 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def serializeURIRef_(ref: URIRef) -> bytes:  #639 (line in Coconut source)
    """
    serializeURIRef' :: URIRef a -> ByteString
    -- as it is, except that what's %-encoded doesn't have to be the same as before
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(normalizeURIRef_)(noNormalization, ref)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeURIRef_)  #639 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def serializeURIRef(ref: URIRef) -> Builder:  #647 (line in Coconut source)
    """
    serializeURIRef :: URIRef a -> Builder
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(serializeURIRef_(ref))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeURIRef)  #647 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def serializeQuery(options: URINormalizationOptions, query: Query) -> Builder:  #654 (line in Coconut source)
    """
    serializeQuery :: URINormalizationOptions -> Query -> Builder
    """  #657 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(serializeQuery_(options, query))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeQuery)  #654 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def serializeFragment(fragment: Maybe[bytes]) -> Builder:  #661 (line in Coconut source)
    """
    serializeFragment :: Maybe ByteString -> Builder
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(serializeFragment_(fragment))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeFragment)  #661 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def serializeAuthority(  #668 (line in Coconut source)
    options: URINormalizationOptions,  #669 (line in Coconut source)
    scheme: Maybe[Scheme],  #670 (line in Coconut source)
    authority: Authority  #671 (line in Coconut source)
    ) -> Builder:  #672 (line in Coconut source)
    """
    serializeAuthority :: URINormalizationOptions -> Maybe Scheme -> Authority -> Builder
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(serializeAuthority_(options, scheme, authority))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeAuthority)  #668 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def serializeUserInfo(user: UserInfo) -> Builder:  #679 (line in Coconut source)
    """
    serializeUserInfo :: UserInfo -> Builder
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(serializeUserInfo_(user))  #683 (line in Coconut source)


# Lenses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeUserInfo)  #679 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def _field(*names: str) -> T.Any:  #689 (line in Coconut source)
    """A lens to a field, by its name in whichever of the types a value has."""  #690 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #691 (line in Coconut source)
        lambda x: getattr(x, _name_in(names, x)),  #692 (line in Coconut source)
        lambda x, new: x._replace(**{_name_in(names, x): new}))  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #689 (line in Coconut source)


def _name_in(names: _coconut.typing.Iterable[str], x: T.Any) -> str:  #697 (line in Coconut source)
    return next(  #697 (line in Coconut source)
        (name for name in names if name in x._fields))  #698 (line in Coconut source)


#: schemeBSL :: Lens' Scheme ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_in)  #697 (line in Coconut source)


schemeBSL = _field("schemeBS")  #703 (line in Coconut source)
#: hostBSL :: Lens' Host ByteString
hostBSL = _field("hostBS")  #705 (line in Coconut source)
#: portNumberL :: Lens' Port Int
portNumberL = _field("portNumber")  #707 (line in Coconut source)
#: authorityUserInfoL :: Lens' Authority (Maybe UserInfo)
authorityUserInfoL = _field("authorityUserInfo")  #709 (line in Coconut source)
#: authorityHostL :: Lens' Authority Host
authorityHostL = _field("authorityHost")  #711 (line in Coconut source)
#: authorityPortL :: Lens' Authority (Maybe Port)
authorityPortL = _field("authorityPort")  #713 (line in Coconut source)
#: uiUsernameL :: Lens' UserInfo ByteString
uiUsernameL = _field("uiUsername")  #715 (line in Coconut source)
#: uiPasswordL :: Lens' UserInfo ByteString
uiPasswordL = _field("uiPassword")  #717 (line in Coconut source)
#: queryPairsL :: Lens' Query [(ByteString, ByteString)]
queryPairsL = _field("queryPairs")  #719 (line in Coconut source)
#: uriSchemeL :: Lens' (URIRef Absolute) Scheme
uriSchemeL = _field("uriScheme")  #721 (line in Coconut source)
#: authorityL :: Lens' (URIRef a) (Maybe Authority)
authorityL = _field("uriAuthority", "rrAuthority")  #723 (line in Coconut source)
#: pathL :: Lens' (URIRef a) ByteString
pathL = _field("uriPath", "rrPath")  #725 (line in Coconut source)
#: queryL :: Lens' (URIRef a) Query
queryL = _field("uriQuery", "rrQuery")  #727 (line in Coconut source)
#: fragmentL :: Lens' (URIRef a) (Maybe ByteString)
fragmentL = _field("uriFragment", "rrFragment")  #729 (line in Coconut source)


__all__ = [  #732 (line in Coconut source)
    "Scheme",  #733 (line in Coconut source)
    "Host",  #734 (line in Coconut source)
    "Port",  #735 (line in Coconut source)
    "Authority",  #736 (line in Coconut source)
    "UserInfo",  #737 (line in Coconut source)
    "Query",  #738 (line in Coconut source)
    "URIRef",  #739 (line in Coconut source)
    "URI",  #740 (line in Coconut source)
    "RelativeRef",  #741 (line in Coconut source)
    "SchemaError", "NonAlphaLeading", "InvalidChars", "MissingColon", "URIParseError",  #742 (line in Coconut source)
    "MalformedScheme", "MalformedUserInfo", "MalformedQuery", "MalformedFragment",  #743 (line in Coconut source)
    "MalformedHost", "MalformedPort", "MalformedPath", "OtherError", "URIParserOptions",  #744 (line in Coconut source)
    "strictURIParserOptions", "laxURIParserOptions", "URINormalizationOptions",  #745 (line in Coconut source)
    "noNormalization",  #746 (line in Coconut source)
    "rfc3986Normalization",  #747 (line in Coconut source)
    "httpNormalization",  #748 (line in Coconut source)
    "aggressiveNormalization",  #749 (line in Coconut source)
    "httpDefaultPorts", "toAbsolute", "parseURI", "parseRelativeRef", "uriParser",  #750 (line in Coconut source)
    "relativeRefParser", "serializeURIRef", "serializeURIRef_", "serializeQuery",  #751 (line in Coconut source)
    "serializeQuery_", "serializeFragment", "serializeFragment_", "serializeAuthority",  #752 (line in Coconut source)
    "serializeAuthority_", "serializeUserInfo", "serializeUserInfo_", "normalizeURIRef",  #753 (line in Coconut source)
    "normalizeURIRef_",  #754 (line in Coconut source)
    "urlEncodeQuery",  #755 (line in Coconut source)
    "urlEncodePath",  #756 (line in Coconut source)
    "urlEncode",  #757 (line in Coconut source)
    "schemeBSL",  #758 (line in Coconut source)
    "hostBSL",  #759 (line in Coconut source)
    "portNumberL",  #760 (line in Coconut source)
    "authorityUserInfoL",  #761 (line in Coconut source)
    "authorityHostL",  #762 (line in Coconut source)
    "authorityPortL",  #763 (line in Coconut source)
    "uiUsernameL",  #764 (line in Coconut source)
    "uiPasswordL",  #765 (line in Coconut source)
    "queryPairsL",  #766 (line in Coconut source)
    "uriSchemeL",  #767 (line in Coconut source)
    "authorityL",  #768 (line in Coconut source)
    "pathL",  #769 (line in Coconut source)
    "queryL",  #770 (line in Coconut source)
    "fragmentL"]  #771 (line in Coconut source)
