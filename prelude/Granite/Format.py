#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x651733de

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Format.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Format: how the numbers at an axis are written.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.deriving import Read  #5 (line in Coconut source)
from prelude.base.deriving import deriving  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.Numeric import showEFloat  #7 (line in Coconut source)
from prelude.Numeric import showFFloat  #7 (line in Coconut source)


@deriving(Read)  #10 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Formatter'))  #11 (line in Coconut source)
class _coconut_union_Formatter(_coconut.union_base):  #11 (line in Coconut source)
    """
    data Formatter = FormatDefault | FormatPrecision Int | FormatScientific Int | FormatPercent Int
      | FormatComma | FormatDateTime Text | FormatTemplate Text | FormatSI
    -- fixed point or scientific notation with so many decimals, a percentage,
    --  1,234,567, a template whose {} is the number, or 1.2k
    """  #17 (line in Coconut source)

    __slots__ = ()  #11 (line in Coconut source)
    if TYPE_CHECKING:  #11 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FormatDefault], _coconut.typing.Type[FormatPrecision], _coconut.typing.Type[FormatScientific], _coconut.typing.Type[FormatPercent], _coconut.typing.Type[FormatComma], _coconut.typing.Type[FormatDateTime], _coconut.typing.Type[FormatTemplate], _coconut.typing.Type[FormatSI]], ...]]'  #11 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Formatter]]'  #11 (line in Coconut source)
    else:  #11 (line in Coconut source)
        _coconut_union_variants = ('FormatDefault', 'FormatPrecision', 'FormatScientific', 'FormatPercent', 'FormatComma', 'FormatDateTime', 'FormatTemplate', 'FormatSI')  #11 (line in Coconut source)
class FormatDefault(_coconut_union_Formatter, _coconut.collections.namedtuple("FormatDefault", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class FormatPrecision(_coconut_union_Formatter, _coconut.NamedTuple("FormatPrecision", [("decimals", 'int')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('decimals',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        decimals: int  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decimals,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decimals',))  #20 (line in Coconut source)
class FormatScientific(_coconut_union_Formatter, _coconut.NamedTuple("FormatScientific", [("decimals", 'int')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('decimals',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        decimals: int  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decimals,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decimals',))  #21 (line in Coconut source)
class FormatPercent(_coconut_union_Formatter, _coconut.NamedTuple("FormatPercent", [("decimals", 'int')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('decimals',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        decimals: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decimals,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decimals',))  #22 (line in Coconut source)
class FormatComma(_coconut_union_Formatter, _coconut.collections.namedtuple("FormatComma", ()), _coconut.union_variant):  #23 (line in Coconut source)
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

class FormatDateTime(_coconut_union_Formatter, _coconut.NamedTuple("FormatDateTime", [("pattern", 'str')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('pattern',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        pattern: str  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #24 (line in Coconut source)
class FormatTemplate(_coconut_union_Formatter, _coconut.NamedTuple("FormatTemplate", [("template", 'str')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('template',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        template: str  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (template,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('template',))  #25 (line in Coconut source)
class FormatSI(_coconut_union_Formatter, _coconut.collections.namedtuple("FormatSI", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #11 (line in Coconut source)
    Formatter: _coconut.typing.TypeAlias = FormatDefault | FormatPrecision | FormatScientific | FormatPercent | FormatComma | FormatDateTime | FormatTemplate | FormatSI  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    _coconut_union_Formatter.__union_variants__ = (FormatDefault, FormatPrecision, FormatScientific, FormatPercent, FormatComma, FormatDateTime, FormatTemplate, FormatSI)  #11 (line in Coconut source)
    _coconut_union_Formatter.__union__ = _coconut_union_Formatter  #11 (line in Coconut source)
    Formatter = _coconut_union_Formatter  #11 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def runFormatter(f: Formatter, v: float) -> str:  #29 (line in Coconut source)
        """
    runFormatter :: Formatter -> Double -> Text
    """  #29 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #29 (line in Coconut source)
            if _coconut.isinstance(f, FormatDefault) or _coconut.isinstance(f, FormatPrecision) or _coconut.isinstance(f, FormatScientific) or _coconut.isinstance(f, FormatPercent) or _coconut.isinstance(f, FormatComma) or _coconut.isinstance(f, FormatDateTime) or _coconut.isinstance(f, FormatTemplate) or _coconut.isinstance(f, FormatSI):  #29 (line in Coconut source)
                pass  #29 (line in Coconut source)
            else:  #29 (line in Coconut source)
                _coconut.match_must_be_total(f)  #29 (line in Coconut source)
        if _coconut.isinstance(f, FormatDefault):  #34 (line in Coconut source)
            return shortly(v)  #34 (line in Coconut source)
        if _coconut.isinstance(f, FormatPrecision):  #35 (line in Coconut source)
            _coconut_case_n_0 = f.decimals  #35 (line in Coconut source)
            return fixed(_coconut_case_n_0, v)  #35 (line in Coconut source)
        if _coconut.isinstance(f, FormatScientific):  #36 (line in Coconut source)
            _coconut_case_n_1 = f.decimals  #36 (line in Coconut source)
            return scientific(_coconut_case_n_1, v)  #36 (line in Coconut source)
        if _coconut.isinstance(f, FormatPercent):  #37 (line in Coconut source)
            _coconut_case_n_2 = f.decimals  #37 (line in Coconut source)
            return fixed(_coconut_case_n_2, v * 100) + "%"  #37 (line in Coconut source)
        if _coconut.isinstance(f, FormatComma):  #38 (line in Coconut source)
            return f"{round(v):,}"  #38 (line in Coconut source)
        if _coconut.isinstance(f, FormatDateTime):  #39 (line in Coconut source)
            return repr(float(v))  #39 (line in Coconut source)
        if _coconut.isinstance(f, FormatTemplate):  #40 (line in Coconut source)
            t = f.template  #40 (line in Coconut source)
            return t.replace("{}", shortly(v))  #40 (line in Coconut source)
        if _coconut.isinstance(f, FormatSI):  #41 (line in Coconut source)
            return _with_suffix(v)  #41 (line in Coconut source)


        raise _coconut.NotImplementedError  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('1 f, v', {"f": 'Formatter', "v": 'float', "return": 'str'})  #29 (line in Coconut source)
    def runFormatter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """
    runFormatter :: Formatter -> Double -> Text
    """  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FormatDefault):  #34 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, FormatDefault, 'FormatDefault', 0)  #34 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #34 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                v = _coconut_match_set_name_v  #34 (line in Coconut source)

                return _coconut_tail_call_of(shortly)(v)  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, FormatPrecision):  #35 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, FormatPrecision, 'FormatPrecision', 1)  #35 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_4  #35 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #35 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                n = _coconut_match_set_name_n  #35 (line in Coconut source)
                v = _coconut_match_set_name_v  #35 (line in Coconut source)

                return _coconut_tail_call_of(fixed)(n, v)  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, FormatScientific):  #36 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, FormatScientific, 'FormatScientific', 1)  #36 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_7  #36 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_8[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                n = _coconut_match_set_name_n  #36 (line in Coconut source)
                v = _coconut_match_set_name_v  #36 (line in Coconut source)

                return _coconut_tail_call_of(scientific)(n, v)  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #37 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, FormatPercent):  #37 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, FormatPercent, 'FormatPercent', 1)  #37 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #37 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                n = _coconut_match_set_name_n  #37 (line in Coconut source)
                v = _coconut_match_set_name_v  #37 (line in Coconut source)

                return fixed(n, v * 100) + "%"  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, FormatComma):  #38 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, FormatComma, 'FormatComma', 0)  #38 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_13  #38 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                v = _coconut_match_set_name_v  #38 (line in Coconut source)

                return f"{round(v):,}"  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, FormatDateTime):  #39 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_15, FormatDateTime, 'FormatDateTime', 1)  #39 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_16  #39 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                v = _coconut_match_set_name_v  #39 (line in Coconut source)

                return repr(float(v))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, FormatTemplate):  #40 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, FormatTemplate, 'FormatTemplate', 1)  #40 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #40 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_20[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                t = _coconut_match_set_name_t  #40 (line in Coconut source)
                v = _coconut_match_set_name_v  #40 (line in Coconut source)

                return _coconut_tail_call_of(t.replace)("{}", shortly(v))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, FormatSI):  #41 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, FormatSI, 'FormatSI', 0)  #41 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_22  #41 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                v = _coconut_match_set_name_v  #41 (line in Coconut source)

                return _coconut_tail_call_of(_with_suffix)(v)  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runFormatter', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




@_coconut_tco  #44 (line in Coconut source)
def fixed(decimals: int, v: float) -> str:  #44 (line in Coconut source)
    """A number with so many decimals."""  #45 (line in Coconut source)
    return _coconut_tail_call_of(showFFloat(Just(decimals), v))("")  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #44 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def scientific(decimals: int, v: float) -> str:  #49 (line in Coconut source)
    """A number in Haskell's scientific notation, such as 1.0e-3."""  #50 (line in Coconut source)
    return _coconut_tail_call_of(showEFloat(Just(decimals), v))("")  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientific)  #49 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def shortly(v: float) -> str:  #54 (line in Coconut source)
    """With one decimal, and an exponent if it's a very large or small one."""  #55 (line in Coconut source)
    if abs(v) >= 10000 or 0 < abs(v) < 0.01:  #56 (line in Coconut source)
        return _coconut_tail_call_of(scientific)(1, v)  #56 (line in Coconut source)
    return _coconut_tail_call_of(fixed)(1, v)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shortly)  #54 (line in Coconut source)


_SUFFIXES = (  #59 (line in Coconut source)
    (1e12, "T"),  #60 (line in Coconut source)
    (1e9, "G"),  #61 (line in Coconut source)
    (1e6, "M"),  #62 (line in Coconut source)
    (1e3, "k"),  #63 (line in Coconut source)
    (1, ""),  #64 (line in Coconut source)
    (1e-3, "m"),  #65 (line in Coconut source)
    (1e-6, "\xb5"))  #66 (line in Coconut source)


def _with_suffix(v: float) -> str:  #70 (line in Coconut source)
    return next((  #71 (line in Coconut source)
            # (multiplied by 1e3 rather than divided by 1e-3, which isn't exact)
            fixed(1, v / unit if unit >= 1 else v * round(1 / unit)) + suffix  #74 (line in Coconut source)
            for unit, suffix in _SUFFIXES  #75 (line in Coconut source)
            if abs(v) >= unit),  #76 (line in Coconut source)
        scientific(1, v))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_suffix)  #70 (line in Coconut source)


__all__ = [  #82 (line in Coconut source)
    "fixed",  #83 (line in Coconut source)
    "FormatComma",  #84 (line in Coconut source)
    "FormatDateTime",  #85 (line in Coconut source)
    "FormatDefault",  #86 (line in Coconut source)
    "FormatPercent",  #87 (line in Coconut source)
    "FormatPrecision",  #88 (line in Coconut source)
    "FormatScientific",  #89 (line in Coconut source)
    "FormatSI",  #90 (line in Coconut source)
    "FormatTemplate",  #91 (line in Coconut source)
    "Formatter",  #92 (line in Coconut source)
    "runFormatter",  #93 (line in Coconut source)
    "scientific",  #94 (line in Coconut source)
    "shortly"]  #95 (line in Coconut source)
