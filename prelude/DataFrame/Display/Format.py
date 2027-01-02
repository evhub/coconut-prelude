#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb651e022

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Display/Format.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Display.Format: how numbers are written in data frames.

formatDouble(Fixed(2), 3.14159)  # "3.14"
formatDouble(MixedFraction(8), 1.75)  # "1 3/4"
formatInteger(IntThousands(","), 1234567)  # "1,234,567"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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


import math as _math  #8 (line in Coconut source)
from fractions import Fraction as _Ratio  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.Numeric import showEFloat  #12 (line in Coconut source)
from prelude.Numeric import showFFloat  #12 (line in Coconut source)


class _coconut_union_FloatFormat(_coconut.union_base):  #15 (line in Coconut source)
    """
    data FloatFormat
        = DefaultFloat | Fixed Int | Scientific Int | Significant Int | Percent Int
        | Fraction Int | MixedFraction Int | WithThousands Char FloatFormat
        | CustomFloat (Double -> Text)
    -- Fraction's and MixedFraction's numbers are the biggest denominator
    """  #22 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultFloat], _coconut.typing.Type[Fixed], _coconut.typing.Type[Scientific], _coconut.typing.Type[Significant], _coconut.typing.Type[Percent], _coconut.typing.Type[Fraction], _coconut.typing.Type[MixedFraction], _coconut.typing.Type[WithThousands], _coconut.typing.Type[CustomFloat]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FloatFormat]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('DefaultFloat', 'Fixed', 'Scientific', 'Significant', 'Percent', 'Fraction', 'MixedFraction', 'WithThousands', 'CustomFloat')  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FloatFormat = _coconut.class_named(_coconut_py_str('FloatFormat'))(_coconut_union_FloatFormat)  #15 (line in Coconut source)
class DefaultFloat(_coconut_union_FloatFormat, _coconut.collections.namedtuple("DefaultFloat", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class Fixed(_coconut_union_FloatFormat, _coconut.NamedTuple("Fixed", [("digits", 'int')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('digits',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        digits: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('digits',))  #24 (line in Coconut source)
class Scientific(_coconut_union_FloatFormat, _coconut.NamedTuple("Scientific", [("digits", 'int')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('digits',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        digits: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('digits',))  #25 (line in Coconut source)
class Significant(_coconut_union_FloatFormat, _coconut.NamedTuple("Significant", [("digits", 'int')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('digits',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        digits: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('digits',))  #26 (line in Coconut source)
class Percent(_coconut_union_FloatFormat, _coconut.NamedTuple("Percent", [("digits", 'int')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('digits',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        digits: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('digits',))  #27 (line in Coconut source)
class Fraction(_coconut_union_FloatFormat, _coconut.NamedTuple("Fraction", [("maxDenominator", 'int')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('maxDenominator',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        maxDenominator: int  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxDenominator,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxDenominator',))  #28 (line in Coconut source)
class MixedFraction(_coconut_union_FloatFormat, _coconut.NamedTuple("MixedFraction", [("maxDenominator", 'int')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('maxDenominator',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        maxDenominator: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxDenominator,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxDenominator',))  #29 (line in Coconut source)
class WithThousands(_coconut_union_FloatFormat, _coconut.NamedTuple("WithThousands", [("separator", 'str'), ("inner", 'FloatFormat')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('separator', 'inner')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        separator: str  #30 (line in Coconut source)
        inner: FloatFormat  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (separator, inner,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('separator', 'inner'))  #30 (line in Coconut source)
class CustomFloat(_coconut_union_FloatFormat, _coconut.NamedTuple("CustomFloat", [("function", '_coconut.typing.Callable[[float], str]')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('function',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        function: _coconut.typing.Callable[[float], str]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (function,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('function',))  #31 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    FloatFormat: _coconut.typing.TypeAlias = DefaultFloat | Fixed | Scientific | Significant | Percent | Fraction | MixedFraction | WithThousands | CustomFloat  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_FloatFormat.__union_variants__ = (DefaultFloat, Fixed, Scientific, Significant, Percent, Fraction, MixedFraction, WithThousands, CustomFloat)  #15 (line in Coconut source)
    _coconut_union_FloatFormat.__union__ = _coconut_union_FloatFormat  #15 (line in Coconut source)
    FloatFormat = _coconut_union_FloatFormat  #15 (line in Coconut source)

class _coconut_union_IntFormat(_coconut.union_base):  #34 (line in Coconut source)
    """
    data IntFormat = DefaultInt | IntThousands Char | CustomInt (Integer -> Text)
    """  #37 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultInt], _coconut.typing.Type[IntThousands], _coconut.typing.Type[CustomInt]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IntFormat]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('DefaultInt', 'IntThousands', 'CustomInt')  #34 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IntFormat = _coconut.class_named(_coconut_py_str('IntFormat'))(_coconut_union_IntFormat)  #34 (line in Coconut source)
class DefaultInt(_coconut_union_IntFormat, _coconut.collections.namedtuple("DefaultInt", ()), _coconut.union_variant):  #38 (line in Coconut source)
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

class IntThousands(_coconut_union_IntFormat, _coconut.NamedTuple("IntThousands", [("separator", 'str')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('separator',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        separator: str  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (separator,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('separator',))  #39 (line in Coconut source)
class CustomInt(_coconut_union_IntFormat, _coconut.NamedTuple("CustomInt", [("function", '_coconut.typing.Callable[[int], str]')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('function',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        function: _coconut.typing.Callable[[int], str]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (function,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('function',))  #40 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    IntFormat: _coconut.typing.TypeAlias = DefaultInt | IntThousands | CustomInt  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_IntFormat.__union_variants__ = (DefaultInt, IntThousands, CustomInt)  #34 (line in Coconut source)
    _coconut_union_IntFormat.__union__ = _coconut_union_IntFormat  #34 (line in Coconut source)
    IntFormat = _coconut_union_IntFormat  #34 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def formatDouble(fmt: FloatFormat, x: float) -> str:  #43 (line in Coconut source)
    """
    formatDouble :: FloatFormat -> Double -> Text
    """  #46 (line in Coconut source)
    if (_coconut.isinstance)(fmt, CustomFloat):  #48 (line in Coconut source)
        return _coconut_tail_call_of(fmt.function)(x)  #48 (line in Coconut source)
    if _math.isnan(x):  #49 (line in Coconut source)
        return "NaN"  #49 (line in Coconut source)
    if _math.isinf(x):  #50 (line in Coconut source)
        return ("-Infinity" if x < 0 else "Infinity")  #50 (line in Coconut source)
    return _coconut_tail_call_of(_format_finite)(fmt, x if x else 0.0)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatDouble)  #43 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _format_finite(fmt: FloatFormat, x: float) -> str:  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(fmt, DefaultFloat) or _coconut.isinstance(fmt, Fixed) or _coconut.isinstance(fmt, Scientific) or _coconut.isinstance(fmt, Significant) or _coconut.isinstance(fmt, Percent) or _coconut.isinstance(fmt, Fraction) or _coconut.isinstance(fmt, MixedFraction) or _coconut.isinstance(fmt, WithThousands) or _coconut.isinstance(fmt, CustomFloat):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #55 (line in Coconut source)
        if _coconut.isinstance(fmt, DefaultFloat):  #57 (line in Coconut source)
            return show(float(x))  #57 (line in Coconut source)
        if _coconut.isinstance(fmt, Fixed):  #58 (line in Coconut source)
            _coconut_case_n_0 = fmt.digits  #58 (line in Coconut source)
            return showFFloat(Just(max(0, _coconut_case_n_0)), x)("")  #58 (line in Coconut source)
        if _coconut.isinstance(fmt, Scientific):  #59 (line in Coconut source)
            _coconut_case_n_1 = fmt.digits  #59 (line in Coconut source)
            return showEFloat(Just(max(0, _coconut_case_n_1)), x)("")  #59 (line in Coconut source)
        if _coconut.isinstance(fmt, Significant):  #60 (line in Coconut source)
            _coconut_case_n_2 = fmt.digits  #60 (line in Coconut source)
            return _significant(max(1, _coconut_case_n_2), x)  #60 (line in Coconut source)
        if _coconut.isinstance(fmt, Percent):  #61 (line in Coconut source)
            _coconut_case_n_3 = fmt.digits  #61 (line in Coconut source)
            return showFFloat(Just(max(0, _coconut_case_n_3)), x * 100)("%")  #61 (line in Coconut source)
        if _coconut.isinstance(fmt, Fraction):  #62 (line in Coconut source)
            _coconut_case_n_4 = fmt.maxDenominator  #62 (line in Coconut source)
            return _fraction(*bestRational(_coconut_case_n_4, x))  #62 (line in Coconut source)
        if _coconut.isinstance(fmt, MixedFraction):  #63 (line in Coconut source)
            _coconut_case_n_5 = fmt.maxDenominator  #63 (line in Coconut source)
            return _mixed_fraction(*bestRational(_coconut_case_n_5, x))  #63 (line in Coconut source)
        if _coconut.isinstance(fmt, WithThousands):  #64 (line in Coconut source)
            separator = fmt.separator  #64 (line in Coconut source)
            inner = fmt.inner  #64 (line in Coconut source)
            return _thousands_in_number(separator, formatDouble(inner, x))  #65 (line in Coconut source)
        if _coconut.isinstance(fmt, CustomFloat):  #66 (line in Coconut source)
            function = fmt.function  #66 (line in Coconut source)
            return function(x)  #66 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('1 fmt, x', {"fmt": 'FloatFormat', "x": 'float', "return": 'str'})  #55 (line in Coconut source)
    def _format_finite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DefaultFloat):  #57 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is DefaultFloat and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, DefaultFloat, 'DefaultFloat', 0)  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #57 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)

                return _coconut_tail_call_of(show)(float(x))  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Fixed):  #58 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Fixed and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Fixed, 'Fixed', 1)  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #58 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                n = _coconut_match_set_name_n  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return _coconut_tail_call_of(showFFloat(Just(max(0, n)), x))("")  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Scientific):  #59 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Scientific and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Scientific, 'Scientific', 1)  #59 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #59 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_8[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                n = _coconut_match_set_name_n  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)

                return _coconut_tail_call_of(showEFloat(Just(max(0, n)), x))("")  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Significant):  #60 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Significant and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Significant, 'Significant', 1)  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #60 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                n = _coconut_match_set_name_n  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)

                return _coconut_tail_call_of(_significant)(max(1, n), x)  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Percent):  #61 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Percent and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Percent, 'Percent', 1)  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #61 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_14[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                n = _coconut_match_set_name_n  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(showFFloat(Just(max(0, n)), x * 100))("%")  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Fraction):  #62 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Fraction and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Fraction, 'Fraction', 1)  #62 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #62 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                n = _coconut_match_set_name_n  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)

                return _coconut_tail_call_of(_fraction)(*bestRational(n, x))  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, MixedFraction):  #63 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is MixedFraction and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, MixedFraction, 'MixedFraction', 1)  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #63 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_20[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                n = _coconut_match_set_name_n  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return _coconut_tail_call_of(_mixed_fraction)(*bestRational(n, x))  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, WithThousands):  #64 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is WithThousands and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, WithThousands, 'WithThousands', 2)  #64 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #64 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_separator = _coconut_match_temp_23[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_23[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #64 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return _coconut_tail_call_of(_thousands_in_number)(separator, formatDouble(inner, x))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #66 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, CustomFloat):  #66 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is CustomFloat and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, CustomFloat, 'CustomFloat', 1)  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #66 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_function = _coconut_match_temp_26[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                function = _coconut_match_set_name_function  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)

                return _coconut_tail_call_of(function)(x)  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_finite', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def formatInteger(fmt: IntFormat, n: int) -> str:  #69 (line in Coconut source)
        """
    formatInteger :: IntFormat -> Integer -> Text
    """  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #69 (line in Coconut source)
            if _coconut.isinstance(fmt, DefaultInt) or _coconut.isinstance(fmt, IntThousands) or _coconut.isinstance(fmt, CustomInt):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #69 (line in Coconut source)
        if _coconut.isinstance(fmt, DefaultInt):  #74 (line in Coconut source)
            return str(n)  #74 (line in Coconut source)
        if _coconut.isinstance(fmt, IntThousands):  #75 (line in Coconut source)
            separator = fmt.separator  #75 (line in Coconut source)
            return addThousandsSep(separator, str(n))  #75 (line in Coconut source)
        if _coconut.isinstance(fmt, CustomInt):  #76 (line in Coconut source)
            function = fmt.function  #76 (line in Coconut source)
            return function(n)  #76 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 fmt, n', {"fmt": 'IntFormat', "n": 'int', "return": 'str'})  #69 (line in Coconut source)
    def formatInteger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    formatInteger :: IntFormat -> Integer -> Text
    """  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, DefaultInt):  #74 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is DefaultInt and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, DefaultInt, 'DefaultInt', 0)  #74 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_28  #74 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                n = _coconut_match_set_name_n  #74 (line in Coconut source)

                return str(n)  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, IntThousands):  #75 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is IntThousands and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, IntThousands, 'IntThousands', 1)  #75 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_31  #75 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_separator = _coconut_match_temp_32[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #75 (line in Coconut source)
                n = _coconut_match_set_name_n  #75 (line in Coconut source)

                return _coconut_tail_call_of(addThousandsSep)(separator, str(n))  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, CustomInt):  #76 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is CustomInt and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, CustomInt, 'CustomInt', 1)  #76 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_34  #76 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_function = _coconut_match_temp_35[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                function = _coconut_match_set_name_function  #76 (line in Coconut source)
                n = _coconut_match_set_name_n  #76 (line in Coconut source)

                return _coconut_tail_call_of(function)(n)  #76 (line in Coconut source)



        if _coconut_match_check_1 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formatInteger', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




@_coconut_tco  #79 (line in Coconut source)
def addThousandsSep(separator: str, digits: str) -> str:  #79 (line in Coconut source)
    """
    addThousandsSep :: Char -> Text -> Text
    """  #82 (line in Coconut source)
    if digits.startswith("-"):  #84 (line in Coconut source)
        return "-" + _group_digits(separator, digits[1:])  #84 (line in Coconut source)
    return _coconut_tail_call_of(_group_digits)(separator, digits)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addThousandsSep)  #79 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _group_digits(separator: str, digits: str) -> str:  #89 (line in Coconut source)
    first = len(digits) % 3  #90 (line in Coconut source)
    groups = [digits[i:i + 3] for i in range(first, len(digits), 3)]  #91 (line in Coconut source)
    return _coconut_tail_call_of(separator.join)(([digits[:first],] if first else []) + groups)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_digits)  #89 (line in Coconut source)


def _thousands_in_number(separator: str, text: str) -> str:  #95 (line in Coconut source)
    """Separators in the whole part of a number that's written out."""  #96 (line in Coconut source)
    unsigned = text.removeprefix("-")  #97 (line in Coconut source)
    whole = "".join(takewhile(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), unsigned))  #98 (line in Coconut source)
    return text if not whole else (  #99 (line in Coconut source)
        "-" * text.startswith("-")  #100 (line in Coconut source)
        + _group_digits(separator, whole)  #101 (line in Coconut source)
        + unsigned[len(whole):])  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_thousands_in_number)  #95 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _significant(n: int, x: float) -> str:  #106 (line in Coconut source)
    if not x:  #107 (line in Coconut source)
        return "0"  #108 (line in Coconut source)
    exponent = _math.floor(_math.log10(abs(x)))  #109 (line in Coconut source)
    if -4 <= exponent < n:  #110 (line in Coconut source)
        return _coconut_tail_call_of(_without_zeros)(showFFloat(Just(max(0, n - 1 - exponent)), x)(""))  #111 (line in Coconut source)
    mantissa, _, power = showEFloat(Just(max(0, n - 1)), x)("").partition("e")  #112 (line in Coconut source)
    return _without_zeros(mantissa) + "e" + power  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_significant)  #106 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _without_zeros(text: str) -> str:  #116 (line in Coconut source)
    if "." in text:  #117 (line in Coconut source)
        return _coconut_tail_call_of(text.rstrip("0").removesuffix)(".")  #117 (line in Coconut source)
    return text  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_zeros)  #116 (line in Coconut source)


def bestRational(maxDenominator: int, x: float) -> (_coconut.typing.Tuple[int, int]):  #120 (line in Coconut source)
    """
    bestRational :: Int -> Double -> (Integer, Integer)
    -- the closest fraction whose denominator is at most this
    """  #124 (line in Coconut source)
    best = _Ratio(x).limit_denominator(max(1, maxDenominator))  #125 (line in Coconut source)
    return best.numerator, best.denominator  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bestRational)  #120 (line in Coconut source)


def _fraction(n: int, d: int) -> str:  #129 (line in Coconut source)
    return str(n) if d == 1 else f"{n}/{d}"  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fraction)  #129 (line in Coconut source)


def _mixed_fraction(n: int, d: int) -> str:  #132 (line in Coconut source)
    whole, rest = divmod(abs(n), d)  #133 (line in Coconut source)
    parts = ([str(whole),] if whole or not rest else []) + (  #134 (line in Coconut source)
        [f"{rest}/{d}",] if rest else [])  #135 (line in Coconut source)
    return "-" * (n < 0) + " ".join(parts)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mixed_fraction)  #132 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "addThousandsSep",  #141 (line in Coconut source)
    "bestRational",  #142 (line in Coconut source)
    "CustomFloat",  #143 (line in Coconut source)
    "CustomInt",  #144 (line in Coconut source)
    "DefaultFloat",  #145 (line in Coconut source)
    "DefaultInt",  #146 (line in Coconut source)
    "Fixed",  #147 (line in Coconut source)
    "FloatFormat",  #148 (line in Coconut source)
    "formatDouble",  #149 (line in Coconut source)
    "formatInteger",  #150 (line in Coconut source)
    "Fraction",  #151 (line in Coconut source)
    "IntFormat",  #152 (line in Coconut source)
    "IntThousands",  #153 (line in Coconut source)
    "MixedFraction",  #154 (line in Coconut source)
    "Percent",  #155 (line in Coconut source)
    "Scientific",  #156 (line in Coconut source)
    "Significant",  #157 (line in Coconut source)
    "WithThousands"]  #158 (line in Coconut source)
