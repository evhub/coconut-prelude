#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3bd01c00

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Witch/Encoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Witch.Encoding: bytes that say how they're encoded, for conversions to and from text.

    into(UTF_8, "é") == UTF_8(b"\\xc3\\xa9")
    tryInto(str, UTF_8(b"\\xc3\\xa9")) == Right("é")

Haskell has a tag on ByteStrings for each encoding. Here each is a newtype, and there are
no separate ones for lazy ByteStrings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.newtype import Wrapper  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Witch.Internal import Always  #16 (line in Coconut source)
from prelude.Witch.Internal import From  #16 (line in Coconut source)
from prelude.Witch.Internal import Sometimes  #16 (line in Coconut source)
from prelude.Witch.Internal import TryFrom  #16 (line in Coconut source)
from prelude.Witch.Internal import declare  #16 (line in Coconut source)


@deriving(Ord, Read)  #19 (line in Coconut source)
class ISO_8859_1(_coconut.NamedTuple("ISO_8859_1", [("unTagged", 'bytes')]), Wrapper):  #20 (line in Coconut source)
    """type ISO_8859_1 = Tagged "ISO-8859-1" -- (Latin1S and Latin1L are ISO_8859_1 of ByteStrings)"""  #21 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('unTagged',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        unTagged: bytes  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTagged,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTagged',))  #20 (line in Coconut source)

@deriving(Ord, Read)  #24 (line in Coconut source)
class UTF_8(_coconut.NamedTuple("UTF_8", [("unTagged", 'bytes')]), Wrapper):  #25 (line in Coconut source)
    """type UTF_8 = Tagged "UTF-8" -- (Utf8S and Utf8L)"""  #26 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('unTagged',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        unTagged: bytes  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTagged,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTagged',))  #25 (line in Coconut source)

@deriving(Ord, Read)  #29 (line in Coconut source)
class UTF_16LE(_coconut.NamedTuple("UTF_16LE", [("unTagged", 'bytes')]), Wrapper):  #30 (line in Coconut source)
    """type UTF_16LE = Tagged "UTF-16LE" -- (Utf16LS and Utf16LL)"""  #31 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('unTagged',)  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        unTagged: bytes  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTagged,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTagged',))  #30 (line in Coconut source)

@deriving(Ord, Read)  #34 (line in Coconut source)
class UTF_16BE(_coconut.NamedTuple("UTF_16BE", [("unTagged", 'bytes')]), Wrapper):  #35 (line in Coconut source)
    """type UTF_16BE = Tagged "UTF-16BE" -- (Utf16BS and Utf16BL)"""  #36 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('unTagged',)  #35 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        unTagged: bytes  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTagged,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #35 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #35 (line in Coconut source)
        __iter_getitem__ = None  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTagged',))  #35 (line in Coconut source)

@deriving(Ord, Read)  #39 (line in Coconut source)
class UTF_32LE(_coconut.NamedTuple("UTF_32LE", [("unTagged", 'bytes')]), Wrapper):  #40 (line in Coconut source)
    """type UTF_32LE = Tagged "UTF-32LE" -- (Utf32LS and Utf32LL)"""  #41 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('unTagged',)  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        unTagged: bytes  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTagged,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTagged',))  #40 (line in Coconut source)

@deriving(Ord, Read)  #44 (line in Coconut source)
class UTF_32BE(_coconut.NamedTuple("UTF_32BE", [("unTagged", 'bytes')]), Wrapper):  #45 (line in Coconut source)
    """type UTF_32BE = Tagged "UTF-32BE" -- (Utf32BS and Utf32BL)"""  #46 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('unTagged',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        unTagged: bytes  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTagged,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTagged',))  #45 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def _encoded(encoding: str, text: str) -> bytes:  #49 (line in Coconut source)
    """
    text in a Unicode encoding, with what isn't a character (half of a surrogate pair)
    replaced, as Haskell's Text does.
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(text.translate(dict.fromkeys(range(0xD800, 0xE000), "\ufffd")).encode)(encoding)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #49 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def _tried(func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[Exception, _coconut_typevar_A_0]:  #57 (line in Coconut source)
    try:  #58 (line in Coconut source)
        return Right(func())  #59 (line in Coconut source)
    except UnicodeError as exc:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Left)(exc)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tried)  #57 (line in Coconut source)


@From  #64 (line in Coconut source)
@_coconut_tco  #65 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
def _from_latin1(x: ISO_8859_1) -> str:  #65 (line in Coconut source)
    return _coconut_tail_call_of(x.unTagged.decode)("latin-1")  #65 (line in Coconut source)



@TryFrom  #68 (line in Coconut source)
@_coconut_tco  #69 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
def _to_latin1(text: str) -> Either[Exception, ISO_8859_1]:  #69 (line in Coconut source)
    return _coconut_tail_call_of(_tried)(lambda: ISO_8859_1(text.encode("latin-1")))  #70 (line in Coconut source)



def _declare_unicode(tp: T.Any, encoding: str) -> None:  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def encode(text: str) -> T.Any:  #74 (line in Coconut source)
        return _coconut_tail_call_of(tp)(_encoded(encoding, text))  #74 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode, None, lambda: {"str": lambda: str, "T": lambda: T})  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def decode(x: T.Any) -> Either[Exception, str]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(_tried)(lambda: x.unTagged.decode(encoding))  #77 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, lambda: {"T": lambda: T, "Either": lambda: Either, "Exception": lambda: Exception, "str": lambda: str})  #76 (line in Coconut source)


    declare(str, tp, Always(encode))  #79 (line in Coconut source)
    declare(tp, str, Sometimes(decode))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare_unicode)  #73 (line in Coconut source)


_declare_unicode(UTF_8, "utf-8")  #83 (line in Coconut source)
_declare_unicode(UTF_16LE, "utf-16-le")  #84 (line in Coconut source)
_declare_unicode(UTF_16BE, "utf-16-be")  #85 (line in Coconut source)
_declare_unicode(UTF_32LE, "utf-32-le")  #86 (line in Coconut source)
_declare_unicode(UTF_32BE, "utf-32-be")  #87 (line in Coconut source)


__all__ = ["ISO_8859_1", "UTF_8", "UTF_16LE", "UTF_16BE", "UTF_32LE", "UTF_32BE"]  #90 (line in Coconut source)
