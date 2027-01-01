#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff9a32d3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Codec/QRCode/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.QRCode.Internal: how QR codes are made (Codec.QRCode has the functions
to call).

A stream of bits is a str of 0s and 1s, and what Haskell's package calls a
Result is a Maybe. Data goes into a code in segments, whose lengths take more
bits in bigger codes, so a QRSegment is a function of the range of versions;
the smallest version that has room for all of them is the one to use. Its data
is padded, split into blocks that each get bytes to correct errors with, and
drawn in a zigzag around the patterns that a camera finds the code by. Last,
one of eight masks is laid over it, so that there are no large patches of one
color.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re as _re  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from itertools import groupby as _groupby  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.deriving import Bounded  #20 (line in Coconut source)
from prelude.base.deriving import Enum  #20 (line in Coconut source)
from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.enum import fromEnum  #21 (line in Coconut source)
from prelude.base.foldable import sequenceA  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #24 (line in Coconut source)
from prelude.Data.List import transpose  #25 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #26 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #26 (line in Coconut source)


# What there is to choose:


@deriving(Bounded, Enum)  #32 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ErrorLevel'))  #33 (line in Coconut source)
class _coconut_union_ErrorLevel(_coconut.union_base):  #33 (line in Coconut source)
    """
    data ErrorLevel = L | M | Q | H
    -- how much of a code can be unreadable: 7%, 15%, 25%, or 30%
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[L], _coconut.typing.Type[M], _coconut.typing.Type[Q], _coconut.typing.Type[H]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorLevel]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('L', 'M', 'Q', 'H')  #33 (line in Coconut source)
class L(_coconut_union_ErrorLevel, _coconut.collections.namedtuple("L", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class M(_coconut_union_ErrorLevel, _coconut.collections.namedtuple("M", ()), _coconut.union_variant):  #39 (line in Coconut source)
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

class Q(_coconut_union_ErrorLevel, _coconut.collections.namedtuple("Q", ()), _coconut.union_variant):  #40 (line in Coconut source)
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

class H(_coconut_union_ErrorLevel, _coconut.collections.namedtuple("H", ()), _coconut.union_variant):  #41 (line in Coconut source)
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    ErrorLevel: _coconut.typing.TypeAlias = L | M | Q | H  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_ErrorLevel.__union_variants__ = (L, M, Q, H)  #33 (line in Coconut source)
    _coconut_union_ErrorLevel.__union__ = _coconut_union_ErrorLevel  #33 (line in Coconut source)
    ErrorLevel = _coconut_union_ErrorLevel  #33 (line in Coconut source)

@deriving(Bounded, Enum)  #44 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Mask'))  #45 (line in Coconut source)
class _coconut_union_Mask(_coconut.union_base):  #45 (line in Coconut source)
    """
    data Mask = Mask0 | Mask1 | ... | Mask7
    """  #48 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Mask0], _coconut.typing.Type[Mask1], _coconut.typing.Type[Mask2], _coconut.typing.Type[Mask3], _coconut.typing.Type[Mask4], _coconut.typing.Type[Mask5], _coconut.typing.Type[Mask6], _coconut.typing.Type[Mask7]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mask]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Mask0', 'Mask1', 'Mask2', 'Mask3', 'Mask4', 'Mask5', 'Mask6', 'Mask7')  #45 (line in Coconut source)
class Mask0(_coconut_union_Mask, _coconut.collections.namedtuple("Mask0", ()), _coconut.union_variant):  #49 (line in Coconut source)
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

class Mask1(_coconut_union_Mask, _coconut.collections.namedtuple("Mask1", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class Mask2(_coconut_union_Mask, _coconut.collections.namedtuple("Mask2", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class Mask3(_coconut_union_Mask, _coconut.collections.namedtuple("Mask3", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Mask4(_coconut_union_Mask, _coconut.collections.namedtuple("Mask4", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class Mask5(_coconut_union_Mask, _coconut.collections.namedtuple("Mask5", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Mask6(_coconut_union_Mask, _coconut.collections.namedtuple("Mask6", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Mask7(_coconut_union_Mask, _coconut.collections.namedtuple("Mask7", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)



#: every error level, and every mask
if TYPE_CHECKING:  #45 (line in Coconut source)
    Mask: _coconut.typing.TypeAlias = Mask0 | Mask1 | Mask2 | Mask3 | Mask4 | Mask5 | Mask6 | Mask7  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Mask.__union_variants__ = (Mask0, Mask1, Mask2, Mask3, Mask4, Mask5, Mask6, Mask7)  #45 (line in Coconut source)
    _coconut_union_Mask.__union__ = _coconut_union_Mask  #45 (line in Coconut source)
    Mask = _coconut_union_Mask  #45 (line in Coconut source)

_LEVELS: _coconut.typing.Sequence[ErrorLevel] = (L(), M(), Q(), H())  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
_ALL_MASKS: _coconut.typing.Sequence[Mask] = (  #61 (line in Coconut source)
    Mask0(), Mask1(), Mask2(), Mask3(), Mask4(), Mask5(), Mask6(), Mask7())  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #61 (line in Coconut source)
    _coconut.globals())  #62 (line in Coconut source)


class _coconut_union_TextEncoding(_coconut.union_base):  #66 (line in Coconut source)
    """
    data TextEncoding
    -- how text that isn't only digits, capitals, or kanji is encoded. An ECI is
    --  a mark that says that it's UTF-8, which the standard asks for, but not
    --  every reader knows; most of them guess correctly without one
    """  #72 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Iso8859_1], _coconut.typing.Type[Utf8WithoutECI], _coconut.typing.Type[Utf8WithECI], _coconut.typing.Type[Iso8859_1OrUtf8WithoutECI], _coconut.typing.Type[Iso8859_1OrUtf8WithECI]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextEncoding]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('Iso8859_1', 'Utf8WithoutECI', 'Utf8WithECI', 'Iso8859_1OrUtf8WithoutECI', 'Iso8859_1OrUtf8WithECI')  #66 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TextEncoding = _coconut.class_named(_coconut_py_str('TextEncoding'))(_coconut_union_TextEncoding)  #66 (line in Coconut source)
class Iso8859_1(_coconut_union_TextEncoding, _coconut.collections.namedtuple("Iso8859_1", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class Utf8WithoutECI(_coconut_union_TextEncoding, _coconut.collections.namedtuple("Utf8WithoutECI", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class Utf8WithECI(_coconut_union_TextEncoding, _coconut.collections.namedtuple("Utf8WithECI", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class Iso8859_1OrUtf8WithoutECI(_coconut_union_TextEncoding, _coconut.collections.namedtuple("Iso8859_1OrUtf8WithoutECI", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class Iso8859_1OrUtf8WithECI(_coconut_union_TextEncoding, _coconut.collections.namedtuple("Iso8859_1OrUtf8WithECI", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)



if TYPE_CHECKING:  #66 (line in Coconut source)
    TextEncoding: _coconut.typing.TypeAlias = Iso8859_1 | Utf8WithoutECI | Utf8WithECI | Iso8859_1OrUtf8WithoutECI | Iso8859_1OrUtf8WithECI  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_TextEncoding.__union_variants__ = (Iso8859_1, Utf8WithoutECI, Utf8WithECI, Iso8859_1OrUtf8WithoutECI, Iso8859_1OrUtf8WithECI)  #66 (line in Coconut source)
    _coconut_union_TextEncoding.__union__ = _coconut_union_TextEncoding  #66 (line in Coconut source)
    TextEncoding = _coconut_union_TextEncoding  #66 (line in Coconut source)

class QRCodeOptions(_coconut.NamedTuple("QRCodeOptions", [("qroMinVersion", 'int'), ("qroMaxVersion", 'int'), ("qroErrorLevel", 'ErrorLevel'), ("qroBoostErrorLevel", 'bool'), ("qroMask", 'Maybe[Mask]')])):  #80 (line in Coconut source)
    """
    data QRCodeOptions = QRCodeOptions
        { qroMinVersion, qroMaxVersion :: Int  -- the sizes to choose from, 1 to 40
        , qroErrorLevel :: ErrorLevel
        , qroBoostErrorLevel :: Bool  -- to use a higher level if there's room for it
        , qroMask :: Maybe Mask  -- Nothing for the best one
        }
    """  #94 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('qroMinVersion', 'qroMaxVersion', 'qroErrorLevel', 'qroBoostErrorLevel', 'qroMask')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        qroMinVersion: int  #80 (line in Coconut source)
        qroMaxVersion: int  #80 (line in Coconut source)
        qroErrorLevel: ErrorLevel  #80 (line in Coconut source)
        qroBoostErrorLevel: bool  #80 (line in Coconut source)
        qroMask: Maybe[Mask]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (qroMinVersion, qroMaxVersion, qroErrorLevel, qroBoostErrorLevel, qroMask,) = _coconut.data_field_getters(5)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qroMinVersion', 'qroMaxVersion', 'qroErrorLevel', 'qroBoostErrorLevel', 'qroMask'))  #80 (line in Coconut source)

def defaultQRCodeOptions(level: ErrorLevel) -> QRCodeOptions:  #97 (line in Coconut source)
    """
    defaultQRCodeOptions :: ErrorLevel -> QRCodeOptions
    -- as small as possible, with as high an error level as fits into that size
    """  #101 (line in Coconut source)
    return QRCodeOptions(1, 40, level, True, nothing)  #102 (line in Coconut source)


# What can be encoded:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultQRCodeOptions)  #97 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    def toString(text: _coconut.typing.Union[str, CI[str]]) -> str:  #108 (line in Coconut source)
        """
    toString :: ToText a => a -> [Char]
    -- the text of a str or a CI
    """  #108 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(CI, _coconut.typing.cast(CI, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(text, _coconut_case_instance_0):  #114 (line in Coconut source)
            _coconut_case_text_0 = text  #114 (line in Coconut source)
            return _coconut_case_text_0.original  #114 (line in Coconut source)
        return text  #115 (line in Coconut source)


else:  #108 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": '_coconut.typing.Union[str, CI[str]]', "return": 'str'})  #108 (line in Coconut source)
    def toString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    toString :: ToText a => a -> [Char]
    -- the text of a str or a CI
    """  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #114 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, CI):  #114 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_0  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                text = _coconut_match_set_name_text  #114 (line in Coconut source)

                return text.original  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #115 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_1  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                text = _coconut_match_set_name_text  #115 (line in Coconut source)

                return text  #115 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\toString', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




def isCI(text: _coconut.typing.Union[str, CI[str]]) -> bool:  #118 (line in Coconut source)
    """
    isCI :: ToText a => a -> Bool
    -- whether a text's case doesn't matter, so that it can be made of capitals,
    --  which take less room
    """  #123 (line in Coconut source)
    return (isinstance)(text, CI)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCI)  #118 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    def toNumeric(digits: _coconut.typing.Union[str, _coconut.typing.Sequence[int]]) -> _coconut.typing.Sequence[int]:  #127 (line in Coconut source)
        """
    toNumeric :: ToNumeric a => a -> [Int]
    -- the digits of a str, or a list of them
    """  #127 (line in Coconut source)

        if _coconut.isinstance(digits, str):  #133 (line in Coconut source)
            _coconut_case_digits_0 = digits  #133 (line in Coconut source)
            return [ord(c) - ord("0") for c in _coconut_case_digits_0]  #133 (line in Coconut source)
        return digits  #134 (line in Coconut source)


else:  #127 (line in Coconut source)
    @_coconut_match_params('0 digits', {"digits": '_coconut.typing.Union[str, _coconut.typing.Sequence[int]]', "return": '_coconut.typing.Sequence[int]'})  #127 (line in Coconut source)
    def toNumeric(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    toNumeric :: ToNumeric a => a -> [Int]
    -- the digits of a str, or a list of them
    """  #127 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("digits" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #133 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, str):  #133 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_2  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #133 (line in Coconut source)

                return [ord(c) - ord("0") for c in digits]  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("digits" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #134 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_temp_3  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #134 (line in Coconut source)

                return digits  #134 (line in Coconut source)



        if _coconut_match_check_1 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNumeric', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




def toBinary(data_: _coconut.typing.Union[bytes, _coconut.typing.Iterable[int]]) -> bytes:  #137 (line in Coconut source)
    """
    toBinary :: ToBinary a => a -> [Word8]
    """  #140 (line in Coconut source)
    return bytes(data_)  #141 (line in Coconut source)


# Segments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBinary)  #137 (line in Coconut source)


class QRSegment(_coconut.NamedTuple("QRSegment", [("unQRSegment", '_coconut.typing.Callable[[int], Maybe[str]]')])):  #147 (line in Coconut source)
    """
    newtype QRSegment
    -- a part of what's in a code: its bits, by the range of versions that the
    --  code's is in (0 for 1 to 9, 1 for 10 to 26, and 2 for 27 to 40), or
    --  Nothing if it's too long. A Monoid
    """  #153 (line in Coconut source)

    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('unQRSegment',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        unQRSegment: _coconut.typing.Callable[[int], Maybe[str]]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unQRSegment,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)

    def __mappend__(self, other: QRSegment) -> QRSegment:  #155 (line in Coconut source)
        return QRSegment(  #155 (line in Coconut source)
            lambda versions: sequenceA([self.unQRSegment(versions), other.unQRSegment(versions)])  #156 (line in Coconut source)
            .__fmap__("".join))  #157 (line in Coconut source)


    @staticmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __mempty__() -> QRSegment:  #161 (line in Coconut source)
        return _coconut_tail_call_of(constStream)("")  #161 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unQRSegment',))  #161 (line in Coconut source)

class _Mode(_coconut.NamedTuple("_Mode", [("indicator", 'int'), ("lengthBits", '(_coconut.typing.Tuple[int, int, int])')])):  #164 (line in Coconut source)
    """A way to encode data: the four bits that stand for it, and how many its length takes in each range of versions."""  #165 (line in Coconut source)

    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('indicator', 'lengthBits')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        indicator: int  #164 (line in Coconut source)
        lengthBits: (_coconut.typing.Tuple[int, int, int])  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indicator, lengthBits,) = _coconut.data_field_getters(2)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

    @_coconut_tco  #167 (line in Coconut source)
    def prefix(self, length: int, versions: int) -> Maybe[str]:  #167 (line in Coconut source)
        _coconut_where_size_0 = self.lengthBits[versions]  #170 (line in Coconut source)


        if length < 1 << _coconut_where_size_0:  #168 (line in Coconut source)
            return _coconut_tail_call_of(Just)(f"{self.indicator:04b}{length:0{_coconut_where_size_0}b}")  #168 (line in Coconut source)
        return nothing  #168 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indicator', 'lengthBits'))  #170 (line in Coconut source)

_NUMERIC = _Mode(0b0001, (10, 12, 14))  #173 (line in Coconut source)
_ALPHANUMERIC = _Mode(0b0010, (9, 11, 13))  #174 (line in Coconut source)
_BYTES = _Mode(0b0100, (8, 16, 16))  #175 (line in Coconut source)
_KANJI = _Mode(0b1000, (8, 10, 12))  #176 (line in Coconut source)


def constStream(bits: str) -> QRSegment:  #179 (line in Coconut source)
    return QRSegment(lambda _: Just(bits))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constStream)  #179 (line in Coconut source)


def _bits(size: int, n: int) -> str:  #182 (line in Coconut source)
    return f"{n:0{size}b}"  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #182 (line in Coconut source)


def _segment(mode: _Mode, length: int, bits: str) -> QRSegment:  #185 (line in Coconut source)
    return QRSegment(lambda versions: mode.prefix(length, versions).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: bits}, 2, ()))))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segment)  #185 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _whole(mode: _Mode, encoded: Maybe[str], length: int) -> Maybe[QRSegment]:  #189 (line in Coconut source)
    """A segment of all of something, which is nothing at all if it's empty."""  #190 (line in Coconut source)
    return _coconut_tail_call_of(encoded.__fmap__)(lambda bits: _segment(mode, length, bits) if length else constStream(""))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _numeric_bits(digits: _coconut.typing.Sequence[int]) -> Maybe[str]:  #194 (line in Coconut source)
    if all((0 <= d <= 9 for d in digits)):  #199 (line in Coconut source)
        return _coconut_tail_call_of(Just)("".join(  #195 (line in Coconut source)
                [_bits(3 * len(group) + 1, int("".join(_coconut.map(str, group))))  #196 (line in Coconut source)
                for group in groupsof(3, digits)]))  #197 (line in Coconut source)
    return nothing  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeric_bits)  #194 (line in Coconut source)


_ALPHANUMERICS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _alphanumeric_bits(text: str) -> Maybe[str]:  #207 (line in Coconut source)
    if all((c in _ALPHANUMERICS for c in text)):  #209 (line in Coconut source)
        return _coconut_tail_call_of(Just)("".join(map(_alphanumeric_group, groupsof(2, text))))  #208 (line in Coconut source)
    return nothing  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alphanumeric_bits)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _alphanumeric_group(group: _coconut.typing.Iterable[str]) -> str:  #214 (line in Coconut source)
    """One character in 6 bits, or two in 11."""  #215 (line in Coconut source)
    _coconut_where_codes_0 = [_ALPHANUMERICS.index(c) for c in group]  #217 (line in Coconut source)


    return _coconut_tail_call_of(_bits)(5 * len(_coconut_where_codes_0) + 1, reduce(lambda n, code: 45 * n + code, _coconut_where_codes_0))  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alphanumeric_group)  #214 (line in Coconut source)


@memoize(None)  #220 (line in Coconut source)
@_coconut_tco  #221 (line in Coconut source)
@_coconut_lazy_annotated  #221 (line in Coconut source)
def _kanji_code(char: str) -> Maybe[int]:  #221 (line in Coconut source)
    """What stands for a character in 13 bits: its code in Shift JIS, without the gaps."""  #222 (line in Coconut source)
    try:  #223 (line in Coconut source)
        code = char.encode("shift_jis")  #224 (line in Coconut source)
    except UnicodeEncodeError:  #225 (line in Coconut source)
        return nothing  #226 (line in Coconut source)
    if len(code) != 2 or not (b"\x81\x40" <= code <= b"\xeb\xbf"):  #227 (line in Coconut source)
        return nothing  #228 (line in Coconut source)
    high, low = code  #229 (line in Coconut source)
    return _coconut_tail_call_of(Just)(0xC0 * (high - (0x81 if high < 0xA0 else 0xC1)) + low - 0x40)  #230 (line in Coconut source)



@_coconut_tco  #233 (line in Coconut source)
def _kanji_bits(text: str) -> Maybe[str]:  #233 (line in Coconut source)
    return _coconut_tail_call_of(traverse(_kanji_code, list(text)).__fmap__)(lambda codes: "".join(_coconut.map(_coconut_partial(_bits, 13), codes)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kanji_bits)  #233 (line in Coconut source)


def _byte_bits(data_: bytes) -> str:  #237 (line in Coconut source)
    return "".join(_coconut.map(_coconut_partial(_bits, 8), data_))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byte_bits)  #237 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def numeric(digits: _coconut.typing.Union[str, _coconut.typing.Sequence[int]]) -> Maybe[QRSegment]:  #240 (line in Coconut source)
    """
    numeric :: ToNumeric a => a -> Result QRSegment
    -- only digits, which take 3⅓ bits each
    """  #244 (line in Coconut source)
    _coconut_where_values_0 = toNumeric(digits)  #246 (line in Coconut source)


    return _coconut_tail_call_of(_whole)(_NUMERIC, _numeric_bits(_coconut_where_values_0), len(_coconut_where_values_0))  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(numeric)  #240 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def alphanumeric(text: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRSegment]:  #249 (line in Coconut source)
    """
    alphanumeric :: ToText a => a -> Result QRSegment
    -- only digits, capitals, spaces, and any of $%*+-./:, which take 5½ bits
    --  each. With mk(text), small letters are turned into capitals
    """  #254 (line in Coconut source)
    _coconut_where_chars_0 = _capitals(toString(text)) if isCI(text) else toString(text)  #256 (line in Coconut source)


    return _coconut_tail_call_of(_whole)(_ALPHANUMERIC, _alphanumeric_bits(_coconut_where_chars_0), len(_coconut_where_chars_0))  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alphanumeric)  #249 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _capitals(text: str) -> str:  #259 (line in Coconut source)
    """With its ASCII letters as capitals (since others' can be longer)."""  #260 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub)("[a-z]+", ((lambda _coconut_obj: _coconut_obj.group().upper()) if TYPE_CHECKING else _coconut_forward_compose(_coconut.operator.methodcaller("group"), _coconut.operator.methodcaller("upper"))), text)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_capitals)  #259 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def kanji(text: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRSegment]:  #264 (line in Coconut source)
    """
    kanji :: ToText a => a -> Result QRSegment
    -- only characters that have two bytes in Shift JIS (kanji, kana, and also
    --  Greek and Cyrillic), which take 13 bits each
    """  #269 (line in Coconut source)
    _coconut_where_chars_1 = toString(text)  #271 (line in Coconut source)


    return _coconut_tail_call_of(_whole)(_KANJI, _kanji_bits(_coconut_where_chars_1), len(_coconut_where_chars_1))  #270 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kanji)  #264 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def binary(data_: _coconut.typing.Union[bytes, _coconut.typing.Iterable[int]]) -> QRSegment:  #274 (line in Coconut source)
    """
    binary :: ToBinary a => a -> QRSegment
    """  #277 (line in Coconut source)
    _coconut_where_raw_0 = toBinary(data_)  #279 (line in Coconut source)


    if _coconut_where_raw_0:  #278 (line in Coconut source)
        return _coconut_tail_call_of(_segment)(_BYTES, len(_coconut_where_raw_0), _byte_bits(_coconut_where_raw_0))  #278 (line in Coconut source)
    return _coconut_tail_call_of(constStream)("")  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary)  #274 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def eci(n: int) -> Maybe[QRSegment]:  #282 (line in Coconut source)
        """
    eci :: Int -> Result QRSegment
    -- says what the character set of what follows is, by its number (26 is UTF-8)
    """  #282 (line in Coconut source)

        if 0 <= n < 0x80:  #288 (line in Coconut source)
            return Just(constStream("0111" + _bits(8, n)))  #288 (line in Coconut source)
        if 0x80 <= n < 0x4000:  #289 (line in Coconut source)
            return Just(constStream("011110" + _bits(14, n)))  #289 (line in Coconut source)
        if 0x4000 <= n < 1000000:  #290 (line in Coconut source)
            return Just(constStream("0111110" + _bits(21, n)))  #290 (line in Coconut source)
        return nothing  #291 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'Maybe[QRSegment]'})  #282 (line in Coconut source)
    def eci(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """
    eci :: Int -> Result QRSegment
    -- says what the character set of what follows is, by its number (26 is UTF-8)
    """  #282 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_2:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #288 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_2 = True  #288 (line in Coconut source)
            if _coconut_match_check_2:  #288 (line in Coconut source)
                n = _coconut_match_set_name_n  #288 (line in Coconut source)
                if 0 <= n < 0x80:  #288 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(constStream("0111" + _bits(8, n)))  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_2 = False  #288 (line in Coconut source)

        if not _coconut_match_check_2:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #289 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_2 = True  #289 (line in Coconut source)
            if _coconut_match_check_2:  #289 (line in Coconut source)
                n = _coconut_match_set_name_n  #289 (line in Coconut source)
                if 0x80 <= n < 0x4000:  #289 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(constStream("011110" + _bits(14, n)))  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_2 = False  #289 (line in Coconut source)

        if not _coconut_match_check_2:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #290 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_6  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_2 = True  #290 (line in Coconut source)
            if _coconut_match_check_2:  #290 (line in Coconut source)
                n = _coconut_match_set_name_n  #290 (line in Coconut source)
                if 0x4000 <= n < 1000000:  #290 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(constStream("0111110" + _bits(21, n)))  #290 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_2 = False  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 1:  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_2 = True  #291 (line in Coconut source)
            if _coconut_match_check_2:  #291 (line in Coconut source)

                return nothing  #291 (line in Coconut source)



        if _coconut_match_check_2 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eci', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@_coconut_tco  #294 (line in Coconut source)
def _with_utf8_mark(segment: Maybe[QRSegment]) -> Maybe[QRSegment]:  #294 (line in Coconut source)
    if TYPE_CHECKING:  #295 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(mark.__mappend__(rest)) for [mark, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #296 (line in Coconut source)
    else:  #295 (line in Coconut source)
        @_coconut_tco  #295 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #295 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_set_name_mark = _coconut.unmatched  #295 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #295 (line in Coconut source)
                mark = _coconut.unmatched  #296 (line in Coconut source)
                rest = _coconut.unmatched  #296 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #295 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([mark, rest])', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #295 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #295 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([mark, rest])', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
            _coconut_match_set_name_mark = _coconut_match_temp_7[0]  #295 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_7[1]  #295 (line in Coconut source)
            if _coconut_match_kwargs:  #295 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([mark, rest])', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
            mark = _coconut_match_set_name_mark  #295 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #295 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #295 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([mark, rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)
            return _coconut_tail_call_of(mark.__mappend__)(rest)  #296 (line in Coconut source)

    return _coconut_tail_call_of(sequenceA([eci(26), segment]).__fmap__)(  #295 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(mark.__mappend__(rest)) for [mark, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_utf8_mark)  #294 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def _in_encoding(encoding: TextEncoding, latin: _coconut.typing.Callable[[], Maybe[QRSegment]], utf8: _coconut.typing.Callable[[], Maybe[QRSegment]]) -> Maybe[QRSegment]:  #300 (line in Coconut source)
        """What encodes text by its encoding, given functions that do it as ISO 8859-1 and as UTF-8."""  #300 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #300 (line in Coconut source)
            if _coconut.isinstance(encoding, Iso8859_1) or _coconut.isinstance(encoding, Utf8WithoutECI) or _coconut.isinstance(encoding, Utf8WithECI) or _coconut.isinstance(encoding, Iso8859_1OrUtf8WithoutECI) or _coconut.isinstance(encoding, Iso8859_1OrUtf8WithECI):  #300 (line in Coconut source)
                pass  #300 (line in Coconut source)
            else:  #300 (line in Coconut source)
                _coconut.match_must_be_total(encoding)  #300 (line in Coconut source)
        if _coconut.isinstance(encoding, Iso8859_1):  #307 (line in Coconut source)
            return latin()  #307 (line in Coconut source)
        if _coconut.isinstance(encoding, Utf8WithoutECI):  #308 (line in Coconut source)
            return utf8()  #308 (line in Coconut source)
        if _coconut.isinstance(encoding, Utf8WithECI):  #309 (line in Coconut source)
            return _with_utf8_mark(utf8())  #309 (line in Coconut source)
        if _coconut.isinstance(encoding, Iso8859_1OrUtf8WithoutECI):  #310 (line in Coconut source)
            return _first_just(call, [latin, utf8])  #310 (line in Coconut source)
        if _coconut.isinstance(encoding, Iso8859_1OrUtf8WithECI):  #311 (line in Coconut source)
            return _first_just(  #311 (line in Coconut source)
                call, [latin, _coconut_implicit_lambda(lambda _=None: _with_utf8_mark(utf8()))])  #312 (line in Coconut source)


        raise _coconut.NotImplementedError  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    @_coconut_match_params('1 encoding, latin, utf8', {"encoding": 'TextEncoding', "latin": '_coconut.typing.Callable[[], Maybe[QRSegment]]', "utf8": '_coconut.typing.Callable[[], Maybe[QRSegment]]', "return": 'Maybe[QRSegment]'})  #300 (line in Coconut source)
    def _in_encoding(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """What encodes text by its encoding, given functions that do it as ISO 8859-1 and as UTF-8."""  #300 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #300 (line in Coconut source)
        if not _coconut_match_check_3:  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("latin" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_set_name_latin = _coconut_match_args[1]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Iso8859_1):  #307 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Iso8859_1 and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Iso8859_1, 'Iso8859_1', 0)  #307 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_3 = True  #307 (line in Coconut source)
            if _coconut_match_check_3:  #307 (line in Coconut source)
                latin = _coconut_match_set_name_latin  #307 (line in Coconut source)

                return _coconut_tail_call_of(latin)()  #307 (line in Coconut source)

        if not _coconut_match_check_3:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("utf8" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #308 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("utf8")  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Utf8WithoutECI):  #308 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Utf8WithoutECI and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Utf8WithoutECI, 'Utf8WithoutECI', 0)  #308 (line in Coconut source)
                    _coconut_match_set_name_utf8 = _coconut_match_temp_11  #308 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_3 = True  #308 (line in Coconut source)
            if _coconut_match_check_3:  #308 (line in Coconut source)
                utf8 = _coconut_match_set_name_utf8  #308 (line in Coconut source)

                return _coconut_tail_call_of(utf8)()  #308 (line in Coconut source)

        if not _coconut_match_check_3:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("utf8" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #309 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("utf8")  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Utf8WithECI):  #309 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Utf8WithECI and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, Utf8WithECI, 'Utf8WithECI', 0)  #309 (line in Coconut source)
                    _coconut_match_set_name_utf8 = _coconut_match_temp_14  #309 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_3 = True  #309 (line in Coconut source)
            if _coconut_match_check_3:  #309 (line in Coconut source)
                utf8 = _coconut_match_set_name_utf8  #309 (line in Coconut source)

                return _coconut_tail_call_of(_with_utf8_mark)(utf8())  #309 (line in Coconut source)

        if not _coconut_match_check_3:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("latin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("utf8" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #310 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("latin")  #310 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("utf8")  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Iso8859_1OrUtf8WithoutECI):  #310 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Iso8859_1OrUtf8WithoutECI and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, Iso8859_1OrUtf8WithoutECI, 'Iso8859_1OrUtf8WithoutECI', 0)  #310 (line in Coconut source)
                    _coconut_match_set_name_latin = _coconut_match_temp_17  #310 (line in Coconut source)
                    _coconut_match_set_name_utf8 = _coconut_match_temp_18  #310 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_3 = True  #310 (line in Coconut source)
            if _coconut_match_check_3:  #310 (line in Coconut source)
                latin = _coconut_match_set_name_latin  #310 (line in Coconut source)
                utf8 = _coconut_match_set_name_utf8  #310 (line in Coconut source)

                return _coconut_tail_call_of(_first_just)(call, [latin, utf8])  #310 (line in Coconut source)

        if not _coconut_match_check_3:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("latin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("utf8" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("latin")  #311 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("utf8")  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Iso8859_1OrUtf8WithECI):  #311 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Iso8859_1OrUtf8WithECI and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, Iso8859_1OrUtf8WithECI, 'Iso8859_1OrUtf8WithECI', 0)  #311 (line in Coconut source)
                    _coconut_match_set_name_latin = _coconut_match_temp_21  #311 (line in Coconut source)
                    _coconut_match_set_name_utf8 = _coconut_match_temp_22  #311 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_3 = True  #311 (line in Coconut source)
            if _coconut_match_check_3:  #311 (line in Coconut source)
                latin = _coconut_match_set_name_latin  #311 (line in Coconut source)
                utf8 = _coconut_match_set_name_utf8  #311 (line in Coconut source)

                return _coconut_tail_call_of(_first_just)(  #311 (line in Coconut source)
                    call, [latin, _coconut_implicit_lambda(lambda _=None: _with_utf8_mark(utf8()))])  #312 (line in Coconut source)



        if _coconut_match_check_3 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_encoding', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #316 (line in Coconut source)

def _first_just(func: _coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[_coconut_typevar_B_0]], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_B_0]:  #316 (line in Coconut source)
    return next(filter((lambda r: (isinstance)(r, Just)), map(func, xs)), nothing)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_just)  #316 (line in Coconut source)


def _encoded(charset: str, chars: str) -> Maybe[bytes]:  #320 (line in Coconut source)
    try:  #321 (line in Coconut source)
        return Just(chars.encode(charset))  #322 (line in Coconut source)
    except UnicodeEncodeError:  #323 (line in Coconut source)
        return nothing  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def text(encoding: TextEncoding, s: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRSegment]:  #327 (line in Coconut source)
    """
    text :: ToText a => TextEncoding -> a -> Result QRSegment
    -- all of it as bytes
    """  #331 (line in Coconut source)
    _coconut_where_as_bytes_0 = lambda charset: _encoded(charset, toString(s)).__fmap__(binary)  #333 (line in Coconut source)


    return _coconut_tail_call_of(_in_encoding)(encoding, (_coconut_implicit_lambda(lambda _=None: _coconut_where_as_bytes_0("latin-1"))), (_coconut_implicit_lambda(lambda _=None: _coconut_where_as_bytes_0("utf-8"))))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #327 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def automatic(encoding: TextEncoding, s: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRSegment]:  #336 (line in Coconut source)
    """
    automatic :: ToText a => TextEncoding -> a -> Result QRSegment
    -- in whichever one of the ways can encode all of it in the fewest bits
    """  #340 (line in Coconut source)
    _coconut_where_chars_2 = toString(s)  #347 (line in Coconut source)


    # Text in segments of different kinds:


    return _coconut_tail_call_of(_first_just)(call, [_coconut_implicit_lambda(lambda _=None:  #341 (line in Coconut source)
        numeric(_coconut_where_chars_2)), _coconut_implicit_lambda(lambda _=None:  #342 (line in Coconut source)
        alphanumeric(_coconut_where_chars_2)), _coconut_implicit_lambda(lambda _=None:  #343 (line in Coconut source)
        kanji(_coconut_where_chars_2)), _coconut_implicit_lambda(lambda _=None:  #344 (line in Coconut source)
        text(encoding, _coconut_where_chars_2))])  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(automatic)  #336 (line in Coconut source)


class _Part(_coconut.NamedTuple("_Part", [("mode", '_Mode'), ("chars", 'str'), ("size", 'int')])):  #353 (line in Coconut source)
    """Characters to encode in one way, and how many bytes they'd take."""  #354 (line in Coconut source)

    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ('mode', 'chars', 'size')  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        mode: _Mode  #353 (line in Coconut source)
        chars: str  #353 (line in Coconut source)
        size: int  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mode, chars, size,) = _coconut.data_field_getters(3)  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)

    def grown(self, mode: _Mode, *others: _Part) -> _Part:  #356 (line in Coconut source)
        return _Part(  #356 (line in Coconut source)
            mode,  #357 (line in Coconut source)
            self.chars + "".join([_coconut_obj.chars for _coconut_obj in others]),  #358 (line in Coconut source)
            self.size + sum(_coconut_obj.size for _coconut_obj in others))  #359 (line in Coconut source)


    @_coconut_tco  #362 (line in Coconut source)
    def cost(self, mode: _coconut.typing.Optional[_Mode]=None) -> int:  #362 (line in Coconut source)
        return _coconut_tail_call_of(_cost)((self.mode if mode is None else mode), self)  #362 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mode', 'chars', 'size'))  #362 (line in Coconut source)

if TYPE_CHECKING:  #365 (line in Coconut source)
    def _cost(mode: _Mode, part: _Part) -> int:  #365 (line in Coconut source)
        """How many bits a part takes in some mode, without its prefix."""  #365 (line in Coconut source)

        if _coconut.bool():  #368 (line in Coconut source)
            return 10 * (len(part.chars) // 3) + (0, 4, 7)[len(part.chars) % 3]  #368 (line in Coconut source)
        if _coconut.bool():  #369 (line in Coconut source)
            return 11 * (len(part.chars) // 2) + 6 * (len(part.chars) % 2)  #369 (line in Coconut source)
        if _coconut.bool():  #370 (line in Coconut source)
            return 13 * len(part.chars)  #370 (line in Coconut source)
        return 8 * part.size  #371 (line in Coconut source)


else:  #365 (line in Coconut source)
    @_coconut_match_params('1 mode, part', {"mode": '_Mode', "part": '_Part', "return": 'int'})  #365 (line in Coconut source)
    def _cost(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)
        """How many bits a part takes in some mode, without its prefix."""  #365 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #365 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #365 (line in Coconut source)
        if not _coconut_match_check_4:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                if _coconut_match_args[0] == _NUMERIC:  #368 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #368 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_24  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                        _coconut_match_check_4 = True  #368 (line in Coconut source)
            if _coconut_match_check_4:  #368 (line in Coconut source)
                part = _coconut_match_set_name_part  #368 (line in Coconut source)

                return 10 * (len(part.chars) // 3) + (0, 4, 7)[len(part.chars) % 3]  #368 (line in Coconut source)

        if not _coconut_match_check_4:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                if _coconut_match_args[0] == _ALPHANUMERIC:  #369 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #369 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_25  #369 (line in Coconut source)
                    if not _coconut_match_kwargs:  #369 (line in Coconut source)
                        _coconut_match_check_4 = True  #369 (line in Coconut source)
            if _coconut_match_check_4:  #369 (line in Coconut source)
                part = _coconut_match_set_name_part  #369 (line in Coconut source)

                return 11 * (len(part.chars) // 2) + 6 * (len(part.chars) % 2)  #369 (line in Coconut source)

        if not _coconut_match_check_4:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                if _coconut_match_args[0] == _KANJI:  #370 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #370 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_26  #370 (line in Coconut source)
                    if not _coconut_match_kwargs:  #370 (line in Coconut source)
                        _coconut_match_check_4 = True  #370 (line in Coconut source)
            if _coconut_match_check_4:  #370 (line in Coconut source)
                part = _coconut_match_set_name_part  #370 (line in Coconut source)

                return 13 * len(part.chars)  #370 (line in Coconut source)

        if not _coconut_match_check_4:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #371 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_27  #371 (line in Coconut source)
                if not _coconut_match_kwargs:  #371 (line in Coconut source)
                    _coconut_match_check_4 = True  #371 (line in Coconut source)
            if _coconut_match_check_4:  #371 (line in Coconut source)
                part = _coconut_match_set_name_part  #371 (line in Coconut source)

                return 8 * part.size  #371 (line in Coconut source)



        if _coconut_match_check_4 is False:  #365 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cost', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)




def _prefix_cost(mode: _Mode, versions: int) -> int:  #374 (line in Coconut source)
    return 4 + mode.lengthBits[versions]  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_cost)  #374 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def mixed(encoding: TextEncoding, s: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRSegment]:  #377 (line in Coconut source)
    """
    mixed :: ToText a => TextEncoding -> a -> Result QRSegment
    -- each part of it in the way that's best for that part, unless changing to
    --  that would take more bits than it saves
    """  #382 (line in Coconut source)
    _coconut_where_split_as_0 = lambda charset: _mixed_as(charset, isCI(s), toString(s))  #384 (line in Coconut source)


    return _coconut_tail_call_of(_in_encoding)(encoding, (_coconut_implicit_lambda(lambda _=None: _coconut_where_split_as_0("latin-1"))), (_coconut_implicit_lambda(lambda _=None: _coconut_where_split_as_0("utf-8"))))  #383 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixed)  #377 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def _mixed_as(charset: str, any_case: bool, chars: str) -> Maybe[QRSegment]:  #387 (line in Coconut source)
    if chars:  #390 (line in Coconut source)
        return _coconut_tail_call_of(traverse(_coconut_partial(_part_of, charset, any_case), list(chars))  #388 (line in Coconut source)
            .__fmap__)(lambda parts: QRSegment(_coconut_partial(_joined, charset, tuple(_merge_equal(parts)))))  #389 (line in Coconut source)
    return _coconut_tail_call_of(Just)(constStream(""))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mixed_as)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _part_of(charset: str, any_case: bool, char: str) -> Maybe[_Part]:  #395 (line in Coconut source)
    _coconut_where_mode_0 = _mode_of(any_case, char)  #401 (line in Coconut source)


    if _coconut_where_mode_0 is not _BYTES and charset == "latin-1":  #398 (line in Coconut source)
        # (a kanji needn't have any bytes in ISO 8859-1, since it isn't encoded as them)
        return _coconut_tail_call_of(Just)(_Part(_coconut_where_mode_0, char, 1))  #397 (line in Coconut source)
    return _coconut_tail_call_of(_encoded(charset, char).__fmap__)(lambda raw: _Part(_coconut_where_mode_0, char, len(raw)))  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part_of)  #395 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    def _mode_of(any_case: bool, char: str) -> _Mode:  #404 (line in Coconut source)

        if "0" <= char <= "9":  #406 (line in Coconut source)
            return _NUMERIC  #406 (line in Coconut source)
        if char in _ALPHANUMERICS:  #407 (line in Coconut source)
            return _ALPHANUMERIC  #407 (line in Coconut source)
        if _coconut.isinstance(any_case, _coconut.bool) and any_case is True:  #408 (line in Coconut source)
            if "a" <= char <= "z":  #408 (line in Coconut source)
                return _ALPHANUMERIC  #408 (line in Coconut source)
        if (isinstance)(_kanji_code(char), Just):  #409 (line in Coconut source)
            return _KANJI  #409 (line in Coconut source)
        return _BYTES  #410 (line in Coconut source)


else:  #404 (line in Coconut source)
    @_coconut_match_params('1 any_case, char', {"any_case": 'bool', "char": 'str', "return": '_Mode'})  #404 (line in Coconut source)
    def _mode_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #404 (line in Coconut source)
        if not _coconut_match_check_5:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("char" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("char")  #406 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_28  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_5 = True  #406 (line in Coconut source)
            if _coconut_match_check_5:  #406 (line in Coconut source)
                char = _coconut_match_set_name_char  #406 (line in Coconut source)
                if "0" <= char <= "9":  #406 (line in Coconut source)

                    return _NUMERIC  #406 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    _coconut_match_check_5 = False  #406 (line in Coconut source)

        if not _coconut_match_check_5:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("char" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("char")  #407 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_29  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_5 = True  #407 (line in Coconut source)
            if _coconut_match_check_5:  #407 (line in Coconut source)
                char = _coconut_match_set_name_char  #407 (line in Coconut source)
                if char in _ALPHANUMERICS:  #407 (line in Coconut source)

                    return _ALPHANUMERIC  #407 (line in Coconut source)
                else:  #407 (line in Coconut source)
                    _coconut_match_check_5 = False  #407 (line in Coconut source)

        if not _coconut_match_check_5:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("char" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                if _coconut_match_args[0] is True:  #408 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("char")  #408 (line in Coconut source)
                    _coconut_match_set_name_char = _coconut_match_temp_30  #408 (line in Coconut source)
                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                        _coconut_match_check_5 = True  #408 (line in Coconut source)
            if _coconut_match_check_5:  #408 (line in Coconut source)
                char = _coconut_match_set_name_char  #408 (line in Coconut source)
                if "a" <= char <= "z":  #408 (line in Coconut source)

                    return _ALPHANUMERIC  #408 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    _coconut_match_check_5 = False  #408 (line in Coconut source)

        if not _coconut_match_check_5:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("char" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("char")  #409 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_31  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_5 = True  #409 (line in Coconut source)
            if _coconut_match_check_5:  #409 (line in Coconut source)
                char = _coconut_match_set_name_char  #409 (line in Coconut source)
                if (isinstance)(_kanji_code(char), Just):  #409 (line in Coconut source)

                    return _KANJI  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut_match_check_5 = False  #409 (line in Coconut source)

        if not _coconut_match_check_5:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 2:  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_5 = True  #410 (line in Coconut source)
            if _coconut_match_check_5:  #410 (line in Coconut source)

                return _BYTES  #410 (line in Coconut source)



        if _coconut_match_check_5 is False:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mode_of', _coconut_match_args, _coconut_match_kwargs)  #404 (line in Coconut source)




def _merge_equal(parts: _coconut.typing.Iterable[_Part]) -> _coconut.typing.Iterable[_Part]:  #413 (line in Coconut source)
    return ((starmap)(lambda mode, same: _concat_parts(mode, tuple(same)),  #416 (line in Coconut source)
        (_groupby)(parts, key=((lambda _coconut_obj: _coconut_obj.mode) if TYPE_CHECKING else _coconut.operator.attrgetter("mode")))))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_equal)  #413 (line in Coconut source)


def _concat_parts(mode: _Mode, parts: _coconut.typing.Sequence[_Part]) -> _Part:  #420 (line in Coconut source)
    return _Part(  #420 (line in Coconut source)
        mode, "".join([_coconut_obj.chars for _coconut_obj in parts]), sum(_coconut_obj.size for _coconut_obj in parts))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concat_parts)  #420 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _joined(charset: str, parts: _coconut.typing.Sequence[_Part], versions: int) -> Maybe[str]:  #425 (line in Coconut source)
    """The bits of some parts, after joining those that are shorter as one."""  #426 (line in Coconut source)
    return _coconut_tail_call_of((fmap))("".join,  #427 (line in Coconut source)
        (traverse)(_coconut_partial(_part_bits, charset, versions),  #433 (line in Coconut source)
        (_merge_two)(charset, versions, (),  #432 (line in Coconut source)
        (_merge_middle)(3, charset, versions, (),  #431 (line in Coconut source)
        (_merge_middle)(2, charset, versions, (),  #430 (line in Coconut source)
        (_merge_middle)(1, charset, versions, (), parts))))))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #425 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _part_bits(charset: str, versions: int, part: _Part) -> Maybe[str]:  #438 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA([  #439 (line in Coconut source)
        part.mode.prefix(  #440 (line in Coconut source)
            part.size if part.mode is _BYTES else len(part.chars), versions),  #441 (line in Coconut source)
        _mode_bits(part.mode, charset, part.chars)  #443 (line in Coconut source)
        ]).__fmap__)("".join)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part_bits)  #438 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def _mode_bits(mode: _Mode, charset: str, chars: str) -> Maybe[str]:  #447 (line in Coconut source)

        if _coconut.bool():  #449 (line in Coconut source)
            return _numeric_bits(toNumeric(chars))  #449 (line in Coconut source)
        if _coconut.bool():  #450 (line in Coconut source)
            return _alphanumeric_bits(_capitals(chars))  #450 (line in Coconut source)
        if _coconut.bool():  #451 (line in Coconut source)
            return _kanji_bits(chars)  #451 (line in Coconut source)
        return _encoded(charset, chars).__fmap__(_byte_bits)  #452 (line in Coconut source)


else:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    @_coconut_match_params('1 mode, charset, chars', {"mode": '_Mode', "charset": 'str', "chars": 'str', "return": 'Maybe[str]'})  #447 (line in Coconut source)
    def _mode_bits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #447 (line in Coconut source)
        if not _coconut_match_check_6:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("chars" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                if _coconut_match_args[0] == _NUMERIC:  #449 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chars")  #449 (line in Coconut source)
                    _coconut_match_set_name_chars = _coconut_match_temp_32  #449 (line in Coconut source)
                    if not _coconut_match_kwargs:  #449 (line in Coconut source)
                        _coconut_match_check_6 = True  #449 (line in Coconut source)
            if _coconut_match_check_6:  #449 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #449 (line in Coconut source)

                return _coconut_tail_call_of(_numeric_bits)(toNumeric(chars))  #449 (line in Coconut source)

        if not _coconut_match_check_6:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("chars" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                if _coconut_match_args[0] == _ALPHANUMERIC:  #450 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chars")  #450 (line in Coconut source)
                    _coconut_match_set_name_chars = _coconut_match_temp_33  #450 (line in Coconut source)
                    if not _coconut_match_kwargs:  #450 (line in Coconut source)
                        _coconut_match_check_6 = True  #450 (line in Coconut source)
            if _coconut_match_check_6:  #450 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #450 (line in Coconut source)

                return _coconut_tail_call_of(_alphanumeric_bits)(_capitals(chars))  #450 (line in Coconut source)

        if not _coconut_match_check_6:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("chars" in _coconut_match_kwargs)):  #451 (line in Coconut source)
                if _coconut_match_args[0] == _KANJI:  #451 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chars")  #451 (line in Coconut source)
                    _coconut_match_set_name_chars = _coconut_match_temp_34  #451 (line in Coconut source)
                    if not _coconut_match_kwargs:  #451 (line in Coconut source)
                        _coconut_match_check_6 = True  #451 (line in Coconut source)
            if _coconut_match_check_6:  #451 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #451 (line in Coconut source)

                return _coconut_tail_call_of(_kanji_bits)(chars)  #451 (line in Coconut source)

        if not _coconut_match_check_6:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("charset" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("chars" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("charset")  #452 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chars")  #452 (line in Coconut source)
                _coconut_match_set_name_charset = _coconut_match_temp_35  #452 (line in Coconut source)
                _coconut_match_set_name_chars = _coconut_match_temp_36  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_6 = True  #452 (line in Coconut source)
            if _coconut_match_check_6:  #452 (line in Coconut source)
                charset = _coconut_match_set_name_charset  #452 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #452 (line in Coconut source)

                return _coconut_tail_call_of(_encoded(charset, chars).__fmap__)(_byte_bits)  #452 (line in Coconut source)



        if _coconut_match_check_6 is False:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mode_bits', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)




if TYPE_CHECKING:  #455 (line in Coconut source)
    def _can_hold(charset: str, a: _Mode, b: _Mode) -> bool:  #455 (line in Coconut source)
        """Whether everything that the second mode has can be in the first, which isn't the same."""  #455 (line in Coconut source)

        if _coconut.bool():  #458 (line in Coconut source)
            return a == _BYTES and charset == "utf-8"  #458 (line in Coconut source)
        if _coconut.bool():  #459 (line in Coconut source)
            return False  #459 (line in Coconut source)
        return a.indicator > b.indicator  #460 (line in Coconut source)


else:  #455 (line in Coconut source)
    @_coconut_match_params('0 charset, a, b', {"charset": 'str', "a": '_Mode', "b": '_Mode', "return": 'bool'})  #455 (line in Coconut source)
    def _can_hold(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #455 (line in Coconut source)
        """Whether everything that the second mode has can be in the first, which isn't the same."""  #455 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #455 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #455 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #455 (line in Coconut source)
        if not _coconut_match_check_7:  #458 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("charset" not in _coconut_match_kwargs) and ("a" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                if _coconut_match_args[2] == _KANJI:  #458 (line in Coconut source)
                    _coconut_match_set_name_charset = _coconut_match_args[0]  #458 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[1]  #458 (line in Coconut source)
                    if not _coconut_match_kwargs:  #458 (line in Coconut source)
                        _coconut_match_check_7 = True  #458 (line in Coconut source)
            if _coconut_match_check_7:  #458 (line in Coconut source)
                charset = _coconut_match_set_name_charset  #458 (line in Coconut source)
                a = _coconut_match_set_name_a  #458 (line in Coconut source)

                return a == _BYTES and charset == "utf-8"  #458 (line in Coconut source)

        if not _coconut_match_check_7:  #459 (line in Coconut source)
            if _coconut_match_args_len == 3:  #459 (line in Coconut source)
                if _coconut_match_args[1] == _KANJI:  #459 (line in Coconut source)
                    if not _coconut_match_kwargs:  #459 (line in Coconut source)
                        _coconut_match_check_7 = True  #459 (line in Coconut source)
            if _coconut_match_check_7:  #459 (line in Coconut source)

                return False  #459 (line in Coconut source)

        if not _coconut_match_check_7:  #460 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #460 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #460 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_37  #460 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_38  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_7 = True  #460 (line in Coconut source)
            if _coconut_match_check_7:  #460 (line in Coconut source)
                a = _coconut_match_set_name_a  #460 (line in Coconut source)
                b = _coconut_match_set_name_b  #460 (line in Coconut source)

                return a.indicator > b.indicator  #460 (line in Coconut source)



        if _coconut_match_check_7 is False:  #455 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _can_hold', _coconut_match_args, _coconut_match_kwargs)  #455 (line in Coconut source)




def _in_both(charset: str, a: _Mode, b: _Mode) -> _coconut.typing.Optional[_Mode]:  #463 (line in Coconut source)
    """The smallest mode that can hold what both of two can, if there is one."""  #464 (line in Coconut source)
    return (  #465 (line in Coconut source)
        a if a == b or _can_hold(charset, a, b)  #466 (line in Coconut source)
        else b if _can_hold(charset, b, a)  #467 (line in Coconut source)
        else _BYTES if charset == "utf-8"  #468 (line in Coconut source)
        else None)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_both)  #463 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _merge_middle(  #473 (line in Coconut source)
    effort: int,  #474 (line in Coconut source)
    charset: str,  #475 (line in Coconut source)
    versions: int,  #476 (line in Coconut source)
    done: _coconut.typing.Sequence[_Part],  #477 (line in Coconut source)
    parts: _coconut.typing.Sequence[_Part]) -> _coconut.typing.Sequence[_Part]:  #478 (line in Coconut source)
    """
    Joins what's in the middle of each three parts with one or both of its
    neighbors, if it's shorter that way. More effort looks at more of the cases.
    """  #483 (line in Coconut source)
    while True:  #473 (line in Coconut source)
        if len(parts) < 3:  #484 (line in Coconut source)
            return (*done, *parts)  #485 (line in Coconut source)
        a, b, c = parts[:3]  #486 (line in Coconut source)
        _coconut_case_match_to_0 = _middle(effort, charset, versions, a, b, c)  #487 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #488 (line in Coconut source)
        if TYPE_CHECKING:  #488 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #488 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #488 (line in Coconut source)
            _coconut_case_match_check_0 = True  #488 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #488 (line in Coconut source)
            try:  #489 (line in Coconut source)
                _coconut_tre_check_0 = _merge_middle is _coconut_recursive_func_0  #489 (line in Coconut source)
            except _coconut.NameError:  #489 (line in Coconut source)
                _coconut_tre_check_0 = False  #489 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #489 (line in Coconut source)
                (effort, charset, versions, done, parts,) = (effort, charset, versions, (*done, a), parts[1:],)  #489 (line in Coconut source)
                continue  #489 (line in Coconut source)
            else:  #489 (line in Coconut source)
                return _coconut_tail_call_of(_merge_middle)(effort, charset, versions, (*done, a), parts[1:])  #489 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #490 (line in Coconut source)
            if TYPE_CHECKING:  #490 (line in Coconut source)
                joined = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #490 (line in Coconut source)
                assert _coconut_case_match_to_0 is not None  #490 (line in Coconut source)
            joined = _coconut_case_match_to_0  #490 (line in Coconut source)
            try:  #491 (line in Coconut source)
                _coconut_tre_check_0 = _merge_middle is _coconut_recursive_func_0  #491 (line in Coconut source)
            except _coconut.NameError:  #491 (line in Coconut source)
                _coconut_tre_check_0 = False  #491 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #491 (line in Coconut source)
                (effort, charset, versions, done, parts,) = (effort, charset, versions, done, (*joined, *parts[3:]),)  #491 (line in Coconut source)
                continue  #491 (line in Coconut source)
            else:  #491 (line in Coconut source)
                return _coconut_tail_call_of(_merge_middle)(effort, charset, versions, done, (*joined, *parts[3:]))  #491 (line in Coconut source)

        return None  #473 (line in Coconut source)

_coconut_recursive_func_0 = _merge_middle  #473 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_middle)  #473 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def _middle(  #494 (line in Coconut source)
    effort: int,  #495 (line in Coconut source)
    charset: str,  #496 (line in Coconut source)
    versions: int,  #497 (line in Coconut source)
    a: _Part,  #498 (line in Coconut source)
    b: _Part,  #499 (line in Coconut source)
    c: _Part) -> _coconut.typing.Optional[_coconut.typing.Sequence[_Part]]:  #500 (line in Coconut source)
    """What to have instead of three parts, or None to leave them."""  #502 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    def _coconut_where_prefix_0(mode: _Mode) -> int:  #509 (line in Coconut source)
        return _coconut_tail_call_of(_prefix_cost)(mode, versions)  #529 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_prefix_0, None, lambda: {"_Mode": lambda: _Mode, "int": lambda: int})  #529 (line in Coconut source)


    def _coconut_where_whole_0(part: _Part) -> int:  #530 (line in Coconut source)
        return _coconut_where_prefix_0(part.mode) + part.cost()  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_whole_0, None, lambda: {"_Part": lambda: _Part, "int": lambda: int})  #530 (line in Coconut source)


    _coconut_where_held_by_a_0 = _can_hold(charset, a.mode, b.mode)  #531 (line in Coconut source)
    _coconut_where_held_by_c_0 = _can_hold(charset, c.mode, b.mode)  #532 (line in Coconut source)
    _coconut_where_around_0 = _in_both(charset, a.mode, c.mode)  #533 (line in Coconut source)
    _coconut_where_everything_0 = a.grown(  #534 (line in Coconut source)
        (a.mode if (__coconut_none_coalesce_0__ := _in_both(charset, b.mode, (a.mode if _coconut_where_around_0 is None else _coconut_where_around_0))) is None else __coconut_none_coalesce_0__), b, c)  #535 (line in Coconut source)


    if a.mode == c.mode and _coconut_where_held_by_a_0:  #509 (line in Coconut source)
        return (  #506 (line in Coconut source)
                None  #505 (line in Coconut source)
                if _coconut_where_whole_0(b) + _coconut_where_prefix_0(a.mode) < b.cost(a.mode)  #506 (line in Coconut source)
                else (a.grown(a.mode, b, c),))  #507 (line in Coconut source)
    if effort >= 2 and _coconut_where_held_by_a_0 and _coconut_where_held_by_c_0 and _coconut_where_around_0 is not None:  #512 (line in Coconut source)
        return _coconut_tail_call_of(_shortest)(_coconut_where_whole_0(a) + _coconut_where_whole_0(b) + _coconut_where_whole_0(c), [(_coconut_where_whole_0(_coconut_where_everything_0), (_coconut_where_everything_0,)), (_coconut_where_whole_0(a.grown(a.mode, b)) + _coconut_where_whole_0(c), (a.grown(a.mode, b), c)), (_coconut_where_whole_0(a) + _coconut_where_whole_0(b.grown(c.  #512 (line in Coconut source)
                mode, c)), (a, b.grown(c.mode, c)))])  #513 (line in Coconut source)
    if effort >= 2 and _coconut_where_around_0 is not None and _in_both(charset, b.mode, _coconut_where_around_0) is not None:  #521 (line in Coconut source)
        return _coconut_tail_call_of(_shortest)(_coconut_where_whole_0(a) + _coconut_where_whole_0(b) + _coconut_where_whole_0(c), [(_coconut_where_whole_0(_coconut_where_everything_0), (_coconut_where_everything_0,)),])  #521 (line in Coconut source)
    if effort >= 3 and _coconut_where_held_by_a_0 and _coconut_where_held_by_c_0:  #526 (line in Coconut source)
        return _coconut_tail_call_of(_shortest)(_coconut_where_whole_0(b), [  #522 (line in Coconut source)
                (b.cost(a.mode), (a.grown(a.mode, b), c)),  #523 (line in Coconut source)
                (b.cost(c.mode), (a, b.grown(c.mode, c)))])  #524 (line in Coconut source)
    return None  #503 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_middle)  #494 (line in Coconut source)


def _shortest(as_is: int, choices: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, _coconut.typing.Sequence[_Part]])]) -> _coconut.typing.Optional[_coconut.typing.Sequence[_Part]]:  #539 (line in Coconut source)
    """The parts of the choice that costs the least, if it's less than leaving them."""  #540 (line in Coconut source)
    _coconut_where_cost_0, _coconut_where_parts_0 = min(choices, key=_coconut.operator.itemgetter((0)))  #542 (line in Coconut source)


    return _coconut_where_parts_0 if _coconut_where_cost_0 < as_is else None  #541 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest)  #539 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _merge_two(charset: str, versions: int, done: _coconut.typing.Sequence[_Part], parts: _coconut.typing.Sequence[_Part]) -> _coconut.typing.Sequence[_Part]:  #545 (line in Coconut source)
    """Joins each two parts that are shorter as one."""  #546 (line in Coconut source)
    if len(parts) < 2:  #547 (line in Coconut source)
        return (*done, *parts)  #548 (line in Coconut source)
    a, b = parts[:2]  #549 (line in Coconut source)
    mode = _in_both(charset, a.mode, b.mode)  #550 (line in Coconut source)
    joined = a.grown((a.mode if mode is None else mode), b)  #551 (line in Coconut source)
    cost = lambda part: _prefix_cost(part.mode, versions) + part.cost()  #552 (line in Coconut source)
    if mode is None or cost(a) + cost(b) < cost(joined):  #553 (line in Coconut source)
        return _coconut_tail_call_of(_merge_two)(charset, versions, (*done, a), parts[1:])  #554 (line in Coconut source)
    return _coconut_tail_call_of(_merge_two)(charset, versions, done, (joined, *parts[2:]))  #555 (line in Coconut source)


# From segments to a version and an error level:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_two)  #545 (line in Coconut source)


class QRIntermediate(_coconut.NamedTuple("QRIntermediate", [("qrIntermediateVersion", 'int'), ("qrIntermediateErrorLevel", 'ErrorLevel'), ("qrIntermediateDataSize", 'int'), ("qrIntermediateData", 'str'), ("qrIntermediateMask", 'Maybe[Mask]')])):  #561 (line in Coconut source)
    """
    data QRIntermediate
    -- what will be in a code, and how big that is: its version, error level, and
    --  the size of its data in bits
    """  #572 (line in Coconut source)


    #: the versions in each range
    __slots__ = ()  #561 (line in Coconut source)
    _coconut_is_data = True  #561 (line in Coconut source)
    __match_args__ = ('qrIntermediateVersion', 'qrIntermediateErrorLevel', 'qrIntermediateDataSize', 'qrIntermediateData', 'qrIntermediateMask')  #561 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #561 (line in Coconut source)
    def __eq__(self, other):  #561 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #561 (line in Coconut source)
    def __hash__(self):  #561 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        qrIntermediateVersion: int  #561 (line in Coconut source)
        qrIntermediateErrorLevel: ErrorLevel  #561 (line in Coconut source)
        qrIntermediateDataSize: int  #561 (line in Coconut source)
        qrIntermediateData: str  #561 (line in Coconut source)
        qrIntermediateMask: Maybe[Mask]  #561 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #561 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #561 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #561 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #561 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #561 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (qrIntermediateVersion, qrIntermediateErrorLevel, qrIntermediateDataSize, qrIntermediateData, qrIntermediateMask,) = _coconut.data_field_getters(5)  #561 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #561 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qrIntermediateVersion', 'qrIntermediateErrorLevel', 'qrIntermediateDataSize', 'qrIntermediateData', 'qrIntermediateMask'))  #561 (line in Coconut source)

_RANGES = (range(1, 10), range(10, 27), range(27, 41))  #576 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def toIntermediate(options: QRCodeOptions, segment: QRSegment) -> Maybe[QRIntermediate]:  #579 (line in Coconut source)
    """
    toIntermediate :: QRCodeOptions -> QRSegment -> Result QRIntermediate
    -- the smallest version that a segment fits into
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(_first_just)(_coconut_partial(_fitted, options, segment), range(3))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIntermediate)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _fitted(  #587 (line in Coconut source)
    options: QRCodeOptions,  #588 (line in Coconut source)
    segment: QRSegment,  #589 (line in Coconut source)
    versions: int  #590 (line in Coconut source)
    ) -> Maybe[QRIntermediate]:  #591 (line in Coconut source)
    allowed = [  #592 (line in Coconut source)
        v  #593 (line in Coconut source)
        for v in _RANGES[versions]  #594 (line in Coconut source)
        if options.qroMinVersion <= v <= options.qroMaxVersion]  #595 (line in Coconut source)
    if not allowed:  #597 (line in Coconut source)
        return nothing  #598 (line in Coconut source)
    bits = "".join(maybeToList(segment.unQRSegment(versions)))  #599 (line in Coconut source)
    fitting = (  #600 (line in Coconut source)
        QRIntermediate(version, level, len(bits), bits, options.qroMask)  #601 (line in Coconut source)
        for version in allowed  #602 (line in Coconut source)
        for level in _levels(options)  #603 (line in Coconut source)
        if len(bits) <= 8 * _data_size(version, level))  #604 (line in Coconut source)
    if bits:  #606 (line in Coconut source)
        return _coconut_tail_call_of(listToMaybe)(fitting)  #606 (line in Coconut source)
    return nothing  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fitted)  #587 (line in Coconut source)


def _levels(options: QRCodeOptions) -> _coconut.typing.Sequence[ErrorLevel]:  #609 (line in Coconut source)
    """The error levels to try, from the highest."""  #610 (line in Coconut source)
    _coconut_where_lowest_0 = fromEnum(options.qroErrorLevel)  #616 (line in Coconut source)


    return (  #611 (line in Coconut source)
        [level for level in reversed(_LEVELS) if fromEnum(level) >= _coconut_where_lowest_0]  #612 (line in Coconut source)
        if options.qroBoostErrorLevel  #613 (line in Coconut source)
        else [options.qroErrorLevel,])  #614 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levels)  #609 (line in Coconut source)


def qrSize(version: int) -> int:  #619 (line in Coconut source)
    """How many modules (squares) a side of a version has."""  #620 (line in Coconut source)
    return 17 + 4 * version  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qrSize)  #619 (line in Coconut source)


def _alignments(version: int) -> int:  #624 (line in Coconut source)
    """How many alignment patterns a side has, if there are any."""  #625 (line in Coconut source)
    return version // 7 + 2  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignments)  #624 (line in Coconut source)


def _raw_modules(version: int) -> int:  #629 (line in Coconut source)
    """How many modules there are for data and error correction."""  #630 (line in Coconut source)
    _coconut_where_size_1 = qrSize(version)  #639 (line in Coconut source)
    _coconut_where_n_0 = _alignments(version)  #640 (line in Coconut source)


    return (  #631 (line in Coconut source)
        _coconut_where_size_1 * _coconut_where_size_1 - 3 * 64  # the finders, with the space around them  #633 (line in Coconut source)
        - 31  # the format, and a module that's always black  #634 (line in Coconut source)
        - 2 * (_coconut_where_size_1 - 16)  # the timing patterns  #635 (line in Coconut source)
        - (25 * (_coconut_where_n_0 - 1)**2 + 40 * (_coconut_where_n_0 - 2) if version >= 2 else 0)  # the alignment patterns  #636 (line in Coconut source)
        - (36 if version >= 7 else 0))  # the version  #637 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_modules)  #629 (line in Coconut source)


def _data_size(version: int, level: ErrorLevel) -> int:  #643 (line in Coconut source)
    """How many bytes of data there's room for."""  #644 (line in Coconut source)
    return _raw_modules(version) // 8 - _correction_size(version, level) * _block_count(  #645 (line in Coconut source)
        version, level)  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_size)  #643 (line in Coconut source)


def _correction_size(version: int, level: ErrorLevel) -> int:  #650 (line in Coconut source)
    """How many bytes each block has for correcting errors."""  #651 (line in Coconut source)
    return _CORRECTION_SIZES[fromEnum(level)][version - 1]  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_correction_size)  #650 (line in Coconut source)


def _block_count(version: int, level: ErrorLevel) -> int:  #655 (line in Coconut source)
    return _BLOCK_COUNTS[fromEnum(level)][version - 1]  #656 (line in Coconut source)


# fmt: off
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_count)  #655 (line in Coconut source)


_CORRECTION_SIZES = (  #660 (line in Coconut source)
    (7, 10, 15, 20, 26, 18, 20, 24, 30, 18, 20, 24, 26, 30, 22, 24, 28, 30, 28, 28, 28, 28, 30, 30, 26, 28, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30),  #661 (line in Coconut source)
    (10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26, 26, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28),  #662 (line in Coconut source)
    (13, 22, 18, 26, 18, 24, 18, 22, 20, 24, 28, 26, 24, 20, 30, 24, 28, 28, 26, 30, 28, 30, 30, 30, 30, 28, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30),  #663 (line in Coconut source)
    (17, 28, 22, 16, 22, 28, 26, 26, 24, 28, 24, 28, 22, 24, 24, 30, 28, 28, 26, 28, 30, 24, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30))  #664 (line in Coconut source)

_BLOCK_COUNTS = (  #667 (line in Coconut source)
    (1, 1, 1, 1, 1, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6, 7, 8, 8, 9, 9, 10, 12, 12, 12, 13, 14, 15, 16, 17, 18, 19, 19, 20, 21, 22, 24, 25),  #668 (line in Coconut source)
    (1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16, 17, 17, 18, 20, 21, 23, 25, 26, 28, 29, 31, 33, 35, 37, 38, 40, 43, 45, 47, 49),  #669 (line in Coconut source)
    (1, 1, 2, 2, 4, 4, 6, 6, 8, 8, 8, 10, 12, 16, 12, 17, 16, 18, 21, 20, 23, 23, 25, 27, 29, 34, 34, 35, 38, 40, 43, 45, 48, 51, 53, 56, 59, 62, 65, 68),  #670 (line in Coconut source)
    (1, 1, 2, 4, 4, 4, 5, 6, 8, 8, 11, 11, 16, 16, 18, 16, 19, 21, 25, 25, 25, 34, 30, 32, 35, 37, 40, 42, 45, 48, 51, 54, 57, 60, 63, 66, 70, 74, 77, 81))  #671 (line in Coconut source)
# fmt: on


# Error correction (Reed-Solomon codes, over the field of 256 elements):

#: the powers of 2 in the field, twice, and the logarithms that go with them
_POWERS: bytes = bytes((  #679 (line in Coconut source)
    (tuple)(_coconut_iter_getitem(iterate(lambda x: (x << 1) ^ (0x11D * (x >> 7)), 1), _coconut.slice(None, 255)))  #680 (line in Coconut source)
    ) * 2)  #681 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #679 (line in Coconut source)
_LOGS: dict[int, int] = {x: i for i, x in enumerate(_POWERS[:255])}  #682 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #682 (line in Coconut source)


def _times(x: int, y: int) -> int:  #685 (line in Coconut source)
    return _POWERS[_LOGS[x] + _LOGS[y]] if x and y else 0  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #685 (line in Coconut source)


def _generator(degree: int) -> _coconut.typing.Sequence[int]:  #688 (line in Coconut source)
    """The coefficients of (x + 1)(x + 2)(x + 4)... after the first, which is 1."""  #689 (line in Coconut source)
    return reduce(  #690 (line in Coconut source)
        lambda coefficients, root: [  #691 (line in Coconut source)
            _times(c, root) ^ after  #692 (line in Coconut source)
            for c, after in zip(coefficients, [*coefficients[1:], 0])],  #693 (line in Coconut source)
        _POWERS[:degree],  #695 (line in Coconut source)
        [0,] * (degree - 1) + [1,])  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generator)  #688 (line in Coconut source)


@memoize(None)  #700 (line in Coconut source)
@_coconut_lazy_annotated  #701 (line in Coconut source)
def _multiples(degree: int) -> _coconut.typing.Sequence[int]:  #701 (line in Coconut source)
    """Every multiple of a generator, with its coefficients as the bytes of an int."""  #702 (line in Coconut source)
    _coconut_where_coefficients_0 = _generator(degree)  #707 (line in Coconut source)


    return [  #703 (line in Coconut source)
        int.from_bytes(bytes((_times(c, factor) for c in _coconut_where_coefficients_0)), "big")  #704 (line in Coconut source)
        for factor in range(256)]  #705 (line in Coconut source)


@_coconut_tco  #710 (line in Coconut source)
def _correction(degree: int, block: bytes) -> bytes:  #710 (line in Coconut source)
    """What's left of a block, as a polynomial, after dividing it by the generator."""  #711 (line in Coconut source)
    _coconut_where_top_0 = 8 * (degree - 1)  #713 (line in Coconut source)
    _coconut_where_multiples_0 = _multiples(degree)  #714 (line in Coconut source)

    def _coconut_where_step_0(left: int, byte: int) -> int:  #716 (line in Coconut source)
        return (((left & ((1 << _coconut_where_top_0) - 1)) << 8) ^ _coconut_where_multiples_0[byte ^ (left >> _coconut_where_top_0)])  #717 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"int": lambda: int})  #716 (line in Coconut source)


    return _coconut_tail_call_of(reduce(_coconut_where_step_0, block, 0).to_bytes)(degree, "big")  #712 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_correction)  #710 (line in Coconut source)


def _code_words(qr: QRIntermediate) -> bytes:  #721 (line in Coconut source)
    """All of a code's bytes: its data, padded, and its corrections, with those of its blocks interleaved."""  #722 (line in Coconut source)
    _coconut_where_version_0 = qr.qrIntermediateVersion  #726 (line in Coconut source)
    _coconut_where_level_0 = qr.qrIntermediateErrorLevel  #727 (line in Coconut source)
    _coconut_where_degree_0 = _correction_size(_coconut_where_version_0, _coconut_where_level_0)  #728 (line in Coconut source)
    _coconut_where_count__0 = _block_count(_coconut_where_version_0, _coconut_where_level_0)  #729 (line in Coconut source)
    _coconut_where_total_0 = _raw_modules(_coconut_where_version_0) // 8  #730 (line in Coconut source)
    _coconut_where_short_0, _coconut_where_longer_0 = divmod(_coconut_where_total_0, _coconut_where_count__0)  #731 (line in Coconut source)
    _coconut_where_starts_0 = [  #732 (line in Coconut source)
        i * (_coconut_where_short_0 - _coconut_where_degree_0) + max(0, i - (_coconut_where_count__0 - _coconut_where_longer_0))  #733 (line in Coconut source)
        for i in range(_coconut_where_count__0 + 1)]  #734 (line in Coconut source)
    _coconut_where_padded_0 = _padded(qr.qrIntermediateData, _data_size(_coconut_where_version_0, _coconut_where_level_0))  #736 (line in Coconut source)
    _coconut_where_blocks_0 = [_coconut_where_padded_0[start:end] for start, end in windowsof(2, _coconut_where_starts_0)]  #737 (line in Coconut source)


    return bytes(  #723 (line in Coconut source)
        flatten([*transpose(_coconut_where_blocks_0), *transpose(map(_coconut_partial(_correction, _coconut_where_degree_0), _coconut_where_blocks_0))]))  #724 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_code_words)  #721 (line in Coconut source)


def _padded(bits: str, size: int) -> bytes:  #740 (line in Coconut source)
    """Bits as bytes, with a mark at the end, and then two bytes that take turns up to the size."""  #741 (line in Coconut source)
    _coconut_where_ended_0 = bits + "0" * min(4, 8 * size - len(bits))  #743 (line in Coconut source)
    _coconut_where_whole_1 = _coconut_where_ended_0 + "0" * (-len(_coconut_where_ended_0) % 8)  #744 (line in Coconut source)
    _coconut_where_data__0 = int(_coconut_where_whole_1, 2).to_bytes(len(_coconut_where_whole_1) // 8, "big")  #745 (line in Coconut source)


    # Drawing:

    return _coconut_where_data__0 + (b"\xec\x11" * size)[:size - len(_coconut_where_data__0)]  #742 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #740 (line in Coconut source)


if TYPE_CHECKING:  #750 (line in Coconut source)
    _Place = _coconut.TypeAliasType("_Place", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #750 (line in Coconut source)
else:  #750 (line in Coconut source)
    _Place = _coconut_type_alias('_Place', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #750 (line in Coconut source)



def _square(x: int, y: int, reach: int, rings: _coconut.typing.Sequence[int]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_Place, bool])]:  #753 (line in Coconut source)
    """A square around a place, black except for some rings, by how far they are from it."""  #754 (line in Coconut source)
    return (  #755 (line in Coconut source)
        ((x + i, y + j), max(abs(i), abs(j)) not in rings)  #756 (line in Coconut source)
        for i, j in cartesian_product(range(-reach, reach + 1), repeat=2))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_square)  #753 (line in Coconut source)


def _alignment_places(version: int) -> _coconut.typing.Sequence[int]:  #761 (line in Coconut source)
    _coconut_where_n_1 = _alignments(version)  #764 (line in Coconut source)
    _coconut_where_step_1 = 26 if version == 32 else (4 * version + 2 * _coconut_where_n_1 + 1) // (2 * _coconut_where_n_1 - 2) * 2  #765 (line in Coconut source)


    return ([6, *(4 * version + 10 - i * _coconut_where_step_1 for i in range(_coconut_where_n_1 - 1))] if version > 1 else [])  #762 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment_places)  #761 (line in Coconut source)


def _version_places(version: int) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_Place, bool])]:  #768 (line in Coconut source)
    if version < 7:  #769 (line in Coconut source)
        return ()  #770 (line in Coconut source)
    bits = version << 12 | _remainder(12, 0x1F25, version)  #771 (line in Coconut source)
    return (  #772 (line in Coconut source)
        (place, bool(bits >> i & 1))  #773 (line in Coconut source)
        for i in range(18)  #774 (line in Coconut source)
        for far, near in [(qrSize(version) - 11 + i % 3, i // 3),]  #775 (line in Coconut source)
        for place in [(far, near), (near, far)])  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version_places)  #768 (line in Coconut source)


def _remainder(degree: int, generator: int, n: int) -> int:  #780 (line in Coconut source)
    """What's left of n, times a power of x, divided by a polynomial over bits."""  #781 (line in Coconut source)
    return (  #782 (line in Coconut source)
        _coconut_iter_getitem(((iterate)(lambda r: (r << 1) ^ ((r >> (degree - 1)) * generator), n)),  #784 (line in Coconut source)
        (degree)))  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remainder)  #780 (line in Coconut source)


def _format_places(size: int) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_Place, int])]:  #789 (line in Coconut source)
    """Where each bit of the format goes: there are two of each."""  #790 (line in Coconut source)
    return [  #791 (line in Coconut source)
        *(((8, i), i) for i in range(6)),  #792 (line in Coconut source)
        ((8, 7), 6),  #793 (line in Coconut source)
        ((8, 8), 7),  #794 (line in Coconut source)
        ((7, 8), 8),  #795 (line in Coconut source)
        *(((14 - i, 8), i) for i in range(9, 15)),  #796 (line in Coconut source)
        *(((size - 1 - i, 8), i) for i in range(8)),  #797 (line in Coconut source)
        *(((8, size - 15 + i), i) for i in range(8, 15))]  #798 (line in Coconut source)


#: the places with patterns that are the same in every code of a version, and
#:  whether each is black (or anything, where the format goes)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_places)  #789 (line in Coconut source)


@memoize(None)  #804 (line in Coconut source)
@_coconut_lazy_annotated  #805 (line in Coconut source)
def _patterns(version: int) -> dict[_Place, bool]:  #805 (line in Coconut source)
    _coconut_where_size_2 = qrSize(version)  #823 (line in Coconut source)
    _coconut_where_along_0 = _alignment_places(version)  #824 (line in Coconut source)
    _coconut_where_corners_0 = [(6, 6), (6, max(_coconut_where_along_0, default=6)), (max(_coconut_where_along_0, default=6), 6)]  #825 (line in Coconut source)
    _coconut_where_aligned_0 = [  #826 (line in Coconut source)
        place for place in cartesian_product(_coconut_where_along_0, _coconut_where_along_0) if place not in _coconut_where_corners_0]  #827 (line in Coconut source)


    #: the places for data, in order: up and down in columns of two, from the right
    return {  #806 (line in Coconut source)
        place: black  #807 (line in Coconut source)
        for place, black in (_coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in  #808 (line in Coconut source)
            # (each is drawn over those before it)
            (lambda: ((((6, i), i % 2 == 0) for _coconut_func in (lambda: range(_coconut_where_size_2),) for i in _coconut_func())),  #810 (line in Coconut source)
            lambda: ((((i, 6), i % 2 == 0) for _coconut_func in (lambda: range(_coconut_where_size_2),) for i in _coconut_func())),  #811 (line in Coconut source)
            lambda: flatten((_square(x, y, 2, [1,]) for x, y in _coconut_where_aligned_0)),  #812 (line in Coconut source)
            lambda: flatten(  #813 (line in Coconut source)
                (_square(x, y, 4, [2, 4])  #814 (line in Coconut source)
                for x, y in [(3, 3), (_coconut_where_size_2 - 4, 3), (3, _coconut_where_size_2 - 4)])),  #815 (line in Coconut source)
            lambda: _version_places(version),  #817 (line in Coconut source)
            lambda: (((place, False) for _coconut_func in (lambda: _format_places(_coconut_where_size_2),) for place, _ in _coconut_func())), lambda: (((8,  #818 (line in Coconut source)
            _coconut_where_size_2 - 8), True),))))  #819 (line in Coconut source)
        if 0 <= min(place) and max(place) < _coconut_where_size_2}  #821 (line in Coconut source)


@memoize(None)  #832 (line in Coconut source)
@_coconut_lazy_annotated  #833 (line in Coconut source)
def _data_places(version: int) -> _coconut.typing.Sequence[_Place]:  #833 (line in Coconut source)
    _coconut_where_size_3 = qrSize(version)  #841 (line in Coconut source)
    _coconut_where_patterns_0 = _patterns(version)  #842 (line in Coconut source)


    return [  #834 (line in Coconut source)
        (x, y)  #835 (line in Coconut source)
        for right in [*range(_coconut_where_size_3 - 1, 7, -2), 5, 3, 1]  #836 (line in Coconut source)
        for y in (range(_coconut_where_size_3) if (right + 1) & 2 else range(_coconut_where_size_3 - 1, -1, -1))  #837 (line in Coconut source)
        for x in (right, right - 1)  #838 (line in Coconut source)
        if (x, y) not in _coconut_where_patterns_0]  #839 (line in Coconut source)


def _rows(size: int, black: T.Container[_Place]) -> _coconut.typing.Sequence[int]:  #845 (line in Coconut source)
    """Rows with some black places, as the bits of ints, from the left."""  #846 (line in Coconut source)
    return [int("".join(["01"[(x, y) in black] for x in range(size)]), 2) for y in range(size)]  #847 (line in Coconut source)


#: which places each mask changes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #845 (line in Coconut source)


_MASKS: (_coconut.typing.Sequence[(_coconut.typing.Callable[[int, int], bool])]) = (  #851 (line in Coconut source)
    lambda x, y: (x + y) % 2 == 0,  #852 (line in Coconut source)
    lambda _x, y: y % 2 == 0,  #853 (line in Coconut source)
    lambda x, _y: x % 3 == 0,  #854 (line in Coconut source)
    lambda x, y: (x + y) % 3 == 0,  #855 (line in Coconut source)
    lambda x, y: (x // 3 + y // 2) % 2 == 0,  #856 (line in Coconut source)
    lambda x, y: x * y % 2 + x * y % 3 == 0,  #857 (line in Coconut source)
    lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,  #858 (line in Coconut source)
    lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0)  #859 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #851 (line in Coconut source)


@memoize(None)  #863 (line in Coconut source)
@_coconut_lazy_annotated  #864 (line in Coconut source)
def _mask_rows(version: int, mask: int) -> _coconut.typing.Sequence[int]:  #864 (line in Coconut source)
    """What a mask changes in each row of a version."""  #865 (line in Coconut source)
    _coconut_where_size_4 = qrSize(version)  #870 (line in Coconut source)
    # (all of them repeat every 12 places)
    _coconut_where_pattern_0 = [  #872 (line in Coconut source)
        "".join(["01"[_MASKS[mask](x, y)] for x in range(12)]) for y in range(12)]  #873 (line in Coconut source)


    return [  #866 (line in Coconut source)
        int((_coconut_where_pattern_0[y % 12] * _coconut_where_size_4)[:_coconut_where_size_4], 2) & ~fixed  #867 (line in Coconut source)
        for y, fixed in enumerate(_rows(_coconut_where_size_4, _patterns(version)))]  #868 (line in Coconut source)


@_coconut_tco  #877 (line in Coconut source)
def _format_rows(version: int, level: ErrorLevel, mask: int) -> _coconut.typing.Sequence[int]:  #877 (line in Coconut source)
    _coconut_where_size_5 = qrSize(version)  #879 (line in Coconut source)
    _coconut_where_source_0 = (1, 0, 3, 2)[fromEnum(level)] << 3 | mask  #880 (line in Coconut source)
    _coconut_where_bits_0 = (_coconut_where_source_0 << 10 | _remainder(10, 0x537, _coconut_where_source_0)) ^ 0x5412  #881 (line in Coconut source)


    return _coconut_tail_call_of(_rows)(_coconut_where_size_5, {place for place, i in _format_places(_coconut_where_size_5) if _coconut_where_bits_0 >> i & 1})  #878 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_rows)  #877 (line in Coconut source)


def _penalty(size: int, rows: _coconut.typing.Sequence[int]) -> int:  #884 (line in Coconut source)
    """How hard to read a code is, for choosing its mask."""  #885 (line in Coconut source)
    _coconut_where_lines_0 = [_bits(size, row) for row in rows]  #893 (line in Coconut source)
    _coconut_where_black_0 = sum((line.count("1") for line in _coconut_where_lines_0))  #894 (line in Coconut source)


    #: too many of the same color in a row (as in Haskell's package, that's from 6)
    return (  #886 (line in Coconut source)
        sum((_line_penalty(line) for line in _coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_lines_0), lambda: map("".join, zip(*_coconut_where_lines_0))))))  #887 (line in Coconut source)
        + sum(  #888 (line in Coconut source)
            (3 * bin(_same_squares(size, a, b)).count("1") for a, b in windowsof(2, rows)))  #889 (line in Coconut source)
        + 10 * (10 * abs(2 * _coconut_where_black_0 - size * size) // (size * size)))  #891 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_penalty)  #884 (line in Coconut source)


_RUNS = _re.compile("0{6,}|1{6,}")  #898 (line in Coconut source)
#: what looks like a finder, even if several overlap
_FINDERS = _re.compile("(?=00001011101|10111010000)")  #900 (line in Coconut source)


def _line_penalty(line: str) -> int:  #903 (line in Coconut source)
    return (sum((run.end() - run.start() - 3 for run in _RUNS.finditer(line)))  #904 (line in Coconut source)
        + 40 * len(_FINDERS.findall(line)))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_penalty)  #903 (line in Coconut source)


def _same_squares(size: int, a: int, b: int) -> int:  #909 (line in Coconut source)
    """Which places of two rows have the same color as the next one, and as those in the other row."""  #910 (line in Coconut source)
    _coconut_where_alike_0 = ~(a ^ b)  #912 (line in Coconut source)


    return _coconut_where_alike_0 & _coconut_where_alike_0 >> 1 & ~(a ^ a >> 1) & (1 << (size - 1)) - 1  #911 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_squares)  #909 (line in Coconut source)


class QRImage(_coconut.NamedTuple("QRImage", [("qrVersion", 'int'), ("qrErrorLevel", 'ErrorLevel'), ("qrImageSize", 'int'), ("qrImageData", '_coconut.typing.Sequence[bool]')])):  #915 (line in Coconut source)
    """
    data QRImage = QRImage
        { qrVersion :: Int
        , qrErrorLevel :: ErrorLevel
        , qrImageSize :: Int  -- how many squares each side has
        , qrImageData :: Vector Bool  -- True for black ones, row by row from the top
        }
    """  #928 (line in Coconut source)


    __slots__ = ()  #915 (line in Coconut source)
    _coconut_is_data = True  #915 (line in Coconut source)
    __match_args__ = ('qrVersion', 'qrErrorLevel', 'qrImageSize', 'qrImageData')  #915 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #915 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #915 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #915 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #915 (line in Coconut source)
    def __eq__(self, other):  #915 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #915 (line in Coconut source)
    def __hash__(self):  #915 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #915 (line in Coconut source)
    if not TYPE_CHECKING:  #915 (line in Coconut source)
        qrVersion: int  #915 (line in Coconut source)
        qrErrorLevel: ErrorLevel  #915 (line in Coconut source)
        qrImageSize: int  #915 (line in Coconut source)
        qrImageData: _coconut.typing.Sequence[bool]  #915 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #915 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #915 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #915 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #915 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #915 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (qrVersion, qrErrorLevel, qrImageSize, qrImageData,) = _coconut.data_field_getters(4)  #915 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #915 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qrVersion', 'qrErrorLevel', 'qrImageSize', 'qrImageData'))  #915 (line in Coconut source)

def fromIntermediate(qr: QRIntermediate) -> QRImage:  #931 (line in Coconut source)
    """
    fromIntermediate :: QRIntermediate -> QRImage
    """  #934 (line in Coconut source)
    _coconut_where_version_1 = qr.qrIntermediateVersion  #941 (line in Coconut source)
    _coconut_where_level_1 = qr.qrIntermediateErrorLevel  #942 (line in Coconut source)
    _coconut_where_size_6 = qrSize(_coconut_where_version_1)  #943 (line in Coconut source)
    _coconut_where_bits_1 = (  #944 (line in Coconut source)
        "".join(  #948 (line in Coconut source)
        (_coconut.map)(_coconut_partial(_bits, 8),  #947 (line in Coconut source)
        (_code_words)(qr))))  #946 (line in Coconut source)
    _coconut_where_drawn_0 = _rows(_coconut_where_size_6, (  #950 (line in Coconut source)
        {place for place, black in _patterns(_coconut_where_version_1).items() if black}  #951 (line in Coconut source)
        | {place for place, bit in zip(_data_places(_coconut_where_version_1), _coconut_where_bits_1) if bit == "1"}))  #952 (line in Coconut source)

    def _coconut_where_masked_0(mask: Mask) -> _coconut.typing.Sequence[int]:  #955 (line in Coconut source)
        return [row ^ change | form  #956 (line in Coconut source)
            for row, change, form in zip(  #957 (line in Coconut source)
                _coconut_where_drawn_0,  #958 (line in Coconut source)
                _mask_rows(_coconut_where_version_1, fromEnum(mask)),  #959 (line in Coconut source)
                _format_rows(_coconut_where_version_1, _coconut_where_level_1, fromEnum(mask)))]  #960 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_masked_0, None, lambda: {"Mask": lambda: Mask, "_coconut": lambda: _coconut, "int": lambda: int})  #955 (line in Coconut source)


    _coconut_where_best_0 = min(  #964 (line in Coconut source)
        map(_coconut_where_masked_0, maybeToList(qr.qrIntermediateMask) or _ALL_MASKS),  #965 (line in Coconut source)
        key=_coconut_partial(_penalty, _coconut_where_size_6))  #966 (line in Coconut source)


    return QRImage(  #935 (line in Coconut source)
        _coconut_where_version_1, _coconut_where_level_1, _coconut_where_size_6,  #938 (line in Coconut source)
        tuple((c == "1" for row in _coconut_where_best_0 for c in _bits(_coconut_where_size_6, row))))  #939 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntermediate)  #931 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #970 (line in Coconut source)

def toList(black: _coconut_typevar_A_1, white: _coconut_typevar_A_1, image: QRImage) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #970 (line in Coconut source)
    """
    toList :: a -> a -> QRImage -> [a]
    -- all of the squares, row by row, given what to have for black and white ones
    """  #974 (line in Coconut source)
    return [black if x else white for x in image.qrImageData]  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #970 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #978 (line in Coconut source)

def toMatrix(black: _coconut_typevar_A_2, white: _coconut_typevar_A_2, image: QRImage) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_2]]:  #978 (line in Coconut source)
    """
    toMatrix :: a -> a -> QRImage -> [[a]]
    -- the squares of each row:
    --  unlines(map("".join, toMatrix("##", "  ", image)))
    """  #983 (line in Coconut source)
    _coconut_where_size_7 = image.qrImageSize  #985 (line in Coconut source)
    _coconut_where_squares_0 = toList(black, white, image)  #986 (line in Coconut source)


    return [_coconut_where_squares_0[i:i + _coconut_where_size_7] for i in range(0, _coconut_where_size_7 * _coconut_where_size_7, _coconut_where_size_7)]  #984 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMatrix)  #978 (line in Coconut source)


__all__ = [  #989 (line in Coconut source)
    "ErrorLevel", "L", "M", "Q", "H",  #990 (line in Coconut source)
    "Mask", "Mask0", "Mask1", "Mask2", "Mask3", "Mask4", "Mask5", "Mask6", "Mask7",  #991 (line in Coconut source)
    "TextEncoding",  #992 (line in Coconut source)
    "Iso8859_1",  #993 (line in Coconut source)
    "Utf8WithoutECI",  #994 (line in Coconut source)
    "Utf8WithECI",  #995 (line in Coconut source)
    "Iso8859_1OrUtf8WithoutECI",  #996 (line in Coconut source)
    "Iso8859_1OrUtf8WithECI",  #997 (line in Coconut source)
    "QRCodeOptions", "defaultQRCodeOptions", "toString", "isCI", "toNumeric", "toBinary",  #998 (line in Coconut source)
    "QRSegment",  #999 (line in Coconut source)
    "constStream",  #1000 (line in Coconut source)
    "numeric",  #1001 (line in Coconut source)
    "alphanumeric",  #1002 (line in Coconut source)
    "kanji",  #1003 (line in Coconut source)
    "binary",  #1004 (line in Coconut source)
    "eci",  #1005 (line in Coconut source)
    "text",  #1006 (line in Coconut source)
    "automatic",  #1007 (line in Coconut source)
    "mixed", "QRIntermediate", "toIntermediate", "fromIntermediate", "qrSize",  #1008 (line in Coconut source)
    "QRImage", "toList", "toMatrix"]  #1009 (line in Coconut source)
